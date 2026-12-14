"""Aggregate the results of activity.py (Q2/Q3) and recompute the issuer share per token (Q1)."""
import csv, os, sys
from collections import defaultdict
sys.argv = sys.argv[:1]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import holders as h
R = os.path.join(h.ROOT, "results")
AGG = {"Jupiter v6 (aggregatore)", "Jupiter Order Engine", "OKX DEX router"}
est = list(csv.DictReader(open(f"{R}/q2q3_category_estimates.csv")))
smp = list(csv.DictReader(open(f"{R}/q2q3_sample_transactions.csv")))
tot_ok = {r["symbol"]: int(r["tx_ok_total"]) for r in est}
n_s = {r["symbol"]: int(r["sample_n"]) for r in est}

# Q2: by category (all tokens)
cat_tx, cat_usd = defaultdict(float), defaultdict(float)
for r in est:
    cat_tx[r["category"]] += float(r["est_tx"]); cat_usd[r["category"]] += float(r["est_usd_moved"])
T = sum(tot_ok.values()); U = sum(v for k, v in cat_usd.items())
with open(f"{R}/q2_by_category_7d.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["category", "est_tx_7d", "share_tx", "est_usd_7d", "share_usd"])
    for k in sorted(cat_tx, key=lambda k: -cat_tx[k]):
        w.writerow([k, round(cat_tx[k]), cat_tx[k] / T, round(cat_usd[k]), cat_usd[k] / U if U else 0])
        print(f"{k:42} tx={cat_tx[k]:>11,.0f} ({cat_tx[k]/T:5.1%})  usd={cat_usd[k]:>14,.0f} ({cat_usd[k]/U:5.1%})")
print(f"TOT tx_ok_7d={T:,}  usd estimated={U:,.0f}")

# Q3: DEX volume by venue (underlying AMM; aggregator only if no known AMM)
ven_usd, ven_n = defaultdict(float), defaultdict(float)
for s in smp:
    if s["category"] != "DEX swap": continue
    wgt = tot_ok[s["symbol"]] / n_s[s["symbol"]]
    vs = [v.strip() for v in s["venue"].split(";") if v.strip()]
    amm = [v for v in vs if v not in AGG] or vs
    for v in amm:
        ven_usd[v] += float(s["usd_moved"]) * wgt / len(amm); ven_n[v] += wgt / len(amm)
via_agg = sum(tot_ok[s["symbol"]] / n_s[s["symbol"]] for s in smp if s["category"] == "DEX swap" and any(a in s["venue"] for a in AGG))
VU = sum(ven_usd.values()); VN = sum(ven_n.values())
with open(f"{R}/q3_dex_by_venue_7d.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["venue", "est_swaps_7d", "est_usd_7d", "share_usd"])
    for k in sorted(ven_usd, key=lambda k: -ven_usd[k]):
        w.writerow([k, round(ven_n[k]), round(ven_usd[k]), ven_usd[k] / VU])
        print(f"{k:28} swaps={ven_n[k]:>9,.0f} usd={ven_usd[k]:>13,.0f} ({ven_usd[k]/VU:5.1%})")
print(f"DEX swaps estimated={VN:,.0f}, via aggregator={via_agg/VN:.0%}; DEX volume 7d ~ {VU:,.0f} USD")

# Q1: issuer share per token (getTokenAccountsByOwner, one call)
res = h.rpc("getTokenAccountsByOwner", ["S7vYFFWH6BjJyEsdrPQpqpYTqLTrPRK6KW3VwsJuRaS", {"programId": h.TOKEN_2022}, {"encoding": "jsonParsed"}])
iss = defaultdict(int)
for a in res["value"]:
    i = a["account"]["data"]["parsed"]["info"]; iss[i["mint"]] += int(i["tokenAmount"]["amount"])
q1 = list(csv.DictReader(open(f"{R}/q1_holders_supply.csv")))
for r in q1:
    sup = h.rpc("getTokenSupply", [r["mint"]])["value"]
    r["issuer_share"] = iss.get(r["mint"], 0) / int(sup["amount"])
    r["circulating_usd_ex_issuer"] = float(r["supply_usd"]) * (1 - r["issuer_share"])
with open(f"{R}/q1_holders_supply.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(q1[0].keys())); w.writeheader(); w.writerows(q1)
c = sum(r["circulating_usd_ex_issuer"] for r in q1 if r["symbol"] != "ANTx")
print(f"circulating ex issuer (19 tokens) = {c:,.0f} USD; MSTRx issuer_share = {[r['issuer_share'] for r in q1 if r['symbol']=='MSTRx'][0]:.1%}")
