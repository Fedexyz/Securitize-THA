# Working with AI — Part 2A

**Tool:** Claude (Claude Code, desktop app). I worked in Italian, my first language; quotes below are translated. **Usage limits:** none on Claude. The free Helius plan's request limits made a full transaction history since June 2025 impractical (TSLAx alone has ~112k transactions a day), so the activity analysis covers the last 7 days.

## Links to conversations
Claude Code has no public share link, so the transcripts are exported (my messages and Claude's replies verbatim, tool output left out). Italian originals, with English translations by Claude:
- Session 1, choosing the question and first supply read (14 Dec, 15:36–16:20 UTC): [original](https://github.com/Fedexyz/Securitize-exercise-/blob/main/ai-log/session1-main-question-and-planning.md), [English](https://github.com/Fedexyz/Securitize-exercise-/blob/main/ai-log/en/session1-main-question-and-planning.md)
- Session 2, node data, dashboard and repository (14 Dec, 16:18–21:10 UTC): [original](https://github.com/Fedexyz/Securitize-exercise-/blob/main/ai-log/session2-data-dashboard-repo.md), [English](https://github.com/Fedexyz/Securitize-exercise-/blob/main/ai-log/en/session2-data-dashboard-repo.md)

## Context I gave it
- **The brief, pasted as it was:** one question, at least one chart, a short conclusion, a source and check for every number, data from a node or indexer.
- **The question:** *"Do tokenized stocks actually move on-chain — and when they do, where do they go?"*, on xStocks on Solana.
- **Inputs:** 20 mint addresses, a supply read from a public node, a Jupiter token snapshot for prices.
- **Constraints:** never save or publish Dune queries (public on the free plan); check every table name before using it; record every error for this log.

## Where AI got it wrong and how I noticed
1. **Dune was assumed to be usable.** The AI planned everything as Dune SQL. I tried running it on dune.com and found the free plan is view-only. We switched to a Solana node (Helius); the SQL stays in `queries/`, marked as never run.
2. **One METAx transfer became "$186M of CEX flows".** A single $118k transaction was multiplied by a sampling weight of ~1,386. The total looked implausible next to DEX volume; the fix was bootstrap confidence intervals and reporting USD only for DEX swaps.
3. **MSTRx showed 0% held by the issuer.** The script kept only each token's largest holder (Kraken, for MSTRx). It stood out in the per-token table; the real figure is 11.3%.
4. **An off-chain number as the headline.** The first dashboard led with "1.7% organic volume", Jupiter's own classification. I asked whether the dashboard met the brief and the review flagged it. It is now "10.1% wallet-to-wallet transfers", measured on the node.
5. **A dashboard reviewers couldn't open.** It loaded data only for my account. The same review caught it; I asked for a self-contained page instead of a PDF.
6. **"Reproducible", but not quite.** When I asked for a repository, three steps turned out to be one-off code. They became scripts, checked to reproduce the published files byte for byte.
7. **"47% bots" was a guess until checked.** Before using the label, the most frequent programs were checked on Solscan: unlabeled, closed-source, upgradeable.

## What I decided myself
- **Data source:** the Helius node, rather than hunting for a Dune workaround.
- **Dashboard delivery:** no PDF; a static page that opens without an account, plus a public repo.
- **Headline numbers:** only figures measured on-chain.
- **Language:** notes and CSV category names translated into English.
- **Repo and key:** I created and uploaded the repo myself and kept the API key out of the AI's hands and out of the repo.

## Time spent and what I'd do differently
About 5.5 hours on 14 Dec 2026 (per the transcripts) plus the time on this log, against the ~1.5 hours the brief suggests for Part 2. Roughly an hour went on Dune before learning it was view-only; switching to a node meant writing scripts instead of queries; and turning one-off steps into a reproducible repo took about half an hour more.
- **Check tool access first:** I would confirm I can run queries before planning around a platform.
- **Cut scope to fit the time:** one headline chart from the node (where the supply sits), with the transaction sampling as an optional extra.
- **Start from the deliverable:** "a link anyone can open" and "a repo that runs" would have shaped the work from the start, not at the end.
