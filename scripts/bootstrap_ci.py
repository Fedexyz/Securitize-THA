"""95% bootstrap intervals for Q2/Q3: resample each token's 150-tx sample 1,000 times (seed 1),
reweight by that token's full 7-day tx count. Writes results/q2q3_bootstrap_ci.csv. Run after activity.py."""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import csv,random
from collections import defaultdict
random.seed(1)
R='results/'
est=list(csv.DictReader(open(R+'q2q3_category_estimates.csv')))
tot={r['symbol']:int(r['tx_ok_total']) for r in est}
by=defaultdict(list)
for s in csv.DictReader(open(R+'q2q3_sample_transactions.csv')): by[s['symbol']].append(s)
cats=['DEX swap','other (no balance change of the mint)','wallet transfer','DeFi lending','CEX transfer']
B=1000; res=defaultdict(list)
for _ in range(B):
    acc=defaultdict(float)
    for sym,ss in by.items():
        bs=[random.choice(ss) for _ in ss]; w=tot[sym]/len(bs)
        for s in bs:
            acc[s['category']+'|tx']+=w; acc[s['category']+'|usd']+=w*float(s['usd_moved'])
    for k,v in acc.items(): res[k].append(v)
T=sum(tot.values())
out=[]
for c in cats:
    for m in ('tx','usd'):
        v=sorted(res.get(c+'|'+m,[0]*B)+[0]*(B-len(res.get(c+'|'+m,[]))))
        lo,mid,hi=v[int(.025*B)],v[B//2],v[int(.975*B)]
        out.append([c,m,round(lo),round(mid),round(hi)])
        print(f"{c:40} {m:3} 95%CI [{lo:>14,.0f} ; {hi:>14,.0f}] median {mid:,.0f}" + (f"  tx share [{lo/T:.1%};{hi/T:.1%}]" if m=='tx' else ''))
with open(R+'q2q3_bootstrap_ci.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['category','metric','ci95_low','median','ci95_high']); w.writerows(out)