import json, sys, subprocess, time
RPC="https://api.mainnet-beta.solana.com"
toks=json.load(open(sys.argv[1])); rows=[]
for t in toks:
    r=json.loads(subprocess.run(["curl","-s","-m","30",RPC,"-H","Content-Type: application/json","-d",json.dumps({"jsonrpc":"2.0","id":1,"method":"getTokenSupply","params":[t["id"]]})],capture_output=True,text=True).stdout)
    sup=r["result"]["value"]["uiAmount"]; px=t.get("usdPrice") or 0
    rows.append((t["symbol"],sup,px,sup*px,t.get("holderCount"))); time.sleep(0.6)
rows.sort(key=lambda x:-x[3])
print(f"{'sym':8}{'supply':>14}{'price':>10}{'value_usd':>16}{'holders(jup)':>14}")
for r in rows: print(f"{r[0]:8}{r[1]:>14,.2f}{r[2]:>10,.2f}{r[3]:>16,.0f}{(r[4] or 0):>14,}")
print("TOTAL value", f"{sum(r[3] for r in rows):,.0f}")
