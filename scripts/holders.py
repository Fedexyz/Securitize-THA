"""Q1 + Q4 from a Solana node (Helius RPC).

For each xStocks mint (Token-2022):
  - getTokenSupply  -> raw and UI supply (cross-checked against data/supply.txt)
  - getProgramAccounts(Token-2022, memcmp mint @0, dataSlice owner+amount) -> every token account
Then:
  - Q1: token accounts > 0, unique owners, share of the top owner, per token
  - Q4: top owners by share of total USD value (ANTx excluded), labelled
        with the program that owns the owner account (getAccountInfo).

Key: HELIUS_API_KEY in .env (never printed). Usage: python3 scripts/holders.py
"""
import base64, csv, json, os, struct, sys, time
from collections import defaultdict
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN_2022 = "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb"
SYSTEM = "11111111111111111111111111111111"

# known programs -> (category, name). Source: the protocols' public program ids (official docs).
KNOWN_PROGRAMS = {
    "675kPX9MHTjS2zt1qfr1NYHuzeLXfQM9H24wFSUt1Mp8": ("DEX pool", "Raydium AMM v4"),
    "CAMMCzo5YL8w4VFF8KVHrK22GGUsp5VTaW7grrKgrWqK": ("DEX pool", "Raydium CLMM"),
    "CPMMoo8L3F4NbTegBCKVNunggL7H1ZpdTHKxQB5qKP1C": ("DEX pool", "Raydium CPMM"),
    "whirLbMiicVdio4qvUfM5KAg6Ct8VwpYzGff3uctyCc": ("DEX pool", "Orca Whirlpools"),
    "LBUZKhRxPF3XUpBCjp4YzTKgLccjZhTSDM9YuVaPwxo": ("DEX pool", "Meteora DLMM"),
    "cpamdpZCGKUy5JxQXB4dcpGPiikHawvSWAd6mEn1sGG": ("DEX pool", "Meteora DAMM v2"),
    "Eo7WjKq67rjJQSZxS6z3YkapzY3eMj6Xy8X5EQVn5UaB": ("DEX pool", "Meteora DAMM v1"),
    "pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA": ("DEX pool", "PumpSwap AMM"),
    "KLend2g3cP87fffoy8q1mQqGKjrxjC8boSyAYavgmjD": ("DeFi lending", "Kamino Lend"),
    "MFv2hWf31Z9kbCa1snEPYctwafyhdvnV7FZnsebVacA": ("DeFi lending", "marginfi v2"),
    "SQDS4ep65T869zMMBKyuUq6aD6EgTu8psMjkvj52pCf": ("multisig", "Squads v4"),
    "SMPLecH534NA9acpos4G6x7uf3LWbCAwZQE9e8ZekMu": ("multisig", "Squads v3"),
}


def load_key():
    key = os.environ.get("HELIUS_API_KEY")
    env = os.path.join(ROOT, ".env")
    if not key and os.path.exists(env):
        for line in open(env):
            if line.strip().startswith("HELIUS_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        sys.exit("HELIUS_API_KEY missing from .env (see .env.example)")
    return key


RPC = f"https://mainnet.helius-rpc.com/?api-key={load_key()}"
S = requests.Session()


def rpc(method, params, timeout=180, tries=4):
    for i in range(tries):
        try:
            r = S.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=timeout)
            if r.status_code == 429:
                time.sleep(2 * (i + 1)); continue
            j = r.json()
            if "error" in j:
                raise RuntimeError(f"{method}: {j['error']}")
            return j["result"]
        except (requests.RequestException, ValueError) as e:
            if i == tries - 1:
                raise RuntimeError(f"{method}: {type(e).__name__}") from None
            time.sleep(2 * (i + 1))


def b58(b):
    alphabet = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    n = int.from_bytes(b, "big"); out = ""
    while n: n, r = divmod(n, 58); out = alphabet[r] + out
    return "1" * (len(b) - len(b.lstrip(b"\0"))) + out


