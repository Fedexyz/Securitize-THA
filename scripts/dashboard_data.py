"""Build the dashboard CSVs (results/dashboard/*.csv) from the raw results of holders.py and aggregate_q2q3.py."""
import csv, json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R='results/'; D=R+'dashboard/'
def w(name, rows):
    with open(D+name,'w',newline='') as f:
        x=csv.DictWriter(f,fieldnames=list(rows[0].keys())); x.writeheader(); x.writerows(rows)
# 1 holders by category
cat=list(csv.DictReader(open(R+'q4_by_category.csv')))
names={'issuer':('Issuer (xStocks Minter wallet)','Solscan public name + Jupiter "dev" field'),
 'CEX':('Centralized exchanges','Solscan labels: Kraken x2, OKX x2, Bybit, Gate'),
 'unlabeled wallet':('Large unlabeled wallets','No Solscan label (3 wallets)'),
 'DeFi lending':('DeFi lending','Solscan labels: Kamino x2, Jupiter Lend'),
 'not checked':('Top-16 owners not yet labeled','2 wallets not checked on Solscan'),
 'rest (beyond top 16)':('Long tail (all other holders)','Holders outside the top 16')}
order=['issuer','CEX','unlabeled wallet','DeFi lending','not checked','rest (beyond top 16)']
by={r['category']:r for r in cat}
rows=[]
for k in order:
    r=by[k]; rows.append({'holder_type':names[k][0],'usd':int(r['usd']),'share_of_value_pct':round(float(r['share_total_ex_antx'])*100,1),
      'share_of_circulating_pct':'' if k=='issuer' else round(float(r['share_circulating'])*100,1),'label_source':names[k][1]})
w('where_held.csv',rows)
# 2 activity
ci={(r['category'],r['metric']):r for r in csv.DictReader(open(R+'q2q3_bootstrap_ci.csv'))}
q2=list(csv.DictReader(open(R+'q2_by_category_7d.csv')))
T=sum(float(r['est_tx_7d']) for r in q2)
cn={'other (no balance change of the mint)':'Touches the token, moves none (bots, empty-account creation)',
 'DEX swap':'DEX swap','wallet transfer':'Wallet-to-wallet transfer','DeFi lending':'DeFi lending',
 'CEX transfer':'Transfer to/from a known CEX wallet','mint/burn':'Mint or burn (issuer)'}
rows=[]
for r in q2:
    c=r['category']; lo=hi=''
    if (c,'tx') in ci: lo=round(float(ci[(c,'tx')]['ci95_low'])/T*100,1); hi=round(float(ci[(c,'tx')]['ci95_high'])/T*100,1)
    rows.append({'activity':cn[c],'est_transactions_7d':int(r['est_tx_7d']),'share_pct':round(float(r['share_tx'])*100,1),'ci95_low_pct':lo,'ci95_high_pct':hi})
w('activity_7d.csv',rows)
# 3 venues
v=list(csv.DictReader(open(R+'q3_dex_by_venue_7d.csv')))
top=[r for r in v if float(r['share_usd'])>=0.01]; rest=[r for r in v if float(r['share_usd'])<0.01]
rows=[{'venue':r['venue'].replace(' (aggregatore)',' (no mapped AMM)'),'est_usd_7d':int(r['est_usd_7d']),'share_pct':round(float(r['share_usd'])*100,1)} for r in top]
rows.append({'venue':f'Other ({len(rest)} venues)','est_usd_7d':sum(int(r['est_usd_7d']) for r in rest),'share_pct':round(sum(float(r['share_usd']) for r in rest)*100,1)})
w('dex_venues_7d.csv',rows)
# 4 per token
rows=[]
for r in csv.DictReader(open(R+'q1_holders_supply.csv')):
    if r['symbol'] in ('ANTx','ADSx'): continue
    rows.append({'token':r['symbol'],'value_usd':round(float(r['supply_usd'])),'holders':int(r['unique_owners_gt0']),
      'issuer_share_pct':round(float(r['issuer_share'])*100,1),'circulating_usd':round(float(r['circulating_usd_ex_issuer'])),
      'holders_jupiter':None})
jup={t['symbol']:t.get('holderCount') for t in json.load(open('data/jup.json'))}
for r in rows: r['holders_jupiter']=jup[r['token']]
rows.sort(key=lambda r:-r['value_usd']); w('tokens.csv',rows)
# 5 headline + checks
ci={(r['category'],r['metric']):r for r in csv.DictReader(open(R+'q2q3_bootstrap_ci.csv'))}
q1=list(csv.DictReader(open(R+'q1_holders_supply.csv'))); ex=[r for r in q1 if r['symbol']!='ANTx']
t=json.load(open('data/jup.json'))
s=lambda x,k:(x.get('stats24h') or {}).get(k) or 0
jv=sum(s(x,'buyVolume')+s(x,'sellVolume') for x in t if x['symbol']!='ANTx')
jo=sum(s(x,'buyOrganicVolume')+s(x,'sellOrganicVolume') for x in t if x['symbol']!='ANTx')
dex=ci[('DEX swap','usd')]; antx=[r for r in q1 if r['symbol']=='ANTx'][0]
hdiff=round(max(abs(int(r['unique_owners_gt0'])-jup[r['symbol']])/jup[r['symbol']]*100 for r in q1 if jup.get(r['symbol'])),2)
facts=[
 ('total_value_usd', round(sum(float(r['supply_usd']) for r in ex)), 'Value of the 19 xStocks (ANTx excluded) at Jupiter prices', 'getTokenSupply (node) x Jupiter usdPrice'),
 ('circulating_value_usd', round(sum(float(r['circulating_usd_ex_issuer']) for r in ex)), 'Value outside the issuer wallet', 'getTokenAccountsByOwner on issuer wallet (node)'),
 ('tx_ok_7d', sum(int(r['est_transactions_7d']) for r in csv.DictReader(open(D+'activity_7d.csv'))), 'Successful transactions touching the 19 mints, last 7 days', 'getSignaturesForAddress per mint (node), full count'),
 ('dex_volume_7d_usd', round(float(dex['median'])), 'Estimated DEX volume, last 7 days (bootstrap median)', 'Random sample of 2,705 tx, getTransaction (node)'),
 ('dex_volume_7d_ci_low_usd', round(float(dex['ci95_low'])), 'DEX volume 7d, 95% CI low', 'bootstrap, 1,000 resamples'),
 ('dex_volume_7d_ci_high_usd', round(float(dex['ci95_high'])), 'DEX volume 7d, 95% CI high', 'bootstrap, 1,000 resamples'),
 ('jupiter_volume_24h_usd', round(jv), 'Jupiter-reported 24h volume, same 19 tokens', 'Jupiter token API stats24h, fetched 2026-12-14 16:02 UTC'),
 ('jupiter_organic_volume_24h_usd', round(jo), 'Of which "organic" per Jupiter', 'Jupiter token API stats24h'),
 ('antx_supply', round(float(antx['supply_node_ui'])), 'ANTx supply (excluded)', 'getTokenSupply (node)'),
 ('antx_issuer_share_pct', round(float(antx['issuer_share'])*100,1), 'Share of ANTx in the issuer wallet', 'getTokenAccountsByOwner (node)'),
 ('holders_max_diff_vs_jupiter_pct', hdiff, 'Largest gap between node holder count and Jupiter holderCount, any token', 'node vs Jupiter'),
]
with open(D+'key_facts.csv','w',newline='') as f:
    x=csv.writer(f); x.writerow(['metric','value','meaning','how_measured']); x.writerows(facts)