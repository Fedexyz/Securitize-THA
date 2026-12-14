"""Q2/Q3 from a node (Helius RPC): short window plus sampling.

For each xStock (ANTx excluded), last WINDOW_DAYS days:
  1. getSignaturesForAddress(mint) -> full tx count per day (successful / failed)
  2. uniform random sample (reservoir) of SAMPLE successful tx -> getTransaction(jsonParsed),
     classified by the programs it calls (inner instructions included):
       mint/burn > DEX swap > DeFi lending > CEX transfer > wallet transfer > other
     and xStock moved = sum of the positive changes in the mint's raw balances.
  3. estimates = sample share x successful tx; USD volume = mean xStock moved per category x count x price.
Usage: python3 scripts/activity.py  (key in .env, see holders.py)
"""
import csv, json, os, random, sys, time
from collections import Counter, defaultdict
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import holders as h

WINDOW_DAYS, SAMPLE, SEED = 7, 150, 42
ROOT = h.ROOT
random.seed(SEED)

DEX = {  # program id -> name (sources: protocol docs and explorers)
    "JUP6LkbZbjS1jKKwapdHNy74zcZ3tLUZoi5QNyVTaV4": "Jupiter v6 (aggregatore)",
    "61DFfeTKM7trxYcPQCM78bJ794ddZprZpAwAnLiwTpYH": "Jupiter Order Engine",
    "6m2CDdhRgxpH4WjvdzxAYbGxwdGUz5MziiL5jek2kBma": "OKX DEX router",
    "675kPX9MHTjS2zt1qfr1NYHuzeLXfQM9H24wFSUt1Mp8": "Raydium AMM v4",
    "CAMMCzo5YL8w4VFF8KVHrK22GGUsp5VTaW7grrKgrWqK": "Raydium CLMM",
    "CPMMoo8L3F4NbTegBCKVNunggL7H1ZpdTHKxQB5qKP1C": "Raydium CPMM",
    "whirLbMiicVdio4qvUfM5KAg6Ct8VwpYzGff3uctyCc": "Orca Whirlpools",
    "LBUZKhRxPF3XUpBCjp4YzTKgLccjZhTSDM9YuVaPwxo": "Meteora DLMM",
    "cpamdpZCGKUy5JxQXB4dcpGPiikHawvSWAd6mEn1sGG": "Meteora DAMM v2",
    "Eo7WjKq67rjJQSZxS6z3YkapzY3eMj6Xy8X5EQVn5UaB": "Meteora DAMM v1",
    "pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA": "PumpSwap AMM",
    "PhoeNiXZ8ByJGLkxNfZRnkUfjvmuYqLR89jjFHGqdXY": "Phoenix",
    "9H6tua7jkLhdm3w8BvgpTn5LZNU7g4ZynDmCiNN3q6Rp": "HumidiFi",
    "SoLFiHG9TfgtdUXUjWAxi3LtvYuFyDLVhBWxdMZxyCe": "SolFi",
    "TessVdML9pBGgG9yGks7o4HewRaXVAMuoVj4x83GLQH": "Tessera V",
    "ZERor4xhbUycZ6gb9ntrhqscUcZmAbQDjEAtCf4hbZY": "ZeroFi",
    "goonERTdGsjnkZqWuVjs73BZ3Pb9qoCUdBUL17BnS5j": "GoonFi",
}
LENDING = {
    "KLend2g3cP87fffoy8q1mQqGKjrxjC8boSyAYavgmjD": "Kamino Lend",
    "MFv2hWf31Z9kbCa1snEPYctwafyhdvnV7FZnsebVacA": "marginfi v2",
    "jupeiUmn818Jg1ekPURTpr4mFo29p46vygyykFJ3wZC": "Jupiter Lend Liquidity",
    "jup3YeL8QhtSx1e253b2FDvsMNC87fDrgQZivbrndc9": "Jupiter Lend Earn",
    "jupr81YtYssSyPt8jbnGuiWon5f6x9TcDEFxYe3Bdzi": "Jupiter Lend Vaults",
}
# CEX wallets verified on Solscan for Q4 (2026-12-14)
CEX = {
    "6LY1JzAFVZsP2a2xKrtU6znQMQ5h4i7tocWdgrkZzkzF": "Kraken", "41Mjig92SfveWPKkqis78hF3a75cpe96n1uuVuMAdkJF": "Kraken",
    "42brAgAVNzMBP7aaktPvAmBSPEkehnFQejiZc53EpJFd": "Bybit", "3LzmBquLMap6ak2ofyeDbH99VhJ84k336RJzkLBwq3b1": "OKX",
    "CBEADkb8TZAXHjVE3zwad4L995GZE7rJcacJ7asebkVG": "OKX", "CLNEVwuSAiGsvPtE74yLhda4beNfd8qfZXVKkUcAJZDL": "Gate",
}
ISSUER = "S7vYFFWH6BjJyEsdrPQpqpYTqLTrPRK6KW3VwsJuRaS"


def programs(tx):
    out = set()
    msg = tx["transaction"]["message"]
    for ix in msg["instructions"]:
        out.add(ix.get("programId"))
    for inner in (tx["meta"].get("innerInstructions") or []):
        for ix in inner["instructions"]:
            out.add(ix.get("programId"))
    return out, msg


def token_ixs(tx, mint):
    """Parsed token instructions that touch the mint (outer + inner)."""
    msg = tx["transaction"]["message"]
    ixs = list(msg["instructions"])
    for inner in (tx["meta"].get("innerInstructions") or []):
        ixs += inner["instructions"]
    return [ix for ix in ixs if isinstance(ix.get("parsed"), dict)
            and ix.get("program") in ("spl-token-2022", "spl-token")
            and (ix["parsed"].get("info", {}).get("mint") == mint or ix["parsed"].get("type") in ("transfer",))]