def main():
    mints = list(csv.DictReader(open(os.path.join(ROOT, "data/xstocks_mints.csv"))))
    prices = {t["id"]: (t.get("usdPrice") or 0.0) for t in json.load(open(os.path.join(ROOT, "data/jup.json")))}
    txt = {}
    for line in open(os.path.join(ROOT, "data/supply.txt")):
        p = line.split()
        if len(p) >= 2 and p[0].endswith("x"):
            txt[p[0]] = float(p[1].replace(",", ""))

    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    q1, owner_usd, owner_tokens, owner_raw_by_mint = [], defaultdict(float), defaultdict(set), {}
    snap_slot = rpc("getSlot", [{"commitment": "finalized"}])

    for m in mints:
        sym, mint = m["symbol"], m["mint"]
        sup = rpc("getTokenSupply", [mint])["value"]
        sup_raw, sup_ui = int(sup["amount"]), float(sup["uiAmountString"])
        accs = rpc("getProgramAccounts", [TOKEN_2022, {
            "encoding": "base64", "commitment": "finalized",
            "filters": [{"memcmp": {"offset": 0, "bytes": mint}}],
            "dataSlice": {"offset": 32, "length": 40}}])
        per_owner = defaultdict(int); n_pos = 0; raw_sum = 0
        for a in accs:
            d = base64.b64decode(a["account"]["data"][0])
            amt = struct.unpack("<Q", d[32:40])[0]
            if amt == 0: continue
            n_pos += 1; raw_sum += amt
            per_owner[b58(d[:32])] += amt
        top_owner, top_raw = max(per_owner.items(), key=lambda kv: kv[1]) if per_owner else ("", 0)
        # UI = raw * (supply_ui / supply_raw): handles the Token-2022 ScaledUiAmount multiplier
        k = sup_ui / sup_raw if sup_raw else 0
        px = prices.get(mint, 0.0)
        q1.append({
            "symbol": sym, "mint": mint,
            "supply_node_ui": sup_ui, "supply_txt": txt.get(sym),
            "supply_diff_pct": (sup_ui / txt[sym] - 1) * 100 if txt.get(sym) else None,
            "sum_balances_ui": raw_sum * k, "balances_vs_supply_pct": (raw_sum / sup_raw - 1) * 100 if sup_raw else None,
            "token_accounts_total": len(accs), "token_accounts_gt0": n_pos, "unique_owners_gt0": len(per_owner),
            "top_owner": top_owner, "top_owner_share": top_raw / sup_raw if sup_raw else None,
            "price_usd_jup": px, "supply_usd": sup_ui * px,
        })
        owner_raw_by_mint[sym] = (per_owner, sup_raw)
        if sym != "ANTx":
            for o, raw in per_owner.items():
                owner_usd[o] += raw * k * px; owner_tokens[o].add(sym)
        print(f"{sym:7} accounts={len(accs):>7} owners>0={len(per_owner):>7} top_share={q1[-1]['top_owner_share']:.3f}", flush=True)
        time.sleep(0.3)

    with open(os.path.join(ROOT, "results/q1_holders_supply.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(q1[0].keys())); w.writeheader(); w.writerows(q1)

    total_usd = sum(owner_usd.values())
    top = sorted(owner_usd.items(), key=lambda kv: -kv[1])[:25]
    rows = []
    for rank, (o, usd) in enumerate(top, 1):
        info = rpc("getAccountInfo", [o, {"encoding": "base64", "dataSlice": {"offset": 0, "length": 0}}])["value"]
        if info is None:
            prog, cat, name = "", "PDA with no account (check on Solscan)", ""
        else:
            prog = info["owner"]
            if prog == SYSTEM:
                cat, name = "wallet (System Program: user, CEX or issuer; check on Solscan)", ""
            else:
                cat, name = KNOWN_PROGRAMS.get(prog, ("unmapped program", ""))
        rows.append({"rank": rank, "owner": o, "usd_held": usd, "share_of_supply_usd_ex_antx": usd / total_usd,
                     "n_tokens_held": len(owner_tokens[o]), "tokens": " ".join(sorted(owner_tokens[o])),
                     "owner_account_program": prog, "label_onchain": cat, "protocol": name,
                     "label_source": "getAccountInfo(owner).owner + mappa program id",
                     "label_solscan": "", "solscan_url": f"https://solscan.io/account/{o}"})
        time.sleep(0.15)
    with open(os.path.join(ROOT, "results/q4_top_owners.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

    # ANTx: detail of the top 5 owners
    po, sr = owner_raw_by_mint["ANTx"]
    with open(os.path.join(ROOT, "results/q0_antx_top_owners.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["owner", "share_of_supply", "solscan_url"])
        for o, raw in sorted(po.items(), key=lambda kv: -kv[1])[:5]:
            w.writerow([o, raw / sr, f"https://solscan.io/account/{o}"])

    json.dump({"snapshot_slot": snap_slot, "run_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "total_usd_ex_antx": total_usd, "rpc": "Helius mainnet (chiave privata)"},
              open(os.path.join(ROOT, "results/q1_q4_run_meta.json"), "w"), indent=2)
    print("OK, snapshot slot", snap_slot, "total USD ex-ANTx", f"{total_usd:,.0f}")


if __name__ == "__main__":
    main()
