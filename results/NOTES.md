# Part 2A — xStocks on Solana: results Q1–Q4, checks, errors

Question: *"Do tokenized stocks actually move on-chain — and when they do, where do they go?"*

Case: the 20 xStocks (Backed/Kraken, Token-2022) on Solana.

- **Snapshot (Q1/Q4):** 14 Dec 2026, slot 481,511,569.
- **Activity window (Q2/Q3):** the 7 days to 14 Dec 2026.

## Summary

1. **Almost half of the value has never left the issuer.** The "xStocks Minter" wallet holds 42.9% of the value of the 19 tokens ($371M of $864M). Real circulating value is about **$493M**.
2. **About a quarter of circulating value sits on centralized exchanges.** Kraken, OKX, Bybit and Gate hold 26.5%. About 8% is in DeFi lending (Kamino, Jupiter Lend). **No DEX pool is among the top 25 owners.**
3. **On-chain activity is high but almost entirely automated.** There were 5.87M successful transactions in 7 days. Of these:
   - **47%** move no tokens at all (bots and empty-account creation);
   - **41%** are DEX swaps, for about **$187M** of estimated volume;
   - only **10%** are wallet-to-wallet transfers.

   As an independent signal, Jupiter classifies only **1.7%** of 24h volume as "organic".
4. **DEX volume is concentrated on Raydium CLMM** (64%) and Orca Whirlpools (19%). About 27% of swaps are routed through an aggregator.

## Planned approach vs what was done

| | First plan | What was done | Why |
|---|---|---|---|
| Source | Dune (SQL) | **Solana node (Helius RPC)**, plus Solscan for labels | The Dune account is view-only (Free plan: no query execution, no API) |
| Q1 | Holders and supply from `solana_utils.latest_balances` | Holders and supply from every token account via `getProgramAccounts` | Same measure, read directly from the node |
| Q2 | Monthly since 2025-06-30, from `tokens_solana.transfers` | **7 days**, full count plus a classified sample | About 112k tx a day on TSLAx alone: a full history from a node is not feasible |
| Q3 | Monthly DEX volume by protocol, from `dex_solana.trades` | 7-day DEX volume by protocol, estimated from the sample | As above |
| Q4 | Top 10 owners with labels | Top 25 owners, the first 16 checked on Solscan | — |

The SQL written for Dune is kept in `queries/` (q0–q4, `q2_check_action.sql`). It was checked against the real table schemas but **never executed**. The scripts actually used are in `scripts/`.

## Files

| File | Contents | Script |
|---|---|---|
| `q1_holders_supply.csv` | Per token: supply from the node and from supply.txt, sum of balances, token accounts, unique owners, issuer share, USD | `holders.py`, `aggregate_q2q3.py` |
| `q0_antx_top_owners.csv` | Top 5 ANTx owners | `holders.py` |
| `q4_top_owners.csv` | Top 25 owners by USD (ANTx excluded), with on-chain and Solscan labels and their source | `holders.py`, `label_owners.py` |
| `q4_by_category.csv` | USD by category (top 16 labelled, plus the rest) | `label_owners.py` |
| `q2_daily_tx_counts.csv` | Successful and failed tx per token per day (full count) | `activity.py` |
| `q2q3_sample_transactions.csv` | 2,705 sampled tx, with category, venue, xStock amount and USD moved | `activity.py` |
| `q2q3_category_estimates.csv` | Estimates per token × category | `activity.py` |
| `q2_by_category_7d.csv`, `q3_dex_by_venue_7d.csv` | Totals across all tokens | `aggregate_q2q3.py` |
| `q2q3_bootstrap_ci.csv` | 95% confidence intervals (bootstrap, 1,000 resamples per token) | `bootstrap_ci.py` |
| `q1_q4_run_meta.json`, `q2q3_run_meta.json` | Slot, time, parameters, unmapped programs | — |

## Key figures and how they were checked

### Q1 — holders and supply
- **Supply.** The node (`getTokenSupply`) matches `data/supply.txt` for all 20 tokens (0.0000% difference).
- **Sum of balances equals supply (0.0000% difference).** This shows that the set of token accounts read is complete.
- **Unique owners with a balance above 0.** They are within −0.07% to +0.39% of Jupiter's `holderCount` (`data/jup.json`), an independent source. The token with the most owners is NVDAx: 238,508 (Jupiter: 238,502).
- **Empty token accounts.** About 50% of all accounts are empty (NVDAx: 492,632 accounts, 248,267 with a balance). Part of this is bots bulk-creating empty accounts (see Q2).
- **Issuer share by token.** It ranges from 11.3% (MSTRx) to 83.2% (MSFTx), read with `getTokenAccountsByOwner` on the issuer wallet.

