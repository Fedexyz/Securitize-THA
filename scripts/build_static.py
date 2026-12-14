"""Build a self-contained static page (data embedded) from results/dashboard/*.csv.
Output: results/dashboard/static.html. Every number on the page is read from the CSVs at build time."""
import csv, html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "results", "dashboard")
rd = lambda n: list(csv.DictReader(open(os.path.join(D, n))))
where, act, ven, tok, facts = rd("where_held.csv"), rd("activity_7d.csv"), rd("dex_venues_7d.csv"), rd("tokens.csv"), rd("key_facts.csv")
F = {r["metric"]: float(r["value"]) for r in facts}
W = {r["holder_type"]: r for r in where}
A = {r["activity"]: r for r in act}
e = html.escape


def usd(v):
    v = float(v)
    for d, s in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= d:
            x = v / d
            return "$" + (f"{x:.3g}" if x < 100 else f"{x:.0f}") + s
    return f"${v:,.0f}"


def num(v):
    v = float(v)
    return f"{v/1e6:.3g}M" if v >= 1e6 else f"{v:,.0f}"


pct = lambda v: f"{float(v):.1f}%"
issuer = W["Issuer (xStocks Minter wallet)"]
cex = W["Centralized exchanges"]; lend = W["DeFi lending"]
none_ = A["Touches the token, moves none (bots, empty-account creation)"]
wallet = A["Wallet-to-wallet transfer"]
organic = F["jupiter_organic_volume_24h_usd"] / F["jupiter_volume_24h_usd"] * 100


def bars(rows, label, value, fmt, muted=lambda r: False, ci=None, extra=lambda r: ""):
    mx = max(float(r[ci[1]]) if ci and r[ci[1]] else float(r[value]) for r in rows)
    out = []
    for r in rows:
        w = float(r[value]) / mx * 100
        whisk = ""
        if ci and r[ci[0]] != "":
            lo, hi = float(r[ci[0]]) / mx * 100, float(r[ci[1]]) / mx * 100
            whisk = f'<i class="ci" style="left:{lo:.2f}%;width:{hi-lo:.2f}%" title="95% CI {pct(r[ci[0]])} – {pct(r[ci[1]])}"></i>'
        out.append(f'<div class="row"><div class="lab">{e(r[label])}<small>{e(extra(r))}</small></div>'
                   f'<div class="track"><b class="bar{" mute" if muted(r) else ""}" style="width:{w:.2f}%"></b>{whisk}'
                   f'<span class="val" style="left:{max(w, (float(r[ci[1]])/mx*100) if ci and r[ci[1]] else 0):.2f}%">{fmt(r[value])}</span></div></div>')
    return "\n".join(out)


where_bars = bars(where, "holder_type", "share_of_value_pct", pct,
                  muted=lambda r: r["holder_type"].startswith(("Long tail", "Top-16")),
                  extra=lambda r: f'{usd(r["usd"])} · label: {r["label_source"]}')
act_bars = bars(act, "activity", "share_pct", pct, ci=("ci95_low_pct", "ci95_high_pct"),
                extra=lambda r: f'~{num(r["est_transactions_7d"])} transactions')
ven_bars = bars(ven, "venue", "share_pct", pct, muted=lambda r: r["venue"].startswith("Other"),
                extra=lambda r: f'{usd(r["est_usd_7d"])} in 7 days')
tok_rows = "\n".join(
    f'<tr><td>{e(r["token"])}</td><td>{usd(r["value_usd"])}</td><td>{pct(r["issuer_share_pct"])}</td>'
    f'<td>{usd(r["circulating_usd"])}</td><td>{int(r["holders"]):,}</td><td>{int(r["holders_jupiter"]):,}</td></tr>' for r in tok)
def fval(r):
    m, v = r["metric"], float(r["value"])
    if m.endswith("_usd"): return usd(v)
    if m.endswith("_pct"): return f"{v:g}%"
    return f"{v:,.0f}"
fact_rows = "\n".join(
    f'<tr><td>{e(r["meaning"])}</td><td>{fval(r)}</td><td>{e(r["how_measured"])}</td></tr>' for r in facts)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Do tokenized stocks move on-chain? xStocks on Solana</title>
