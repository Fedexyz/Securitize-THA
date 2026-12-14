"""Q4 labels: owner -> category + public Solscan label (read by hand on 2026-12-14), then value by category.
Rewrites results/q4_top_owners.csv with labels and writes results/q4_by_category.csv. Run after holders.py.
dashboard_data.py maps these category values to the labels shown on the page."""
import csv, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
L={ # owner: (category, Solscan public name or tag), read 2026-12-14
"S7vYFFWH6BjJyEsdrPQpqpYTqLTrPRK6KW3VwsJuRaS":("issuer","xStocks Minter (tag: Token Creator)"),
"9U76mo3WuP28s4kYJ9CMH1CiQh6Ph3r5Zg5awZM5vMQd":("unlabeled wallet","no label; holds 19/19 xStocks"),
"6LY1JzAFVZsP2a2xKrtU6znQMQ5h4i7tocWdgrkZzkzF":("CEX","Kraken Hot Wallet (6LY1J)"),
"2Z7zhqp1eddmHNmEqexftST6DFPWmoL4QqfgiG5uJMJx":("DeFi lending","Kamino Lending xStocks Market Authority"),
"41Mjig92SfveWPKkqis78hF3a75cpe96n1uuVuMAdkJF":("CEX","Kraken Cold Wallet (41Mjig)"),
"9A9dUreQvTNoqNrqQC2DN1onfZWBtCBsTiuA6oGXZwc6":("unlabeled wallet","no label; 162k SOL"),
"42brAgAVNzMBP7aaktPvAmBSPEkehnFQejiZc53EpJFd":("CEX","Bybit Cold Wallet 1"),
"3LzmBquLMap6ak2ofyeDbH99VhJ84k336RJzkLBwq3b1":("CEX","OKX Cold Wallet (3LzmB)"),
"3x86a8mi6ryFNYjAr822YSh6KRGq1YGBJLxoUjx2VUYh":("unlabeled wallet","no label"),
"CBEADkb8TZAXHjVE3zwad4L995GZE7rJcacJ7asebkVG":("CEX","OKX Cold Wallet (CBEAD)"),
"CLNEVwuSAiGsvPtE74yLhda4beNfd8qfZXVKkUcAJZDL":("CEX","tag: gate / Deposit Address"),
"7s1da8DduuBFqGra5bJBjpnvL5E9mGzCuMk1Qkh4or2Z":("DeFi lending","Jupiter Lend: Supply Vault Owner"),
"FTmExFvqBTvVasMJZdh5ZTcJxr7MRQcR43LqUD6vbbPB":("DeFi lending","Kamino Lending Sentora xStocks Market Authority"),
}
rows=list(csv.DictReader(open('results/q4_top_owners.csv')))
iss=float(rows[0]['usd_held']); tot=float(rows[0]['usd_held'])/float(rows[0]['share_of_supply_usd_ex_antx'])
for r in rows:
    cat,lab=L.get(r['owner'],("not checked",""))
    r['category_final']=cat; r['label_solscan']=lab
    r['label_source']=("Solscan account page (2026-12-14); " if r['owner'] in L else "")+"getAccountInfo(owner).owner"
    r['share_of_circulating_usd']= "" if cat=="issuer" else float(r['usd_held'])/(tot-iss)
with open('results/q4_top_owners.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import defaultdict
agg=defaultdict(float)
for r in rows[:16]: agg[r['category_final']]+=float(r['usd_held'])
agg['rest (beyond top 16)']=tot-sum(float(r['usd_held']) for r in rows[:16])
with open('results/q4_by_category.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['category','usd','share_total_ex_antx','share_circulating'])
    for k,v in sorted(agg.items(),key=lambda kv:-kv[1]):
        w.writerow([k,round(v),v/tot,"" if k=="issuer" else v/(tot-iss)])
        print(f"{k:28} {v:>14,.0f} {v/tot:6.1%} {'' if k=='issuer' else f'{v/(tot-iss):6.1%}'}")