### ANTx — checked and excluded
- **Supply.** 15,000,099.98 ANTx, about $1.90B at Jupiter's price: more than twice the other 19 combined.
- **Who holds it.** **98.74%** sits in `S7vYFFWH6BjJyEsdrPQpqpYTqLTrPRK6KW3VwsJuRaS`. This wallet:
  - is the `dev` of **all 20** mints in Jupiter's metadata;
  - is named **"xStocks Minter"** on Solscan, tagged "Token Creator".
- **Conclusion.** This is issuer inventory, not distribution, so ANTx is excluded from all totals. With 2,297 owners, the distributed part is small anyway.

### Q4 — where the xStocks are (19 tokens, $863.8M at Jupiter prices)

| Category | % of total | % of circulating (excl. issuer) | Who |
|---|---|---|---|
| Issuer | 42.9% | — | xStocks Minter |
| CEX | 15.1% | 26.5% | Kraken hot and cold, OKX ×2, Bybit cold, Gate |
| Large unlabeled wallets | 11.7% | 20.5% | `9U76…` (8.6%, holds 19/19 xStocks), `9A9d…`, `3x86…` |
| DeFi lending | 4.8% | 8.3% | Kamino xStocks Market, Kamino Sentora xStocks Market, Jupiter Lend |
| Not checked (ranks 14–15) | 3.4% | 5.9% | `7ANW…`, `AsHi…` |
| Rest (beyond the top 16) | 22.1% | 38.8% | Long tail |

- **Each row's label has two sources:**
  1. The program that owns the owner account (`getAccountInfo`). System Program means a wallet; a PDA with no account, or the Jupiter Lend program, means a protocol.
  2. The account's Solscan page (public name and tags), read on 14 Dec 2026.

  The two sources never conflict.
- **No DEX pool is among the top 25 owners:** on-chain liquidity is small compared with supply.

### Q2 — how they move (7 days, 19 tokens)
- **Full count, not sampled.** There were 5,873,545 successful tx. Failed tx are excluded: on TSLAx, 58% of transactions fail.
- **Sample.** 150 successful tx per token, picked at random (reservoir sampling, seed 42) and read with `getTransaction`. ADSx has only 5.
- **Categories.** Each tx goes into the first category it matches, in this order: mint/burn, DEX swap, DeFi lending, CEX transfer, wallet transfer, then "other" (no balance of the mint changed).

| Category | Share of tx (95% CI) | Estimated tx |
|---|---|---|
| Other: the token does not move | 47.4% (44.7–50.1) | 2.79M |
| DEX swap | 41.3% (38.8–44.1) | 2.43M |
| Wallet-to-wallet transfer | 10.1% (8.7–11.5) | 0.59M |
| DeFi lending | 1.1% (0.4–2.0) | 66k |
| CEX transfer (known wallets) | 0.06% (0.01–0.14) | 3.7k |
| Mint/burn | ~0% (1 in the sample) | — |

- **What "other" is.** The most frequent programs (`8Tww5R7…`, `DiabLok…`, `DQdsmQi…`, `261eMUS…`) have no Solscan labels. They are upgradeable, closed-source programs: the typical profile of arbitrage/MEV bots. One sample tx (`2spYpA6H…`, signed by `ArueZhrV…`) bulk-creates empty token accounts (`CreateIdempotent`).
- **Only DEX swaps get a USD figure.** Rare categories have heavy tails and should not be used. For example, "CEX transfer" comes out at $186M, but that is **one** METAx tx of $118k multiplied by a weight of about 1,386 (95% CI: $7M–528M).

### Q3 — DEX volume (7 days)
- **Estimated volume.** About $187M in 7 days (95% CI: $143M–258M), or about $27M a day.
- **Independent cross-check.** Jupiter (`stats24h`, downloaded 14 Dec 2026 at 16:02 UTC) reports **$21.0M** over 24h for the same 19 tokens. That is inside our daily range ($20.4M–36.9M). Jupiter counts only **$351,871 (1.7%)** of that volume as "organic".
- **By venue.** Volume is credited to the underlying AMM, not to the aggregator.

  | Venue | Share |
  |---|---|
  | Raydium CLMM | 64.4% |
  | Orca Whirlpools | 19.3% |
  | Meteora DLMM | 8.5% |
  | Jupiter v6 (no mapped AMM) | 4.2% |
  | PumpSwap | 1.5% |
  | Others | < 1% each |

  27% of estimated swaps are routed through an aggregator (Jupiter or OKX).