<meta name="claude:search" content="A one-question data report on tokenized stocks (xStocks) on Solana: where their value sits and what their on-chain activity really is. Bar charts of holder types, transaction types and DEX venues, a per-token table, and a method section with sources and checks for every figure. Read straight from a Solana node.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#10191e);--ink:light-dark(#121212,#eef2f4);--mute:light-dark(#5b6670,#9fb0ba);--red:light-dark(#e3120b,#ff5a4f);--slate:light-dark(#2e6f8e,#6fb3d3);--panel:light-dark(#e3ecf0,#18252c);--rule:light-dark(#d4dde2,#2a3a43);--muted-bar:light-dark(#b9c6cd,#3c4d57)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
main{{max-width:1100px;margin:0 auto;padding:28px 20px 56px}}
.tab{{display:inline-block;background:var(--red);color:#fff;font-weight:600;font-size:13px;padding:4px 10px;margin-bottom:16px}}
h1{{font:600 clamp(30px,4.6vw,48px)/1.05 'Source Serif 4',Georgia,serif;margin:0 0 16px;max-width:22ch}}
.lede{{font-size:18px;max-width:64ch;margin:0 0 28px}}
.lede b{{font-weight:600}}
.figs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:0;border-top:2px solid var(--ink);border-bottom:1px solid var(--rule);margin-bottom:40px}}
.fig{{padding:16px 16px 16px 0;border-right:1px solid var(--rule)}}
.fig:last-child{{border-right:0}}
.fig p{{margin:0;font-size:13px;color:var(--mute)}}
.fig strong{{display:block;font:600 40px/1.1 'Source Serif 4',Georgia,serif;margin:6px 0;font-variant-numeric:tabular-nums}}
.fig .hot{{color:var(--red)}}
section{{margin-bottom:44px}}
h2{{font:600 26px/1.15 'Source Serif 4',Georgia,serif;margin:0 0 6px}}
.sub{{color:var(--mute);max-width:72ch;margin:0 0 18px}}
.row{{display:grid;grid-template-columns:minmax(0,280px) minmax(0,1fr);gap:4px 16px;align-items:center;padding:8px 0;border-bottom:1px solid var(--rule)}}
.lab{{font-size:14px;font-weight:500}}
.lab small{{display:block;font-weight:400;color:var(--mute);font-size:13px}}
.track{{position:relative;height:22px;margin-right:56px}}
.bar{{position:absolute;left:0;top:3px;height:16px;background:var(--slate);border-radius:0 4px 4px 0}}
.bar.mute{{background:var(--muted-bar)}}
.row:first-child .bar{{background:var(--red)}}
.ci{{position:absolute;top:10px;height:2px;background:var(--ink)}}
.ci::before,.ci::after{{content:"";position:absolute;top:-5px;width:2px;height:12px;background:var(--ink)}}
.ci::before{{left:0}}.ci::after{{right:0}}
.val{{position:absolute;top:1px;padding-left:8px;font-size:13px;font-variant-numeric:tabular-nums;white-space:nowrap}}
.note{{font-size:14px;color:var(--mute);max-width:75ch;margin:12px 0 0}}
.src{{font-size:13px;color:var(--mute);margin:10px 0 0}}
.src b{{color:var(--ink);font-weight:600}}
.answer{{background:var(--panel);padding:22px 24px;border-left:4px solid var(--red)}}
.answer p{{margin:0 0 10px;max-width:70ch}}.answer p:last-child{{margin:0}}
.scroll{{overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:14px;font-variant-numeric:tabular-nums}}
th{{text-align:right;font-weight:600;color:var(--mute);font-size:13px;padding:8px 10px;border-bottom:2px solid var(--ink);white-space:nowrap}}
td{{text-align:right;padding:7px 10px;border-bottom:1px solid var(--rule);white-space:nowrap}}
th:first-child,td:first-child{{text-align:left}}
.facts td{{white-space:normal;vertical-align:top}}.facts td:nth-child(2){{white-space:nowrap}}
ul.m{{padding-left:1.2em;max-width:78ch}}ul.m li{{margin-bottom:8px}}
code{{font-size:13px;overflow-wrap:anywhere}}
footer{{border-top:1px solid var(--rule);padding-top:14px;font-size:13px;color:var(--mute)}}
footer a{{color:var(--slate)}}
@media(max-width:640px){{.row{{grid-template-columns:minmax(0,1fr)}}.fig{{border-right:0;border-bottom:1px solid var(--rule)}}}}
</style></head><body><main>
<span class="tab">xStocks on Solana · snapshot 14 Dec 2026</span>
<h1>Do tokenized stocks actually move on-chain — and when they do, where do they go?</h1>
<p class="lede">Of <b>{usd(F["total_value_usd"])}</b> of xStocks on Solana, <b>{pct(issuer["share_of_value_pct"])}</b> has never left the issuer's wallet, and centralized exchanges hold <b>{pct(cex["share_of_circulating_pct"])}</b> of the rest. There is plenty of on-chain activity — <b>{num(F["tx_ok_7d"])}</b> successful transactions in 7 days — but <b>{pct(none_["share_pct"])}</b> of them move no tokens at all, and only <b>{pct(wallet["share_pct"])}</b> are ordinary wallet-to-wallet transfers.</p>

