#!/usr/bin/env bash
# Rebuild every result from a Solana node. Needs HELIUS_API_KEY in .env (see .env.example).
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/holders.py        # Q1 + Q4: supply, holders, top owners (getTokenSupply, getProgramAccounts)
python3 scripts/label_owners.py   # Q4 labels (Solscan, read by hand) and value by category
python3 scripts/activity.py       # Q2 + Q3: 7-day tx counts and a 150-tx sample per token (getSignaturesForAddress, getTransaction)
python3 scripts/aggregate_q2q3.py # categories, venues, issuer share
python3 scripts/bootstrap_ci.py    # 95% bootstrap intervals
python3 scripts/dashboard_data.py # results/dashboard/*.csv
python3 scripts/build_static.py   # results/dashboard/static.html