def classify(tx, mint):
    progs, _ = programs(tx)
    pre = {(b["accountIndex"]): b for b in tx["meta"].get("preTokenBalances") or [] if b["mint"] == mint}
    post = {(b["accountIndex"]): b for b in tx["meta"].get("postTokenBalances") or [] if b["mint"] == mint}
    moved_raw, owners = 0, set()
    for idx in set(pre) | set(post):
        a = int(pre[idx]["uiTokenAmount"]["amount"]) if idx in pre else 0
        b = int(post[idx]["uiTokenAmount"]["amount"]) if idx in post else 0
        if b > a: moved_raw += b - a
        if a != b:
            owners.add((post.get(idx) or pre.get(idx)).get("owner"))
    types = {ix["parsed"].get("type") for ix in token_ixs(tx, mint)}
    if types & {"mintTo", "mintToChecked", "burn", "burnChecked"}:
        cat, venue = "mint/burn", ("issuer" if ISSUER in owners else "")
    elif progs & DEX.keys():
        cat = "DEX swap"
        venue = "; ".join(sorted(DEX[p] for p in progs & DEX.keys()))
    elif progs & LENDING.keys():
        cat, venue = "DeFi lending", "; ".join(sorted(LENDING[p] for p in progs & LENDING.keys()))
    elif owners & CEX.keys():
        cat, venue = "CEX transfer", "; ".join(sorted({CEX[o] for o in owners & CEX.keys()}))
    elif moved_raw > 0:
        cat, venue = "wallet transfer", ("issuer" if ISSUER in owners else "")
    else:
        cat, venue = "other (no balance change of the mint)", ""
    other = sorted(progs - DEX.keys() - LENDING.keys())
    return cat, venue, moved_raw, other


def main():
    mints = [m for m in csv.DictReader(open(os.path.join(ROOT, "data/xstocks_mints.csv"))) if m["symbol"] != "ANTx"]
    q1 = {r["symbol"]: r for r in csv.DictReader(open(os.path.join(ROOT, "results/q1_holders_supply.csv")))}
    now = time.time(); cut = now - WINDOW_DAYS * 86400
    daily, summary, samples = [], [], []
    unknown_progs = Counter()
    for m in mints:
        sym, mint = m["symbol"], m["mint"]
        per_day = defaultdict(lambda: [0, 0]); reservoir = []; seen_ok = 0; before = None; calls = 0
        while True:
            p = {"limit": 1000}
            if before: p["before"] = before
            s = h.rpc("getSignaturesForAddress", [mint, p]); calls += 1
            if not s: break
            stop = False
            for x in s:
                bt = x.get("blockTime") or 0
                if bt < cut: stop = True; break
                day = time.strftime("%Y-%m-%d", time.gmtime(bt))
                if x.get("err"):
                    per_day[day][1] += 1
                else:
                    per_day[day][0] += 1; seen_ok += 1
                    if len(reservoir) < SAMPLE: reservoir.append(x["signature"])
                    else:
                        j = random.randrange(seen_ok)
                        if j < SAMPLE: reservoir[j] = x["signature"]
            if stop: break
            before = s[-1]["signature"]
        for d, (ok, ko) in sorted(per_day.items()):
            daily.append({"symbol": sym, "day": d, "tx_ok": ok, "tx_failed": ko})
        # classify the sample
        sup = h.rpc("getTokenSupply", [mint])["value"]; k = float(sup["uiAmountString"]) / int(sup["amount"])
        px = float(q1[sym]["price_usd_jup"] or 0)
        cat_n, cat_amt, venues = Counter(), defaultdict(float), Counter()
        for sig in reservoir:
            tx = h.rpc("getTransaction", [sig, {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 1, "commitment": "confirmed"}])
            if not tx: continue
            cat, venue, raw, other = classify(tx, mint)
            cat_n[cat] += 1; cat_amt[cat] += raw * k
            if venue: venues[(cat, venue)] += 1
            if cat.startswith("other") or cat == "wallet transfer":
                unknown_progs.update(other)
            samples.append({"symbol": sym, "signature": sig, "category": cat, "venue": venue,
                            "xstock_moved": raw * k, "usd_moved": raw * k * px, "other_programs": " ".join(other)})
        n_s = sum(cat_n.values()) or 1
        for cat in cat_n:
            est_tx = cat_n[cat] / n_s * seen_ok
            est_usd = (cat_amt[cat] / cat_n[cat]) * est_tx * px
            summary.append({"symbol": sym, "window_days": WINDOW_DAYS, "tx_ok_total": seen_ok, "sample_n": n_s,
                            "category": cat, "sample_share": cat_n[cat] / n_s, "est_tx": round(est_tx),
                            "est_usd_moved": est_usd, "price_usd_jup": px,
                            "top_venues": "; ".join(f"{v} ({c})" for (cc, v), c in venues.most_common() if cc == cat)})
        print(f"{sym:7} tx_ok_{WINDOW_DAYS}d={seen_ok:>8} sig_calls={calls:>5} sample={n_s} {dict(cat_n)}", flush=True)

    def dump(name, rows):
        with open(os.path.join(ROOT, "results", name), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    dump("q2_daily_tx_counts.csv", daily)
    dump("q2q3_category_estimates.csv", summary)
    dump("q2q3_sample_transactions.csv", samples)
    json.dump({"run_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "window_days": WINDOW_DAYS,
               "sample_per_token": SAMPLE, "seed": SEED, "unknown_programs_top": unknown_progs.most_common(25)},
              open(os.path.join(ROOT, "results/q2q3_run_meta.json"), "w"), indent=2)
    print("OK")


if __name__ == "__main__":
    main()