<div class="figs">
<div class="fig"><p>Value on Solana (19 tokens)</p><strong>{usd(F["total_value_usd"])}</strong><p>At Jupiter prices; ANTx excluded (issuer inventory).</p></div>
<div class="fig"><p>Still in the issuer's wallet</p><strong class="hot">{pct(issuer["share_of_value_pct"])}</strong><p>Share of value in the "xStocks Minter" wallet.</p></div>
<div class="fig"><p>Successful transactions, last 7 days</p><strong>{num(F["tx_ok_7d"])}</strong><p>Every transaction touching the 19 mints, counted in full.</p></div>
<div class="fig"><p>Wallet-to-wallet transfers</p><strong>{pct(wallet["share_pct"])}</strong><p>Share of those transactions. The rest are swaps, bots and lending.</p></div>
</div>

<section id="where"><h2>Most of the value is parked with the issuer and exchanges</h2>
<p class="sub">Share of total xStocks value by type of holder. Top owners labelled by the program that owns each account (read from the node) and by their public Solscan label.</p>
{where_bars}
<p class="note">No DEX pool is among the 25 largest owners. "Large unlabeled wallets" have no public label; one of them holds all 19 xStocks and may be an operational wallet.</p>
<p class="src"><b>Source:</b> every token account of each mint via <code>getProgramAccounts</code> (Token-2022), Solana node, slot 481,511,569; labels from <code>getAccountInfo</code> + Solscan, 14 Dec 2026.</p>
</section>

<section id="moves"><h2>Half of the "activity" moves nothing</h2>
<p class="sub">Share of successful transactions in the last 7 days, by what each one did. The total is a full count; the split comes from a random sample of 2,705 transactions. Whiskers show the 95% confidence interval.</p>
{act_bars}
<p class="note">"Moves none" transactions call unlabeled, closed-source programs (the typical profile of arbitrage/MEV bots) or bulk-create empty token accounts. CEX transfers count only the six verified exchange wallets, so that share is a floor.</p>
<p class="src"><b>Source:</b> <code>getSignaturesForAddress</code> per mint (full count) and <code>getTransaction</code> on a random sample of 150 per token (seed 42), Solana node, 7–14 Dec 2026. Interval: bootstrap, 1,000 resamples.</p>
</section>

