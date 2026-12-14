# Do tokenized stocks actually move on-chain — and when they do, where do they go?

**xStocks (Backed / Kraken) on Solana, read directly from a Solana node.**

- **Dashboard:** https://claude.ai/artifact/Y7zcHCBe6yn7RbZzJJFapS
- **Snapshot:** 14 Dec 2026, slot 481,511,569; activity window 7–14 Dec 2026.

## Short answer

Of about $864M of xStocks on Solana (19 tokens, ANTx excluded), 42.9% has never left the issuer's minting wallet. Centralized exchanges hold 26.5% of the rest.

In 7 days the 19 mints had 5.87M successful transactions:

| What the transaction did | Share | 95% CI |
|---|---|---|
| Moved no tokens at all (bots, empty-account creation) | 47.4% | 44.7–50.1% |
| DEX swap | 41.3% | 38.8–44.1% |
| Ordinary wallet-to-wallet transfer | 10.1% | 8.7–11.5% |
| DeFi lending | 1.1% | 0.4–2.0% |

DEX trading runs mostly through Raydium CLMM (64%) and Orca (19%). The tokens move, but mostly not as investors.

## Run it

Requirements:

- Python 3.9 or later.
- `requests`.
- A Solana RPC key. A free [Helius](https://www.helius.dev) key is enough.

```bash
pip install -r requirements.txt
```

```bash
cp .env.example .env   # then put your key in .env
```

```bash
bash run_all.sh
```

`run_all.sh` runs these steps in order. Each step can also be run on its own.

| Step | Script | What it does | RPC methods |
|---|---|---|---|
| 1 | `scripts/holders.py` | Supply, every token account, holders, top 25 owners and their owning program (Q1, Q4) | `getTokenSupply`, `getProgramAccounts` (Token-2022), `getAccountInfo` |
| 2 | `scripts/label_owners.py` | Adds the public Solscan label of each top owner (read by hand, listed in the script) and totals value by holder type | none |
| 3 | `scripts/activity.py` | Full 7-day transaction count per mint, plus a random sample of 150 successful transactions per token (seed 42), classified by the programs they call (Q2, Q3) | `getSignaturesForAddress`, `getTransaction` |
| 4 | `scripts/aggregate_q2q3.py` | Category and venue totals, issuer share per token | `getTokenAccountsByOwner` |
| 5 | `scripts/bootstrap_ci.py` | 95% confidence intervals (1,000 bootstrap resamples) | none |
| 6 | `scripts/dashboard_data.py` | Builds the five CSVs behind the dashboard | none |
| 7 | `scripts/build_static.py` | Writes `results/dashboard/static.html`, the published page, with every number read from those CSVs | none |

`holders.py` takes about 3 minutes; `activity.py` makes about 12,000 RPC calls and takes about 15 minutes.

### The page itself (no key needed)

The page can be rebuilt from the committed CSVs alone:

```bash
python3 scripts/build_static.py
```

Then open `results/dashboard/static.html`.

### Reproducibility

The chain keeps moving, so a fresh run gives a new snapshot with slightly different numbers. The CSVs committed in `results/` are the snapshot behind the published page.

Prices and Jupiter's holder counts come from `data/jup.json`, a Jupiter token API snapshot taken 14 Dec 2026 16:02 UTC. This is the only off-chain input. To refresh it, run `python3 scripts/fetch_jupiter.py`; this changes every USD figure.

## How the numbers are checked

| Check | Result |
|---|---|
| Supply from the node vs an earlier independent read (`data/supply.txt`, public RPC, `scripts/supply.py`) | Equal for all 20 tokens |
| Sum of all token-account balances vs supply | 0.0000% gap |
| Holder count from the node vs Jupiter's `holderCount` | Within 0.39% for every token |
| Estimated DEX volume vs Jupiter's reported 24h volume | Jupiter's 24h volume falls inside the estimated daily range |
| Top-owner labels | Owning program (from the node) cross-checked with public Solscan labels |
| Issuer wallet | `S7vY…` is the "dev" of all 20 mints and is labelled "xStocks Minter" on Solscan |

## Repository layout

```
data/        mint list, Jupiter snapshot, earlier supply read
scripts/     everything that produces results (see table above)
results/     raw outputs (q1…q4 CSVs, run metadata) and NOTES.md
results/dashboard/  dashboard CSVs, static.html (published page), index.html (interactive Claude dashboard version)
queries/     DuneSQL drafts of the same questions (not executed: Dune's free plan is view-only, so the node was used instead)
```

`results/NOTES.md` is the full working log. It covers the assumptions, the verifications and the errors found and fixed along the way.

## Limits

- **Monthly trend since launch:** not covered. It is too costly to rebuild transaction by transaction from a node.
- **Other chains:** not covered.
- **Transfer and lending USD values:** not reported, because those categories have too few samples. USD figures are given only for DEX swaps.
- **CEX transfers:** counted only for six verified exchange wallets, so their share is a floor.