- **Rough turnover.** About $187M of weekly volume on $493M circulating is about 38% a week. If only 1.7% is organic, "human" turnover is about 0.6% a week.

## Assumptions
- **Prices.** Jupiter's `usdPrice` (`data/jup.json`, 14 Dec 2026) is used for both the snapshot and the 7 days. It is an aggregator price, not read from the node. ADSx has no price, so it counts as $0.
- **Conversion to human-readable units.** UI = raw × (supply_ui / supply_raw), from `getTokenSupply`. This handles a possible Token-2022 `ScaledUiAmount` multiplier.
- **"Holder".** A distinct owner with a balance above 0, not a token account.
- **xStock moved per tx.** The sum of the positive balance changes of the mint. In a swap this is the amount traded; in a multi-hop arbitrage it may count an intermediate leg.
- **CEX labels in Q2.** Only the 6 wallets verified for Q4 count as CEX. Deposits to exchange customers' deposit addresses end up in "wallet transfer", so the CEX share in Q2 is a **floor**.
- **"DEX swap" covers only mapped DEX programs.** These are 17 program ids, listed in `activity.py`. Swaps on unmapped venues end up in "wallet transfer" or "other", so the DEX share is also a **floor**.
- **Monthly trend since June 2025.** Not computed (see the table above).

## Errors found and fixed ("Working with AI" log)
1. **Dune was not usable.**
   - What happened: the plan assumed the authenticated Dune connector could execute queries, but the MCP server reported the account as read-only. Dune's documentation confirms that today's Free plan is view-only, and the free trial for new accounts was not available here. This was confirmed by trying on dune.com.
   - **Fix:** switched to a Helius node with a free key, kept in `.env` and never printed.
2. **Dune's `prices.*` does not cover Solana.**
   - What happened: `labels.owner_addresses.address` is also varbinary, built for EVM. Both issues surfaced by reading the schemas before writing SQL.
   - **Fix:** the Dune SQL moved to `rwa_multichain.balances_enriched`. It was then never executed.
3. **v1 transactions.**
   - What happened: `getTransaction` with `maxSupportedTransactionVersion: 0` failed on some tx with *"Transaction version (1) is not supported"*.
   - **Fix:** set it to 1.
4. **Wrong issuer share for MSTRx.**
   - What happened: the first version recorded only the top owner of each token. On MSTRx that is Kraken, so the issuer share came out as 0%.
   - **Fix:** `getTokenAccountsByOwner` on the issuer wallet, which gives 11.3%.
5. **Unstable USD extrapolation.**
   - What happened: "CEX transfer = $186M" came from a single sample multiplied by a weight of about 1,386.
   - **Fix:** bootstrap with 95% CIs, and the rule "report USD only for categories with a large sample", which means DEX only.
6. **The 47% "other" was a hypothesis to check.**
   - What happened: it could not be called "bots" without evidence.
   - **Fix:** before interpreting it that way, the most frequent programs and one sample transaction were checked on Solscan.
7. **Headline metric from an off-chain source.**
   - What happened: the first dashboard had "1.7% organic" as a headline figure. That number is Jupiter's classification, not something measured on-chain.
   - **Fix:** it was replaced with "10.1% wallet-to-wallet transfers", measured from the node. Jupiter's figure is kept only as a cross-check.
8. **Steps run by hand in the session.**
   - What happened: the owner labels, the bootstrap and the dashboard CSVs were first computed with one-off code.
   - **Fix:** they were turned into scripts (`label_owners.py`, `bootstrap_ci.py`, `dashboard_data.py`), each checked to reproduce the published files byte for byte.

## Reproducibility
See the README. `./run_all.sh` rebuilds everything:

- `holders.py` takes about 3 minutes.
- `activity.py` takes about 15 minutes, with about 12,000 RPC calls.
- It needs `HELIUS_API_KEY` in `.env`.

Numbers change with every run, because the chain is live and the sample depends on the window. The committed CSVs are the snapshot behind the published page.

## Dashboard
- **Published page:** https://claude.ai/artifact/Y7zcHCBe6yn7RbZzJJFapS. Built by `scripts/build_static.py` from the CSVs in `results/dashboard/`, with every number embedded.
- **Interactive version:** `results/dashboard/index.html`, for the Claude dashboard format. It reads the same CSVs.