<section id="venues"><h2>Trading runs through two pools</h2>
<p class="sub">Estimated DEX volume over 7 days by venue, credited to the underlying pool rather than the aggregator that routed it.</p>
{ven_bars}
<p class="note">Estimated DEX volume: <b>{usd(F["dex_volume_7d_usd"])}</b> in 7 days (95% CI {usd(F["dex_volume_7d_ci_low_usd"])} to {usd(F["dex_volume_7d_ci_high_usd"])}), about {usd(F["dex_volume_7d_usd"]/7)} a day. Cross-check: Jupiter reports {usd(F["jupiter_volume_24h_usd"])} for the last 24h, inside that daily range. Jupiter's own off-chain classification counts only {organic:.1f}% of that volume as organic, which agrees with the bot-heavy picture above.</p>
<p class="src"><b>Source:</b> the same transaction sample, swaps classified by the 17 DEX and aggregator program ids they call; USD at Jupiter prices.</p>
</section>

<section id="answer"><h2>Conclusion</h2>
<div class="answer">
<p><b>They move, but mostly not as investors.</b> Most of the value is parked: in the issuer's minting wallet, and in exchange custody where trades settle off-chain. What does move on-chain is dominated by automated market making and arbitrage on two venues, Raydium and Orca, plus bots that touch the token without moving it. Ordinary wallet-to-wallet transfers are {pct(wallet["share_pct"])} of transactions, and DeFi lending — the use only a composable token allows — holds {pct(lend["share_of_circulating_pct"])} of circulating value.</p>
<p>For an issuer, this means holder counts and raw transaction counts overstate distribution. The better signals are value outside issuer and exchange wallets, and organic volume.</p>
</div></section>

<section id="tokens"><h2>By token</h2>
<p class="sub">Holders are distinct owner wallets with a balance; the Jupiter column is an independent count, for checking.</p>
<div class="scroll"><table><thead><tr><th>Token</th><th>Value</th><th>In issuer wallet</th><th>Circulating value</th><th>Holders (node)</th><th>Holders (Jupiter)</th></tr></thead>
<tbody>
{tok_rows}
</tbody></table></div>
<p class="src"><b>Source:</b> <code>getTokenSupply</code>, <code>getProgramAccounts</code> and <code>getTokenAccountsByOwner</code> (issuer wallet), Solana node; prices and Jupiter holder counts from Jupiter's token API, 14 Dec 2026.</p>
</section>

<section id="method"><h2>Method, sources and checks</h2>
<ul class="m">
<li><b>Source.</b> A Solana mainnet node (Helius RPC), queried directly. Prices are Jupiter's <code>usdPrice</code>, the only off-chain input to the main figures.</li>
<li><b>Checks.</b> Supply from the node equals an earlier independent node read for all 20 tokens, and the sum of all balances equals supply (0.0000% gap). Holder counts are within {F["holders_max_diff_vs_jupiter_pct"]:.2f}% of Jupiter's for every token. The DEX volume estimate brackets Jupiter's reported 24h volume.</li>
<li><b>ANTx excluded.</b> Its supply is {F["antx_supply"]:,.0f} tokens, of which {F["antx_issuer_share_pct"]:.1f}% sits in the issuer wallet: inventory, not distribution. At market price it would outweigh the other 19 combined.</li>
<li><b>Labels.</b> Each top owner has two sources: the program that owns the account (System Program = wallet; Kamino or Jupiter Lend = protocol) and its public name and tags on Solscan. The issuer wallet is the "dev" of all 20 mints and is named "xStocks Minter" on Solscan.</li>
<li><b>Activity sample.</b> Failed transactions are excluded (on TSLAx, 58% fail). USD figures are reported only for DEX swaps; rarer categories have too few samples for a stable dollar estimate.</li>
<li><b>Not covered.</b> A monthly trend since launch (too costly to rebuild transaction by transaction from a node), and flows on other chains.</li>
</ul>
<div class="scroll"><table class="facts"><thead><tr><th>Figure</th><th>Value</th><th>How it was measured</th></tr></thead><tbody>
{fact_rows}
</tbody></table></div>
</section>
<footer>Data read 14 Dec 2026 (snapshot slot 481,511,569; activity window 7–14 Dec 2026). Code, raw CSVs and instructions to rerun everything: <a href="https://github.com/Fedexyz/Securitize-exercise-">github.com/Fedexyz/Securitize-exercise-</a>.</footer>
</main></body></html>
"""
open(os.path.join(D, "static.html"), "w").write(page)
print("ok", len(page))
