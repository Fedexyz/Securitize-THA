"""Optional: refresh data/jup.json (prices, holder counts, 24h volume) from Jupiter's public token API.
The committed data/jup.json is the snapshot used for the published results (2026-12-14 16:02 UTC);
refreshing it changes every USD figure. Usage: python3 scripts/fetch_jupiter.py"""
import csv, json, os, requests
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
mints = [r["mint"] for r in csv.DictReader(open(os.path.join(ROOT, "data/xstocks_mints.csv")))]
r = requests.get("https://lite-api.jup.ag/tokens/v2/search", params={"query": ",".join(mints)}, timeout=30)
r.raise_for_status()
toks = r.json()
assert {t["id"] for t in toks} == set(mints), "Jupiter did not return all 20 mints"
json.dump(toks, open(os.path.join(ROOT, "data/jup.json"), "w"), indent=1)
print(f"wrote data/jup.json ({len(toks)} tokens)")
