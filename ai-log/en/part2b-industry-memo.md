# Part 2B session — industry memo on tokenized shares
**English translation of the original Claude Code session (13–15 Dec 2026, in Italian).** Typos in my messages are not reproduced. Tool calls are shown as one line each; tool outputs, system prompts and screenshots are left out. Drafts of the memo were written in English and are kept as they were. File paths on my computer and details from non-public documents of a former employer are removed and marked *[removed]*.

---
**User** (2026-12-13 16:51 UTC):

let's do the second part of the take-home assignment: *[path to the brief PDF removed]*

- `[tool] Read`
- `[tool] Bash`
- `[tool] Bash`
- `[tool] AskUserQuestion`

**User** (answer in the question dialog): B. Industry memo

**User** (answer in the question dialog): Step by step

- `[tool] ToolSearch`
- `[tool] WebSearch` ×5
- `[tool] Agent` (reads Securitize's Q3 2026 results on sec.gov)
- `[tool] WebSearch` ×4

**Claude:**

I've gathered the sources. The key point that emerged: today Securitize sits on **two formats at once**, and this can become the heart of the memo.

**What I found (December 2026)**
- **Custody-backed** (xStocks/Backed, Ondo Global Markets, bStocks): tokens or notes issued by an SPV outside the US, backed 1:1 by shares in custody. They give economic exposure (dividends reinvested in the balance or paid in USDC), but no vote and no legal title to the share. US persons are excluded, and they are composable in DeFi. It is the largest segment, about $4.7bn (second-hand RWA.xyz figure, to be checked).
- **Broker platform:** Robinhood EU Stock Tokens are derivatives on Arbitrum, without votes and not transferable outside the app. DTC's "tokenized entitlements" pilot (SEC no-action letter of 11 December 2025) follows the same logic: the register stays off-chain.
- **On-chain transfer agent:** GLXY with Superstate, a real registered share but without an AMM at launch. Then Securitize's Issuer-Sponsored Tokens: Computershare (April 2026), the MOU with the NYSE (March 2026), SECZ tokenized by Securitize itself at its listing (July 2026).
- **Securitize Stocks** (launched 8 October 2026): security entitlements under UCC Article 8 held through Securitize's broker-dealer. Holders are not registered shareholders and issuers have not sponsored them. So it is the "broker" format, not "transfer agent", even though it can be converted into ISTs when the issuer opts in.
- **SEC Innovation Exemption** (17 September 2026): covers on-chain trading only of shares tokenized by the issuer, or with equivalent rights. It favours the transfer-agent model.

**Structure I propose (~600 words, in English)**
1. Opening (~60): "same ticker, three different things you own".
2. Comparison table: what you own, rights, who can buy, what you can do with the token. The table saves words.
3. Securitize's model (~200): pros and cons, including the tension between ISTs and Securitize Stocks.
4. Your 5-year view (~150).
5. Numbered sources.

The final view has to be yours: it is what they evaluate and what they will ask you about in the call.

- `[tool] AskUserQuestion` (which thesis and which tone; I replied in a message instead)

**User:** I first need to understand how it all works to get an idea.

**Claude:**

Let's start from the basics. The question that separates the three formats is a single one: **who sits between you and the company, and where is the official record of who owns the share?**

## First: how a "normal" share already works today
If you buy Apple on Fineco or Robinhood, your name does not appear in Apple's shareholder register. The chain is:

**Apple → transfer agent** (keeps the official register) **→ DTC/Cede & Co** (the US central depository, registered holder of almost all shares) **→ your broker → you**

You own a *claim on your broker* (a "security entitlement"). Dividends and votes reach you along the whole chain. It helps to keep this in mind: the three formats simply put a token at a different point of this chain.

## The three formats, with a gold analogy

| | **1. Custody-backed** | **2. Inside the broker** | **3. On-chain transfer agent** |
|---|---|---|---|
| Analogy | A certificate from a third party: "I have a gold bar in the vault for you" | The "1 gold bar" balance in your bank's app | Your name in the official register of the gold bar |
| Examples | xStocks (Backed), Ondo Global Markets, bStocks | Robinhood EU Stock Tokens; Securitize Stocks; DTC pilot | GLXY (Superstate), Securitize Issuer-Sponsored Tokens (ISTs), SECZ |
| What you own | A note or certificate from a vehicle (SPV) that bought the share and holds it in custody | A claim on the broker (for Robinhood EU, a derivative) | **The share itself**: the token *is* the line in the register |
| Dividends / vote | Dividends yes (net, often reinvested in the token); vote **no** | Dividends yes; vote: Robinhood no, Securitize Stocks yes through the broker | All rights, directly |
| Who can buy | Non-US, with KYC at issuance; then the token often circulates freely on-chain | That platform's clients | Only verified, allowlisted wallets (permissioned) |
| What you can do | DeFi, collateral, 24/7 trading, use outside the platform | Little: it stays in the app or in authorised wallets | Transfers between allowed wallets; trading on authorised venues (NYSE digital, SEC Innovation Exemption) |
| Does the company need to agree? | **No** | No | **Yes**: the issuer decides |

## The key point about Securitize
Securitize's DNA is **format 3**: it is an SEC-registered transfer agent, it has the agreement with Computershare (transfer agent for over half of the S&P 500) and the MOU with the NYSE.

Format 3, however, has a cold-start problem: companies must opt in one by one. That is why in October 2026 Securitize launched **Securitize Stocks**, which is **format 2**: shares bought by its broker-dealer, without Apple or Nvidia having agreed. It came with a promise of conversion into ISTs when the issuer opts in.

From a product angle: with format 2 they have a catalogue right away, while format 3 is being built.

## Why format 1 wins today, even though it is the "weakest"
The tokenized-stock market is worth about $4.7bn (second-hand, to be checked on RWA.xyz) and is mostly custody-backed. The reason is that format 1 asks nobody's permission and serves non-US demand for exposure to US stocks through crypto.

US regulation goes the other way. The SEC's Innovation Exemption of September 2026 allows on-chain trading only of shares tokenized by the issuer or with equivalent rights, i.e. format 3.

## Three questions to form your own view
1. **What does the investor really want?** Full rights (votes) or just price and 24/7 liquidity? Retail rarely votes.
2. **Who has the incentive to move?** Do listed companies gain anything by tokenizing their shares? And do brokers and DTCC want to be bypassed?
3. **Where does regulation win and where does demand win?** In the US regulation seems to matter more; outside the US, demand.

If you like, I can prepare a visual diagram of the three chains. Or, when you have an idea on the three questions, write it to me even roughly: we'll draw the thesis from it and I'll write the memo.

**User** (2026-12-13 20:48 UTC):

what is the exercise asking us to do?

**Claude:**

Part 2 lets you choose between two options and you took **B, the industry memo**. Here is what it asks, point by point.

## What to deliver
A **one-page PDF**, about **600 words**, in **English**, with **sources cited**.

## The topic
Tokenized shares of listed companies come in three formats:
1. **tokens backed by shares in custody** (custody-backed, like xStocks and Ondo)
2. **shares held for clients inside a broker's platform** (like Robinhood EU)
3. **shares issued or recorded on-chain through a transfer agent** (like Securitize ISTs and Galaxy/Superstate)

## The three things the memo must do
1. **Explain what changes for the investor** across the three formats, on four points:
   - what they actually own
   - what rights they have (dividends, votes)
   - who can buy
   - what they can do with the token
2. **Give the advantages and disadvantages of Securitize's model**, balanced and not promotional.
3. **Close with your opinion**: which format will matter most in 5 years, and why.

## How you are evaluated (Part 2 weighs 25%)
- differences described **accurately**
- a **balanced view** of Securitize
- a **clear opinion**, backed by sources

## To deliver with it
A **"Working with AI" log** of at most one page, in PDF, with:
- links to the chats used
- the context you gave the AI
- **where the AI got it wrong and how you noticed** (the part they read most closely)
- what you decided yourself
- how long it took and what you would do differently

## Rules
- The suggested time is about **1.5 hours**.
- Public information only.
- The deadline is **31 December 2026 at 23:59, Madrid time**, all in one reply together with Part 1.
- If you are shortlisted, in the call you will have to **defend every choice**.

Of the explanation I gave you before, the table covers point 1 and the Securitize part prepares point 2. Only point 3, your view, is missing.

**User** (2026-12-13 20:51 UTC):

about point 1: when I was at kpk I had already done research on the different types of tokenization. can you find it on my computer?

- `[tool] Bash` ×2
- `[tool] Read` ×2

**Claude:**

I found it: **"What You Actually Own When You Buy a Tokenized Asset"** (June 2026), in two versions: a first one and one updated after a legal review. *[File paths removed.]*

## What you need for point 1
The underlying frame is already the right one: *"the stronger the legal rights, the higher the access barriers"*. The research also adds a dimension I had not included, **the "register question"**: is the legal register the blockchain, or an off-chain database that prevails over the chain? This is where you can stand out from a generic comparison.

You can reuse directly:
- **Ondo Global Markets**: a structured note from a BVI SPV. No shareholder rights, but a redemption right and a first-priority security interest. Proxy voting via Broadridge is discretionary, not a right. Reg S only, so non-US only. The contract has a `PAUSER_ROLE`.
- **xStocks**: a tracker certificate under Liechtenstein law. No rights, but the most liquid format (Kraken, Bybit, DEXs on Solana).
- **Securitize**: *[removed: findings from internal due diligence on fund documents]*.

## Two things to watch
1. **The two versions contradict each other on Securitize.** The first says *"The ownership record is the blockchain"*. The second, after the legal review, says the opposite: the off-chain register prevails. If you wrote the first version with an AI, it is a perfect example for the log's "where AI got it wrong and how you noticed": the AI echoed the marketing, the binding documents said otherwise.
2. **It is not yet the right research as it stands:**
   - It is mostly about **funds** (BUIDL, VBILL, STAC, USTB, Spiko), while the memo is about **shares of listed companies**.
   - It dates from **June**: it lacks the ISTs with Computershare, Securitize Stocks (October), the SEC Innovation Exemption (September) and the "broker" format (Robinhood).
   - Some details need **checking**. On xStocks dividends the two versions disagree ("reinvested", then "no entitlement"). Also, the NYSE agreement is an MOU of 24 March 2026 according to ICE's release, not April.
   - Internal sources **must not be cited**: the brief asks for public information only. Use public documents: Ondo's documentation, Securitize's releases and SEC documents.

In practice: your earlier work gives you the angle (what you really own and who keeps the register), and the new sources update it to listed shares and the last six months.

When you have an idea for the 5-year view, write it to me even roughly and I'll set up the draft.

**User** (2026-12-13 20:58 UTC):

ok, for now let's write the first part, about the three formats, also taking into account the legally reviewed version of that research. let's keep it to about 200 words. I don't think it needs detailed explanation

- `[tool] Write`
- `[tool] Bash`

**Claude:**

I wrote the first section: 192 words, in English, saved in memo_part2_draft.md.

> **1. Three formats, three different things in the wallet**
>
> The ticker is the same; what the investor owns is not. The useful test is who keeps the legal record of ownership, and how many layers sit between the holder and the company.
>
> **Custody-backed tokens** (xStocks, Ondo Global Markets). The holder owns a claim on an issuing vehicle, a tracker certificate (Backed) or a secured note (Ondo's BVI SPV), that holds the real shares with a custodian [1][2]. Price exposure and net dividends, but no vote. Only non-US investors can buy, yet once minted the token moves freely: DEXs, lending, 24/7 trading.
>
> **Broker-platform shares** (Robinhood EU Stock Tokens, Securitize Stocks). The holder has a claim on the broker, as with any brokerage account. Rights depend on the broker: Robinhood's EU tokens are derivatives without votes [3]; Securitize Stocks pass on dividends and votes [4]. Open to the platform's clients only, and the token rarely leaves the platform.
>
> **Transfer-agent shares** (Galaxy via Superstate, Securitize Issuer-Sponsored Tokens). The token is the share, recorded by the issuer's transfer agent, with full rights [5][6]. Only verified, allowlisted wallets can hold it. Even here, the transfer agent's master file, not the chain, is the final record [7].

**How I used your earlier research**
- The opening sentence picks up your "register question": who keeps the register and how many layers sit between you and the company.
- Tracker certificate for Backed and secured note from a BVI SPV for Ondo come from your document.
- The last sentence ("even here… the final record") carries the point of the legal-reviewed version: even in the strongest format the off-chain register prevails. I did not cite the internal document but a public source (Davis Polk), because the brief asks for public information only.

**Choices to check with you**
- **xStocks dividends**: I wrote "net dividends", which also holds for Ondo. On xStocks dividends your revised version ("no entitlement to dividends") and Kraken ("rebasing" of the balance) disagree. The wording holds either way, but in the call they might ask you about the difference.
- **Securitize Stocks in the broker format**: this is a stance. Securitize's equity products sit in two different formats, and the pros-and-cons section will build on this tension.

Next step: the section on Securitize's model (pros and cons, ~200 words). Should I set it up starting from this tension, or will you first tell me what you see as strengths and weaknesses?

**User** (2026-12-13 21:01 UTC):

you set up the Securitize part. let's brainstorm the advantages and disadvantages

**Claude:**

Here is the brainstorm. Each point has the evidence behind it, so you can defend it in the call.

## Advantages
1. **The whole regulated stack under one roof, in the US and the EU.** Securitize is a transfer agent, a broker-dealer, runs an ATS (a regulated trading venue), is a registered investment adviser and has a CNMV licence in Spain. It is the only one able to issue, record, trade, hold and settle in stablecoins in one place. *(Source: Q3 2026 results.)* Since the internship is in Madrid, the EU point matters.
2. **Real shares with full rights.** Issuer-Sponsored Tokens are the strongest legal form of the three. It is also where regulation is heading: the Innovation Exemption covers only issuer-tokenized shares.
3. **It partners with incumbents instead of bypassing them.** Computershare (transfer agent for over half of the S&P 500), Continental, the MOU with the NYSE, BlackRock. Distribution goes through those who already keep the registers.
4. **The off-chain register prevails over the chain** *[removed: detail from internal documents]*. Corporate actions also stay with the transfer agent, a direct link to Part 1 on the Teslo/SpaceY acquisition.
5. **Bridge strategy.** Securitize Stocks gives a catalogue right away (Apple, Nvidia…) with a path to convert into ISTs. It solves the problem of waiting for companies one by one.
6. **They use it themselves first.** They tokenized their own stock, SECZ, on listing day.

## Disadvantages
1. **It depends on issuers opting in.** Every IST needs the company to agree, and today issuers have little incentive to do so. As a result Securitize's broadest equity product, Securitize Stocks, sits in the broker format and is not sponsored by the companies. There is a risk of confusion for the investor: "Securitize token" does not always mean "real share".
2. **The permissioned model limits liquidity and composability.** Only allowlisted wallets can hold the tokens: no open DeFi and no 24/7 DEXs. xStocks and Ondo win today on exactly this, with more tokens in circulation and more users.
3. **The off-chain register as a risk too** *[removed: detail from internal documents]*. The chain is not the source of truth.
4. **Competition from those who already hold the registers.** DTCC's tokenization pilot could turn the infrastructure into a commodity. Superstate and Fairmint do the same job as transfer agents, and Computershare could one day build the technology in-house.
5. **Dependence on regulation.** The Innovation Exemption is conditional and lasts 5 years. A shift at the SEC weighs more on whoever has bet everything on the regulated path.
6. **The numbers.** In Q3 2026 the net loss was $66m, about 90% non-cash. Adjusted EBITDA is negative, assets administered for funds fell 29% and Q2 volume was restated from $5.3bn to $4.4bn. Also, the $4.8bn tokenized is mostly funds, not shares.

## My proposal for ~200 words
Three advantages and three disadvantages, built as mirrored pairs:

| Advantage | Mirrored disadvantage |
|---|---|
| Full regulated stack US+EU (1) | Permissioned: less liquidity and DeFi (2) |
| Real shares, aligned with regulation and incumbents (2+3) | Depends on issuers opting in; Securitize Stocks is the broker format today (1) |
| The off-chain register protects against theft and simplifies corporate actions (4) | The same register = dependence and central control (3) |

The off-chain register pair, both advantage and disadvantage, is the most original: it comes from your earlier research and shows a genuinely balanced view.

**I would leave out the financials (6):** the memo is about what it means for the investor, not about the company as an investment. I would keep competition (4) for the 5-year view.

**User** (2026-12-13 21:07 UTC):

what does this mean:

* It partners with incumbents instead of bypassing them. Computershare (transfer agent for over half of the S&P 500), Continental, the MOU with the NYSE, BlackRock. Distribution goes through those who already keep the registers.
* Competition from those who already hold the registers. DTCC's tokenization pilot could turn the infrastructure into a commodity. Superstate and Fairmint do the same job as transfer agents, and Computershare could one day build the technology in-house.
* explain: Dependence on regulation. The Innovation Exemption is conditional and lasts 5 years. A shift at the SEC weighs more on whoever has bet everything on the regulated path.

**Claude:**

I'll explain them one by one. The first two are two sides of the same coin, and that is already a useful idea for the memo.

## 1. "It partners with incumbents instead of bypassing them"
**Incumbents** are the established players: those who run share registers today, the exchanges, the big asset managers.

A listed company does not keep its shareholder register itself. It hands it to a **transfer agent**, and the largest in the world is **Computershare**, which does it for over half of the S&P 500 companies.

Securitize had two routes:
- **Bypass them**: go company by company saying "leave Computershare and use me as transfer agent". It is slow, and companies rarely switch provider for a new technology.
- **Partner**, which is what it did: Computershare stays the transfer agent and Securitize provides the technology to issue shares in token form too. Little changes for the client company, and Securitize reaches thousands of issuers with one agreement.

The same goes for the **NYSE**: instead of building a rival exchange, Securitize is the "digital" transfer agent for the NYSE's tokenized platform. And for **BlackRock**: Securitize doesn't launch competing funds, it tokenizes BlackRock's funds (BUIDL).

**The advantage:** distribution comes from those who already have the clients. It is a "with Wall Street" model, not "against Wall Street".

## 2. "Competition from those who already hold the registers"
It is the flip side of point 1. If incumbents are Securitize's channel, they are also its biggest risk:
- **Computershare** uses Securitize's technology today. If tokenization becomes important, it could build it in-house and do without Securitize. Today's partner is tomorrow's potential competitor.
- **DTCC** is the US central depository, where almost all US shares sit. It got the SEC's go-ahead for a pilot to tokenize the positions it already holds. If the depository itself offers tokens, tokenization becomes a **commodity**: a standard service, the same for everyone and cheap, where it is hard to stand out and make money.
- **Superstate** and **Fairmint** are startups doing the same job as Securitize: SEC-registered, on-chain-native transfer agents. Superstate tokenized Galaxy's shares.

**In short:** Securitize has a first-mover advantage, but whoever controls the registers and the clients could replicate it. The value stays with whoever owns the relationship with the issuer.

## 3. "Dependence on regulation"
In September 2026 the SEC issued the **Innovation Exemption**: a temporary exemption that lets tokenized shares trade on-chain on new platforms, without the full rules of a traditional exchange. Great news for Securitize, because it applies only to issuer-tokenized shares, i.e. its format.

However:
- it is **conditional**: there are requirements such as US venues, access only for verified investors and anti-money-laundering controls;
- it is **temporary**: it lasts 5 years, then it must be renewed or turned into permanent rules;
- it is an **exemption** decided by this SEC, not a law. A future SEC, with another chair and a different political climate (today's SEC is very crypto-friendly), might not renew it or might narrow it.

**Why it weighs more on Securitize:** xStocks and Ondo operate outside the US, with structures in Liechtenstein and the BVI, and don't depend on this exemption. Securitize has bet everything on the US regulated path: SEC licences, broker-dealer, NYSE. If the wind changes, whoever built the house on that ground risks the most.

**There is an upside too:** precisely because it has all the licences, Securitize is better placed than anyone if the rules stay or become permanent. It is a concentrated bet on US regulation, with a lot to gain and a lot to lose.

If you agree, in the memo points 1 and 2 can become one balanced sentence, such as: *"Partnering with incumbents gives Securitize distribution, but the same incumbents could build or commoditize the technology."*

**User** (2026-12-13 21:32 UTC):

explain this better: DTCC is the US central depository, where almost all US shares sit. It got the SEC's go-ahead for a pilot to tokenize the positions it already holds. If the depository itself offers tokens, tokenization becomes a commodity: a standard service, the same for everyone and cheap, where it is hard to stand out and make money.

**Claude:**

## What DTCC is
**DTCC** (Depository Trust & Clearing Corporation), through its subsidiary **DTC**, is the "central warehouse" of US shares. I mentioned it at the start with the chain:

**Apple → transfer agent → DTC (Cede & Co) → your broker → you**

Almost all US listed shares are registered to **Cede & Co**, DTC's legal name. Fineco, Robinhood or Goldman don't keep shares "at home": they have an account at DTC, and when you buy or sell, DTC moves the shares from one account to another. It holds tens of trillions of dollars of securities. Everything goes through it.

## What it got from the SEC
On 11 December 2025 the SEC staff sent DTC a **no-action letter**. In practice: "if you run this pilot on the agreed terms, we won't take action".

The pilot works like this:
- it lasts **3 years** and, according to reports, starts at the end of 2026;
- DTC **participants**, i.e. brokers and banks, can **choose** to have their positions also represented as tokens on pre-approved blockchains;
- the **official record stays off-chain**, in DTC's system (LedgerScan); the token is a "reflection" of that position;
- the tokens are **not freely transferable**: they move only between DTC participants, not into public wallets;
- dividends and corporate actions arrive as for normal shares.

**Example:** Goldman has 1 million Apple shares at DTC. With the pilot it can ask to have those positions in token form too, and move them to another participant bank faster, 24/7, or use them as collateral. Nothing changes for Goldman's end client.

## Why it could become a "commodity"
Today tokenizing a share is a **specialised** service: it needs technology, licences and an integration with the transfer agent. Few can do it, and that is how Securitize makes money.

But if **DTC itself**, which already holds all the shares, offers the token version as a standard option to all its participants:
- tokenization becomes a **feature of the existing system**, no longer a product bought from a startup;
- all banks get it **on the same terms**, probably at very low cost;
- it becomes harder for Securitize to say "come to us, we know how to tokenize", because the central infrastructure already does it.

An analogy: online payments once needed specialised providers. Then banks and card networks built instant payments in as a standard service, and niche providers' margins shrank. When the central operator offers a function, that function stops being a competitive advantage.

## The important nuance: the threat is partial
It is not a 100% direct competitor, and it is worth saying so in the memo to be accurate:

| | **DTC pilot** | **Securitize IST** |
|---|---|---|
| What it tokenizes | The **broker's position** at DTC (security entitlement) | The **share itself** in the transfer agent's register |
| Who can hold it | DTC participants only (banks, brokers) | Verified end investors, in their own wallet |
| Format (of our three) | **Broker** format behind the scenes | **Transfer-agent** format |
| Does anything change for the investor? | Almost nothing | Yes: they own the share directly on-chain |

DTC tokenizes **inside** the current system without touching the chain. Securitize wants to **shorten** the chain and remove layers between you and the company.

**So the strategic question becomes:** will banks and investors be satisfied with the DTC version, simpler and already integrated, or will they really want to own the share directly? If the first is enough, the transfer-agent format stays a niche. This question can feed your 5-year view.

**Sources:** SEC no-action letter to DTC, 11/12/2025 (sec.gov/files/tm/no-action/dtc-nal-121125.pdf); DTCC FAQ on its Tokenization Service; Morgan Lewis commentary, January 2026.

**User** (2026-12-13 21:33 UTC):

I also want to understand more deeply what the advantages of tokenization are

**Claude:**

## The advantages of tokenization

It helps to split them by **who** benefits: investor, issuing company, institutions. For each one I'll also tell you whether it is real or partly marketing.

### For the investor
**1. A market open 24/7.**
The US stock market is open 6.5 hours a day, 5 days a week, while a token always trades.
*Limit:* when the exchange is closed the "true" price of the share does not exist. At weekends the token trades "in the dark", with wide spreads, and on Monday there can be a gap with the open.

**2. Global and fractional access.**
An investor in Nigeria or Argentina can buy $10 of Apple with stablecoins, without an account at a US broker. This is the real advantage of xStocks and Ondo.
*Limit:* fractions already exist at brokers (Robinhood, Revolut). What is really new is access from countries US brokers don't reach.

**3. Composability: the token is used in other products.**
You can post the Apple token as collateral for a DeFi loan, put it in a liquidity pool, use it in a vault. A share in a Fineco account can do none of this.
*Limit:* it only works if the token circulates freely. Permissioned tokens, like Securitize's, can only go to allowlisted wallets, so composability is much reduced.

### For the issuing company
**4. The company knows who its shareholders are.**
One of the least cited but strongest advantages. Today Apple sees "Cede & Co" with billions of shares in its register and does not know who is behind it. To communicate with shareholders or have them vote, it goes through intermediaries like Broadridge, at high cost. With the on-chain transfer-agent format the company sees its shareholders directly.
*Only for format 3.* In the other two the registered shareholder remains the custodian or the broker.

**5. Automatic corporate actions.**
Dividends, splits and mergers are handled from one shared register instead of 4–5 parties reconciling with each other. This is exactly the topic of your Part 1 (Teslo/SpaceY): with an on-chain register, cash/stock elections, stablecoin payments and token cancellation happen in one place.

**6. On-chain capital raising.**
IPOs or follow-on offerings sold directly to verified investors, settled in stablecoins, with fewer intermediaries. This is what Securitize is building with Cantor.

### For institutions (the biggest advantage in dollars)
**7. Instant, atomic settlement.**
Today in the US, when you buy a share, the final exchange of securities and money happens one day later (T+1). Meanwhile there is **counterparty risk**, i.e. the other side not delivering, and collateral is tied up. With tokens, security and stablecoin are exchanged in the same instant: either both happen or neither ("atomic DvP", delivery versus payment).
*A rarely cited limit:* today T+1 allows **netting**. If I buy 100 and sell 80 on the same day, I settle only the difference of 20. With instant settlement every trade must be paid in full and immediately, so more cash must be ready. It is not a free advantage.

**8. Collateral mobility.**
A bank can move securities as collateral from one counterparty to another in minutes, even at night, instead of waiting for systems to open. It is the core of the DTC pilot.

**9. Fewer back-office reconciliations.**
Today transfer agent, DTC, custodian and broker each keep their own register and spend time checking that they match. A shared register cuts costs and errors.
*Limit:* your earlier research shows it. If the off-chain register still prevails over the chain, reconciliation does not disappear: it remains between register and blockchain.

### Who captures which advantages

| Advantage | Custody-backed | Broker / DTC | Transfer agent (Securitize IST) |
|---|---|---|---|
| 24/7, global access | ✅ strong | ⚠️ only inside the platform | ⚠️ verified investors only |
| DeFi / composability | ✅ strong | ❌ | ⚠️ limited (permissioned) |
| Company knows its shareholders, direct vote | ❌ | ❌ | ✅ unique |
| Simple corporate actions | ❌ (adds a layer) | ⚠️ | ✅ |
| Atomic settlement, collateral | ⚠️ | ✅ (institutional) | ✅ |
| Full rights | ❌ | ⚠️ depends | ✅ |

**What comes out of it:**
- The custody-backed format captures the advantages **for the crypto trader**: liquidity, DeFi, access.
- The broker/DTC format captures those **for banks**: efficiency and collateral.
- The transfer-agent format is the only one that captures those **for the issuing company** (knowing its shareholders, direct votes, simpler corporate actions) and full rights for the investor. But it pays in composability.

This can become the basis of your 5-year view: ask yourself which of these three groups (crypto traders, banks, issuing companies) will really move the market.

**User** (2026-12-13 21:40 UTC):

"DTC tokenizes inside the current system without touching the chain. Securitize wants to shorten the chain and remove layers between you and the company." explain better

**Claude:**

Let's take a concrete example: you, owning **10 Apple shares**. Let's look at the chain of parties between you and Apple in three scenarios.

## Scenario 1: today
```
Apple
  ↓
Transfer agent (Computershare): official register → says "Cede & Co: 15 billion shares"
  ↓
DTC (Cede & Co): knows Fineco has X Apple shares, but doesn't know it's you
  ↓
Fineco (your broker): knows 10 of those are yours
  ↓
You
```
In Apple's register **you don't exist**. Each layer only knows the layer below it. When Apple pays a dividend, the money goes down step by step: Apple → transfer agent → DTC → Fineco → you. For a vote, Apple must ask Broadridge to go back up the chain and find you.

## Scenario 2: DTC pilot
```
Apple
  ↓
Transfer agent: identical, still "Cede & Co"
  ↓
DTC: identical, but Fineco's position ALSO exists as a token  ← only this changes
  ↓
Fineco: identical
  ↓
You: identical, nothing changes for you
```
**The chain stays just as long.** Only the way DTC keeps its books with the banks changes: tokens on a blockchain as well as rows in its database. Fineco can move that position to another bank faster or use it as collateral. You see no token, Apple still doesn't know who you are, and the dividend takes the same path.

It's as if a condominium moved from a paper register to a digital one: the administrator works better, but the building and the tenants stay the same.

## Scenario 3: Securitize IST (transfer-agent format)
```
Apple
  ↓
Transfer agent (Computershare + Securitize technology): official register → says "[your] wallet: 10 shares"
  ↓
You (the token is in your wallet)
```
**Two steps disappear: DTC and the broker.** You are the registered shareholder, directly in Apple's register. Four things follow:
- **Dividend**: Apple, through the transfer agent, pays directly to your wallet, even in stablecoins.
- **Vote**: Apple knows who you are and lets you vote without going through Broadridge.
- **Sale**: you trade the token with another verified investor, on an authorised venue, with instant settlement.
- **Corporate actions** (as in Teslo/SpaceY): there is one register to update, not five to reconcile.

**The nuances, because the memo must be accurate:**
- One intermediary remains: the transfer agent. The off-chain register prevails, so "on-chain" does not mean "without intermediaries": it means **one intermediary instead of three**.
- Many investors will still keep the token with a custodian or broker, for convenience or security. The difference is that now they can **choose**.

## Where does Securitize Stocks sit?
The new product for Apple, Nvidia and the others is closer to **scenario 1**:
```
Apple → Transfer agent → DTC → Securitize Markets (broker) → You (token = claim on the broker)
```
The token is in your wallet, but legally you are the broker's client, not a registered shareholder. That's why I put it in the "broker" format. It becomes scenario 3 only if Apple opts into ISTs and the token is converted.

## In one line
- **DTC** uses the blockchain to **make the existing chain work better** (an advantage for banks).
- **Securitize IST** uses the blockchain to **shorten the chain** (an advantage for investor and issuer).

This distinction, "improving the chain" versus "shortening it", can be the key to your 5-year view: which of the two roads will prevail?

**User** (2026-12-13 21:42 UTC):

*[a two-letter typo sent by mistake]*

**Claude:**

I think the message went out half-written. What did you want to ask?

If you want to move on, these are the options:
- **I write the Securitize section** with the 3 advantages and 3 disadvantages proposed;
- **we reason about your 5-year view**, starting from the question

**User** (2026-12-13 21:42 UTC):

why is using DTC an advantage for banks?

**Claude:**

There are two reasons: an **operational** one (it saves money) and a **strategic** one (it doesn't make them disappear). The second is the more important.

## 1. The operational reason: money and collateral that move faster
Banks and brokers hold huge amounts of shares and bonds at DTC. Those securities don't sit still: they are constantly used as **collateral**, for example to borrow cash (repo) or to cover margins with other counterparties.

**Today:**
- moving securities between banks takes time and follows the hours of traditional systems: in the evening, at weekends or on holidays nothing moves;
- so banks keep **extra liquidity and collateral buffers** "just in case", and that capital sits idle.

**With DTC tokens:**
- the bank can move securities as collateral **in minutes, even out of hours**;
- less idle capital is needed "just in case", and the freed capital can be used to lend, invest, earn;
- there is less back-office reconciliation.

On volumes of trillions, even a small efficiency gain is worth a lot.

## 2. The strategic reason: the bank stays at the centre
Look at the two chains again:

- **DTC pilot:** Apple → transfer agent → DTC → **bank/broker** → client
- **Securitize IST:** Apple → transfer agent → **client** (the bank is gone)

With ISTs the client can keep the shares in their own wallet without going through the bank. For a broker that means losing:
- **custody**, on which it earns fees;
- the **client relationship**;
- the ability to **lend clients' securities** (securities lending), an important source of revenue;
- the clients' **cash** parked in their accounts.

The DTC pilot instead gives banks **the advantages of blockchain without any of these risks**. Everything stays "in the family": the client doesn't see the tokens, and the relationship and the fees stay with the bank.

## 3. A bonus: it is convenient from a regulatory point of view
- It is the **same legal framework as always**: DTC is regulated, the official record stays its own and the tokens are just a reflection.
- The tokens **move only between participant banks**, never to anonymous wallets, so no new money-laundering or key-loss risk for clients.
- There is an explicit SEC no-action letter.

For a bank's compliance office it is much easier to say yes to this than to a token held directly by the client.

## In short
| | DTC pilot | Securitize IST |
|---|---|---|
| Does the bank gain efficiency? | ✅ yes | ✅ yes, if it uses it |
| Does the bank keep the client? | ✅ yes | ⚠️ not necessarily |
| New regulatory risk | Low | Higher |
| Who gains most | **Banks** | **Investor and issuer** |

**For your memo:** this explains why the "broker/DTC" format has a huge adoption advantage. The players who control distribution today, banks and brokers, have every interest in preferring it, because it keeps them at the centre.

The question for your view is then: will the transfer-agent format manage to grow **despite** incumbents having an interest in slowing it down? Or only where incumbents don't reach, i.e. global access and DeFi?

**User** (2026-12-13 21:46 UTC):

what is an IST

**Claude:**

**IST = Issuer-Sponsored Token**.

It is a share issued or recorded in token form **with the consent and participation of the company itself** (the "issuer", e.g. Apple). The token **is** the share: whoever holds it appears in the official shareholder register kept by the transfer agent.

## The three keywords
- **Issuer**: the company that issues the shares.
- **Sponsored**: the company decides and authorises the tokenization. A third party cannot do it in its place.
- **Token**: the digital form of the share on a blockchain.

## The difference from the other formats
| | IST | xStocks / Ondo | Securitize Stocks |
|---|---|---|---|
| Who decides to create the token | **The company** | A third party (Backed, Ondo) | A third party (Securitize's broker) |
| Is the company involved? | Yes | No | No |
| What you own | **The share** | A certificate or a note | A claim on the broker |
| Rights | Full, direct | Economic only | Through the broker |

## Concrete examples
- **SECZ**: Securitize issued its own shares also as ISTs on its NYSE listing day (July 2026). Issuer and transfer agent are the same.
- **Computershare–Securitize agreement** (April 2026): Computershare's client companies can choose to offer their shares also as ISTs.
- **Galaxy's GLXY**, through Superstate, is the same concept with another provider.

## Why the term matters
- The **SEC Innovation Exemption** (September 2026) allows on-chain trading precisely of shares tokenized *by the issuer*, or of tokens with equivalent rights. ISTs fit fully.
- It is also the format's **limit**: every company must opt in. Without Apple's yes there is no Apple IST, which is why Securitize launched Securitize Stocks in parallel.

The name "Issuer-Sponsored Token" is used by Securitize and Computershare. Others say "issuer-tokenized shares" or "native tokenized shares". In the memo you can write *"issuer-sponsored tokens (ISTs)"* the first time and then use the acronym.

**User** (2026-12-13 21:46 UTC):

ok now write the Securitize part

- `[tool] Edit` ×2
- `[tool] Bash`

**Claude:**

I wrote the Securitize section and added it to memo_part2_draft.md. It is 206 words, and the memo reaches 418: about 180 words are left for the 5-year view.

> **2. Securitize's model: strengths that come with a price**
>
> Securitize bets on the transfer-agent format, and each of its strengths carries a matching weakness.
>
> **A full regulated stack, but a permissioned one.** It is the only firm running a transfer agent, a broker-dealer, an ATS and an EU licence (CNMV) under one roof, so it can issue, record, trade and settle against stablecoins in one place [4]. The price: only verified, allowlisted wallets can hold its tokens, so they stay out of the open DeFi pools and 24/7 venues where custody-backed tokens find their liquidity.
>
> **Real shares, but only if the issuer opts in.** Issuer-sponsored tokens (ISTs) carry full rights and fit where US rules are heading: the SEC's Innovation Exemption covers issuer-tokenized stock [9]. Partners such as Computershare and the NYSE bring distribution [6][8]. Yet every company must say yes, and Securitize's broad catalogue today, Securitize Stocks, is broker entitlements the issuers never sponsored [4]. One brand, two different things for the investor.
>
> **An off-chain register that protects, and concentrates.** Because the transfer agent's record prevails, a stolen wallet does not mean lost title, and corporate actions run from a single book [7]. But the chain is not the final truth: holders depend on Securitize's systems, and the agent can cancel and reissue tokens.

**The choices I made:**
- I left out the financials (losses, falling AUA): the memo is about what the model means for the investor.
- I kept competition (DTC, Computershare possibly building the technology itself, Superstate) for the 5-year view, where it matters more.
- "Corporate actions run from a single book" is a deliberate link to Part 1: in the call you can connect the two parts.

**Two points to check before submitting:**
1. **"The agent can cancel and reissue tokens."** It comes from an internal document, not a public one. It needs a public source: Securitize's DS Protocol documentation or a public prospectus. If you can't find one, the sentence can be softened to "*holders depend on Securitize's systems*".
2. **"The only firm…"** is how Securitize describes itself in its Q3 release. In the call they may ask whether it is true: keep it in mind.

**User** (2026-12-13 21:50 UTC):

Yes, let's reason about it

**Claude:**

## Step 1: what does "matter most" mean?
The question says *"which format will matter most in five years"*. Before answering, it is worth deciding what you measure, and saying so in the memo. That alone shows rigour. There are two readings:
- **by size**: which format will hold the most value and the most investors;
- **by impact**: which format will actually change how the market works.

The two answers can differ, and that is exactly where an interesting thesis lies.

## Step 2: the four forces at play

**1. Who controls distribution → favours the broker/DTC format.**
Banks and brokers have the clients and an interest in staying at the centre. The DTC pilot gives them the advantages of blockchain without losing anything.

**2. Regulation → favours the transfer-agent format (in the US).**
The Innovation Exemption covers shares tokenized by the issuer or with equivalent rights. Wrappers are under growing scrutiny: in 2025 the Bank of Lithuania asked Robinhood for clarification, and OpenAI publicly distanced itself from Robinhood's "OpenAI" tokens.

**3. Today's demand → favours the custody-backed format.**
It is the largest segment, with about $4.7bn and over 5 million holders (second-hand RWA.xyz figure, to be checked). The reasons are global access, DeFi and 24/7 trading. But growth depends on non-US investors, and in the last 30 days the market fell.

**4. Companies' incentive → weak for large ones, strong for small ones.**
Apple doesn't need to tokenize: it already has liquidity and visibility. A small cap or a new IPO has concrete reasons: knowing its shareholders, raising capital more cheaply, reaching global investors. That's why Securitize works with Cantor on on-chain IPOs and started with itself (SECZ).

## Step 3: the three possible theses

**Thesis A: "The broker wins on volume, the transfer agent on impact"** *(my favourite)*
> In five years most tokenized share value will sit inside the existing chain (DTC and broker entitlements), because incumbents control distribution. But the format that changes the market is the issuer-sponsored one, starting where issuers have a reason to opt in: new listings and smaller companies. Custody-backed wrappers shrink to an offshore niche as regulators demand equal rights.

- *Pro:* nuanced but clear, uses all four forces and isn't flattering to Securitize. It shows you understand why banks hold back.
- *Con:* the longest to argue in about 180 words.

**Thesis B: "Split by market"**
> Issuer-sponsored tokens win in the US and regulated markets; custody-backed tokens remain the channel for global, non-US and DeFi demand, a "eurodollar" market for US stocks.

- *Pro:* simple and consistent with today's data.
- *Con:* ignores the broker/DTC format, which is exactly the one incumbents push.

**Thesis C: "Everything converges on the transfer agent"**
> Wrappers are a bridge. Once issuers tokenize natively, the reason for third-party wrappers disappears; Securitize Stocks' conversion path to ISTs is the template.

- *Pro:* clear and strong.
- *Con:* the closest to Securitize's narrative. In an interview *with* Securitize it risks sounding sycophantic if you don't defend it well, and it underestimates banks' interest in holding back.

## My advice
**Thesis A**: it answers the question by separating "size" from "impact", builds on everything you've understood (DTC, incumbents, ISTs, regulation) and brings an opinion of your own, not a summary.

But it has to convince **you**: in the call they'll ask you to defend it. Which thesis feels most yours? You can also tell me to merge or change them.

**User** (2026-12-14 10:09 UTC):

explain thesis A better

**Claude:**

Thesis A says one thing: **for the next 5 years, the largest format and the most important one will not be the same.**

## Part 1: "The broker wins on volume"
**What it claims:** in 5 years most of the value of tokenized shares will sit in the broker/DTC format, i.e. tokens that stay inside the current chain (Apple → transfer agent → DTC → bank → client).

**Why, in three steps:**
1. **Whoever has the clients decides the format.** Almost all equity investors are already with a bank or broker, and won't open a wallet to buy Apple. If tokenization comes, it comes through the bank.
2. **The bank will choose the format that keeps it at the centre.** The DTC pilot gives it efficiency (fast collateral, fewer reconciliations) without losing custody, fees, securities lending and the client relationship. ISTs instead let the client "leave" the bank.
3. **The incumbents' numbers are huge.** Even if only a small share of the stock held at DTC is tokenized, it far exceeds the whole custody-backed market today (~$4.7bn). On size, whoever starts from the central warehouse wins.

**The comparison you can use in the call:** it's like online banking. Technology changed everything, but clients largely stayed with existing banks, which adopted the technology. The "digital-only" banks didn't win.

## Part 2: "The transfer agent wins on impact"
**What it claims:** the smaller format, ISTs, will be the one that **really changes the market**, because it is the only one that shortens the chain.

**Why it matters more than volume:**
- The DTC format makes **the existing chain more efficient**, without changing it. It is an improvement.
- The IST format **changes the chain**: the company knows its shareholders, lets them vote directly, pays dividends in stablecoins, raises capital on-chain, and corporate actions run through one register (your Part 1). It is a structural change.

**Where it will grow:** not with Apple, which has no reason to tokenize, but where the company **has a concrete interest**:
- **new IPOs**: if you're born tokenized there is nothing to migrate. Securitize and Cantor work precisely on on-chain IPOs, and SECZ was born this way;
- **small and mid caps**: for a small company, reaching global investors and cutting fundraising costs is a real advantage;
- **crypto-native companies**, like Galaxy with GLXY, whose investors already have a wallet.

**The comparison:** ETFs were born as a niche product in 1993 and for years weighed little against traditional funds. But they changed how people invest, and only later became huge. Impact comes before volume.

## Part 3: what happens to custody-backed wrappers
**What it claims:** xStocks and Ondo, the largest today, **shrink to an offshore niche**.

**Why:**
- Regulation is moving towards "rights equal to the share". The Innovation Exemption accepts third-party tokens only if they give **the same rights** as the share, and wrappers don't.
- Companies are starting to object: OpenAI distanced itself from Robinhood's tokens.
- When a company issues ISTs, the wrapper loses its reason to exist: why buy a Liechtenstein certificate if you can have the real share?
- They remain useful where ISTs don't reach: non-US investors excluded from regulated channels, and open DeFi.

## How to write it in ~180 words
A possible structure:
1. **Definition** (1 sentence): "matter" can mean size or impact, and the answer differs.
2. **Volume** (2–3 sentences): the broker/DTC format, because incumbents control distribution and the DTC pilot keeps them at the centre.
3. **Impact** (2–3 sentences): ISTs, because they are the only format that shortens the chain; growth from new IPOs and small caps.
4. **Wrappers** (1–2 sentences): offshore niche, under pressure from equal-rights rules.
5. **Close on Securitize** (1 sentence): its challenge is not technology but persuading issuers, and its bet is to win on impact before banks win on volume.

## The questions they'll ask in the call (and how to answer)
- **"If ISTs are better, why won't they also win on volume?"**
  Because volume follows distribution, and distribution belongs to the banks. The better format doesn't win if whoever owns the clients has no interest in promoting it.
- **"Isn't this a bit pessimistic about Securitize?"**
  No: Securitize is betting on the format that matters most in the long run, and it has already partnered with incumbents (Computershare, NYSE) precisely to overcome the distribution problem. The risk is that tokenization "inside the chain" becomes good enough to remove the urgency for ISTs.
- **"What would change your mind?"**
  If a large S&P 500 company issued ISTs and its shareholders adopted them en masse. Or if banks started offering clients ISTs instead of entitlements. Having an answer to this question ready makes a very good impression.

Does this convince you, or is there a step that doesn't add up?

**User** (2026-12-14 10:40 UTC):

so my idea so far:

* traders don't care whether they hold direct shares or wrappers. what they care about is liquidity and being able to move those shares across different venues in as little time as possible
* Securitize's advantage of shortening the chain is real but hard to make a dent with, DTC and Computershare are huge
* in general I believe an innovation is embraced when: 1. it cuts costs for someone, or 2. it increases execution speed and simplicity. How can Securitize's solution bring these two advantages, considering the two previous points?

**Claude:**

Your criterion (an innovation spreads if it cuts costs or increases speed and simplicity for someone) works well. First I'll suggest two nuances on your points, then the answer to the question.

## Two nuances on your points

**Point 1, "traders don't care whether it's a direct share or a wrapper": true, with a "but".**
Traders don't care about the vote, but the format indirectly decides exactly the things they care about:
- **Fragmented liquidity.** Today xAAPL (Backed), AAPLon (Ondo) and bAAPL (Binance) are three different tokens, not interchangeable, each with its own liquidity. An Apple IST is *the share itself*: one instrument, connected to the NYSE's huge liquidity.
- **Reachable venues.** Wrappers can't be sold to US investors, and the US market is the largest pool of equity liquidity in the world. US regulated on-chain platforms (Innovation Exemption) accept only issuer tokens or tokens with equivalent rights.

So traders don't care about rights, but **liquidity will follow the format that the rules let into the big venues**.

There is also a second audience beyond traders: institutions and funds **must** look at legal rights, because of custody rules and investment mandates. For them a Liechtenstein certificate is often not an option.

**Point 2, "hard to make a dent in DTC and Computershare": true, but Securitize isn't trying to dent them.**
With the Computershare deal, Securitize becomes **the technology inside Computershare**. It doesn't have to beat the incumbents, it has to be their supplier. So the risk is not "losing to Computershare" but **becoming a replaceable supplier** if one day Computershare built the technology itself or DTC offered a good-enough alternative.

## Your question: costs and speed, for whom?
Let's apply your criterion to each player.

| For whom | Cuts costs? | Increases speed and simplicity? | Verdict |
|---|---|---|---|
| **Issuing company** | ✅ Yes: fewer intermediaries to communicate with shareholders and for votes (today it pays Broadridge), direct capital raising, corporate actions on one register | ✅ Yes: fundraising settled at once in stablecoins, on-chain IPOs | **The clearest beneficiary**, especially for IPOs and small caps |
| **US trader** | ⚠️ Partly: lower fees, no spread between different wrappers | ✅ Yes: 24/7, instant settlement, and only this format is allowed on US on-chain venues | **Real advantage, but only if liquid venues emerge** |
| **Non-US / DeFi trader** | ❌ No: wrappers are already cheap and free | ❌ No: the IST is permissioned, the wrapper moves better | **Wrappers win today** |
| **Banks/brokers** | ✅ Yes: fast collateral, less reconciliation | ✅ Yes | **But the DTC pilot gives the same without losing the client** |

**The honest answer:**
- For **issuing companies** Securitize brings both advantages, cost and speed, and it is the only format that does.
- For **US traders** it brings speed, provided liquid on-chain venues are built.
- For **banks** and **DeFi traders** there are equal or better alternatives: DTC for the former, wrappers for the latter.

So Securitize's adoption starts with issuers. The issuers with most to gain are small and new ones, not Apple.

## Your thesis, put together
Lining up your three points, the view could be this (in English, as it would go in the memo):

> Adoption will follow cost and speed, not legal rights: most traders do not care whether they hold a share or a wrapper, only how fast and where they can move it. On that test, the broker format wins on volume: DTC and the large brokers can add tokenized speed without changing who owns the client. Securitize's shorter chain is real, but it only cuts costs for one actor, the issuer, and most for new listings and smaller companies. For traders it matters only indirectly: in the US, issuer-sponsored tokens will be the only shares allowed on regulated on-chain venues, and they are one fungible instrument rather than competing wrappers. So in five years the broker format will matter most by size, and the issuer-sponsored format by what it changes. Securitize does not need to beat DTC and Computershare, it needs to stay inside them.

About 165 words. It's Thesis A, but built on **your** criterion (cost and speed), and that makes it yours: in the call you can say "my test for adoption is…" and then apply it.

Do you recognise yourself in it? If so I'll put it in the draft. Otherwise tell me which step to change, for example if you want to be firmer on who wins.

**User** (2026-12-14 11:14 UTC):

I'm still not convinced. In your opinion, based on everything we've said so far, what will the picture look like in 5 years?

**Claude:**

I'll give you my honest view, built on everything we've seen. The premise is that 5 years is short for financial infrastructure: the move from T+2 to T+1 in the US took years of work, and the DTC pilot alone lasts 3 years. So I imagine a 2031 of **half-done transformation**, not a completed revolution.

## The point that changes the question
Thinking it over, I believe the question "which format wins" is a bit misleading, because it mixes two different layers:

1. **The client layer**: who has the relationship with the investor (the app, the account, the interface).
2. **The register layer**: where the official record of who owns the share lives.

The three formats combine these two layers in different ways. In 5 years, in my view, **the two layers will have different winners**.

## How I see 2031

**Client layer: brokers win. On this I'm fairly sure.**
Most people will buy tokenized shares **inside an app**, as today: Robinhood, Revolut, eToro, Coinbase, their own bank. They'll have 24/7 trading and instant settlement, without knowing or caring what sits underneath. Your point 1 holds: clients care about speed and simplicity, and an app is simpler than a wallet. Whoever owns the client today will own them tomorrow.

**Register layer: two worlds coexisting.**
- **For existing shares** (Apple, Microsoft…) the DTC model wins: positions are tokenized inside the current chain. It's easier, needs no yes from companies and suits banks. By value it will be the largest format, even if invisible to the investor.
- **For new issuance** (IPOs, small caps, crypto-native companies) the native on-chain register grows, i.e. ISTs. Here the cost advantage for the issuer is real and there's nothing to migrate. The SEC is also proposing to modernise transfer-agent rules to let the blockchain be the official register. It will be a small but growing share, and the "laboratory" for how the market will work afterwards.

**Custody-backed wrappers: a niche that shrinks but doesn't disappear.**
They remain the channel for those outside regulated systems (many emerging countries) and for open DeFi. They lose ground for two reasons: rules increasingly ask for "equal rights", and when a European or US investor can buy the real share on-chain from their app, the wrapper will no longer have an advantage.

**The interesting detail:** the layers can be combined. A broker could hold **ISTs on behalf of clients**: the share is recorded on-chain by the transfer agent, and the client sees it in their usual app. In that world brokers and Securitize are not competitors; they work on different layers.

## What it means for Securitize
Securitize won't win the client layer: brokers are too strong. Securitize Stocks is an attempt, but there it competes with Robinhood and Coinbase. It can instead win **the register layer**, becoming the technology with which Computershare, the NYSE and brokers record shares on-chain.

Its existential question is then: **in 2031, will the official record move on-chain (ISTs) or stay off-chain with a tokenized "reflection" (DTC)?** For existing shares I'd bet on DTC. For new ones, on on-chain registers.

## In one sentence
> In five years, most people will hold tokenized shares through a broker app without knowing which format sits underneath; the real contest is over where the official record lives, and there the existing chain (DTC) will keep today's shares while issuer-sponsored tokens win new ones.

## What would change my mind
- **More optimistic about Securitize:** if a large S&P 500 company issued ISTs and brokers started holding them for clients.
- **More pessimistic:** if the DTC pilot became efficient enough to remove any reason to move the register on-chain, or if the SEC changed course after 2028.

One thing changes from before: I no longer say "the broker wins on volume, the transfer agent on impact". I say **the competition moves under the hood**, and there your criterion (cost and speed) decides. It seems a clearer and more defensible view to me, but the memo must say what you think. What convinces you and what doesn't?

**User** (2026-12-14 11:39 UTC):

ok, I partly agree with this view. But first you need to explain better what the DTC model is and how Securitize acts in it. Then we need to understand whether the two systems, DTC and IST, can coexist. Why should regulation increasingly require equal rights? Why should Computershare, the NYSE and brokers record shares on-chain? Why should small companies prefer to list via ISTs?

**Claude:**

Good questions: some of them put the view I gave you under pressure, and I'll say so point by point.

## 1. What the DTC model is and what role Securitize plays

**The DTC model, in brief:** DTC holds almost all US shares. With the pilot (SEC no-action letter, December 2025, 3 years) participant banks can ask that their positions at DTC also exist **as tokens** on approved blockchains. The official record stays in DTC's system, the tokens move only between participant banks and the end client sees nothing.

**Securitize in all this: practically no direct role.** I found no trace of its involvement in the DTC pilot, which is DTCC infrastructure. The only link is indirect: with **Securitize Stocks**, the Apple or Nvidia shares under the tokens are bought through Securitize's broker and so sit, like all shares, in the DTC chain. Securitize uses DTC like any broker.

They are **two parallel roads**, not one inside the other:
- **DTC:** tokenizes from the centre, without touching the company's register.
- **Securitize (IST):** tokenizes from the company's register, with the transfer agent.

## 2. Can DTC and ISTs coexist?
**Yes, and there is already a precedent that shows it.**

In the US today you can already hold your shares **directly registered with the transfer agent**, outside DTC. It's called **DRS (Direct Registration System)**. It has existed for decades and coexists with DTC: the same share in two "forms", and you can move it from one form to the other.

**An IST is, in essence, an on-chain DRS**: the share registered directly in your name, but as a token. Galaxy works this way too: GLXY holders can choose to convert their shares into tokenized form.

**But the precedent also teaches something uncomfortable:** DRS has always remained **a niche**. Almost everyone keeps shares at their broker, i.e. in DTC, because it's more convenient. The only spike came in 2021–22, when GameStop fans moved shares into DRS for "ideological" reasons, not cost or speed.

**For your view:** coexistence yes, but history says the "direct" form grows only if it offers a concrete advantage. The difference between ISTs and DRS is that an IST can give 24/7, instant settlement and use as collateral, while DRS gave none of this. If those advantages don't materialise, ISTs risk going the way of DRS.

**The cost of coexistence:** the same share in two forms means split liquidity, conversions to manage and corporate actions that have to handle both. It's exactly the problem of your Part 1.

## 3. Why should regulation require "equal rights"?
Here I need to correct myself: "**increasingly**" was my prediction, stated too confidently. The signals pointing that way are these:
- **Investor protection.** The main risk is that someone buying "tokenized Apple" believes they own Apple. SEC Commissioner Hester Peirce reminded in July 2025 that a token issued by a third party may be a different product from the share, e.g. a derivative. European regulators have also warned about the risk of misunderstanding.
- **Companies object.** The OpenAI–Robinhood case: a company doesn't want someone selling "tokens of itself" without its consent.
- **Structural risk.** With wrappers, if the SPV or custodian fails, recovery depends on less-tested laws.
- **The most concrete signal:** the SEC Innovation Exemption admits to US on-chain venues **only** issuer tokens or tokens with equivalent rights.

**What is more accurate to say:** regulators **don't ban wrappers**, but they limit the **entry points**. Regulated markets and official on-chain venues open only to tokens with full rights. Wrappers stay legal but are confined outside those channels. In the memo I'd write this, not "increasingly equal rights".

## 4. Why should Computershare, the NYSE and brokers go on-chain?
For all three the main answer is **defensive**: they adopt the innovation so as not to lose ground.

**Computershare**
- The risk is that the register gets bypassed: if DTC tokenizes positions, or if new native transfer agents (Superstate, Fairmint) attract issuers, Computershare loses centrality.
- With Securitize it offers its clients an extra option without losing them, and opens a new revenue stream.

**NYSE**
- The pressure is **24/7 trading**. Offshore wrappers, crypto exchanges and new platforms already trade "US shares" while the NYSE is closed, and that volume leaves its market.
- A tokenized platform lets it win that flow back, and attract new native listings.

**Brokers: here the incentive is weakest.**
- Traditional brokers already have the DTC pilot for efficiency and no reason to push clients towards ISTs.
- Crypto-native ones (Coinbase, Kraken, Robinhood) do: they want to offer 24/7 shares to global clients on their on-chain systems.
- So brokers will move **at two speeds**.

## 5. Why should a small company prefer ISTs?
Here too the question forces me to scale back.

**First a clarification:** you don't "list on ISTs". The IST is the **form** of the shares; the company stays listed on an exchange (NYSE, Nasdaq) or not.

**The theoretical advantages for a small cap:**
- **knowing who its shareholders are** and talking to them directly;
- **cheaper and faster capital raising**, sold on-chain directly to verified investors and settled in stablecoins;
- **access to global investors** who already use wallets;
- **24/7 trading**, useful for those with little liquidity today.

**The problem:** the real trouble with small caps is that **nobody buys them**. They have little liquidity, no analysts covering them, few investors. Tokenization doesn't create demand out of nothing.

**There is a concrete precedent:** Exodus (a crypto wallet) issued tokenized shares in 2021 precisely through Securitize, on Algorand. Trading in tokenized form stayed very limited, and the company later listed on a traditional exchange.

**The correct version:** ISTs suit companies that **already have an on-chain investor base**: crypto-natives like Galaxy, Exodus, Securitize itself (SECZ), or companies with a strong community. For a "normal" small cap the advantage is more theoretical than proven.

## What changes in the view
Your questions make it more honest:

1. **Client layer:** brokers win. Confirmed.
2. **Register layer:** DTC for existing shares. Confirmed, and the DRS precedent reinforces it.
3. **ISTs:** not "new and small companies" in general, but **companies with an investor base already on-chain**. A narrower segment, which can widen only if ISTs give concrete advantages (24/7, collateral, fundraising) that DRS never gave.
4. **Wrappers:** not banned, but **excluded from regulated channels**. They stay offshore and in DeFi.

**The strong idea that emerges, born from your questions:**
> Direct registration already exists (DRS) and stayed a niche because it offered no cost or speed advantage. Issuer-sponsored tokens are DRS on-chain: they will grow only if they deliver what DRS never did.

This sentence uses your criterion (cost and speed) and a historical precedent. In my view it's the right core for your view: what do you think?

**User** (2026-12-14 13:04 UTC):

for me 24/7 trading is not a real advantage of tokenization. on 6 December Nasdaq extended its trading hours.

- `[tool] WebSearch`

**Claude:**

You're right, I checked: on **6 December 2026** Nasdaq and NYSE Arca launched **23/5 trading**, i.e. 23 hours a day, 5 days a week, with a one-hour break each evening. The SEC had approved Nasdaq's proposal in April 2026.

It's a very good observation, and it dismantles an argument I had used several times.

## What changes
**1. 24/7 is no longer an exclusive advantage of tokenization.** A difference remains only for weekends and the one-hour break, i.e. a marginal advantage.

**2. It strengthens your thesis about incumbents.** Traditional exchanges took tokenization's most "visible" advantage **without using blockchain**. It's the same pattern as the DTC pilot: the incumbent absorbs the innovation and so removes the urgency for change.

**3. I need to correct an earlier point.** I told you the NYSE goes on-chain so as not to lose overnight trading to wrappers. With 23/5 that motive weighs much less, so the NYSE's interest in tokenization must be found elsewhere, e.g. in new native listings.

## What remains truly unique to tokenization
The key distinction is between **trading** and **settling**:
- **Trading** means agreeing price and quantity. It now happens 23/5 even without tokens.
- **Settlement** means actually exchanging security and money. Even if you buy at 3 a.m., final settlement still happens in **T+1** and goes through DTC, which follows banking-system hours.

The advantages that only tokens give today are therefore:
1. **Instant, atomic settlement** (security against stablecoin in the same instant, even at weekends).
2. **Mobility**: moving the security between venues, wallets or counterparties as collateral in minutes.
3. **Direct register**: the company knows who its shareholders are (ISTs only).

Rephrasing: **"Trading hours can be extended without tokens; settlement and mobility cannot."**

## For the memo and the log
- **Memo:** in section 1 the sentence on wrappers ("24/7 trading") stays correct, because they really trade at weekends too. In section 2, instead, "24/7 venues" should be replaced with something like "*open DeFi pools and crypto venues*".
- **"Working with AI" log:** this is a perfect example for the section *"where AI got it wrong and how you noticed"*. I (the AI) presented 24/7 as a distinctive advantage of tokenization; you noticed that Nasdaq had just extended hours to 23/5, and this moved the argument from trading to settlement. It's the kind of correction they read most closely: note the date and the source.

**Sources:**
- [Nasdaq — U.S. Stock Trading Now Runs 23 Hours a Day, Five Days a Week (7 Dec 2026)](https://www.nasdaq.com/press-release/us-stock-trading-now-runs-23-hours-day-five-days-week-2026-12-07)
- [Nasdaq — Nasdaq Moves To Nearly Round-The-Clock Trading With New 23/5 Schedule Starting Dec. 6](https://www.nasdaq.com/articles/nasdaq-moves-nearly-round-clock-trading-new-23-5-schedule-starting-dec-6)
- [Morgan Lewis — NYSE Arca and Nasdaq to Launch 23-Hour Trading Sessions](https://www.morganlewis.com/pubs/2026/12/nyse-arca-and-nasdaq-to-launch-23-hour-trading-sessions)
- [Jones Day — NYSE and Nasdaq Move to 23-Hour Trading Day](https://www.jonesday.com/en/insights/2026/09/nyse-and-nasdaq-move-to-23hour-trading-day-overnight-session-is-an-evolution-but-not-yet-a-revolution)
- [Schwab — What to Know About 23/5 Trading at NYSE, Nasdaq](https://www.schwab.com/learn/story/what-to-know-about-235-trading-nyse-nasdaq)

**User** (2026-12-14 13:14 UTC):

I agree that the traditional players are adopting blockchain technology so as not to lose ground. I believe these players (DTC and Computershare) will remain the main ones; the point is that Securitize has to emerge as a technology they can use (a bit like Aave or Morpho, where big funds are launching their products)

**Claude:**

It seems a strong thesis to me, and it's yours: it comes from your own experience with Morpho and curators, not from an analysis read elsewhere. Before writing it I'll stress-test it, so it holds up in the call.

## Why the Aave and Morpho analogy works
On Morpho, whoever owns the client doesn't win: Coinbase offers bitcoin-backed loans to its users **using Morpho under the hood**, and asset managers launch vaults under their own brand. The client sees Coinbase or the manager; the protocol stays invisible but collects value from everyone.

For Securitize, proof that the model works already exists:
- **BUIDL**: the brand is BlackRock, the rails are Securitize's. Exactly the "infrastructure under a big player's product" pattern.
- **Computershare**: the same pattern for shares. The client is Computershare's, the technology is Securitize's.

## Two caveats (the questions they'll ask in the call)
**1. Morpho and Aave are neutral protocols, Securitize is a company.**
Anyone can build on Morpho without asking permission and without fearing that Morpho will steal their clients. Securitize, instead:
- has **Securitize Stocks**, which competes with brokers for the end client;
- has **Securitize Markets** (broker-dealer and ATS), which competes with venues.

A broker or an exchange might ask: *"Why should I build on the rails of someone who competes with me?"* To become "the Morpho of tokenized stocks" Securitize would need to be **neutral**, and today it isn't entirely. This is the sharpest point you can bring.

**2. DTC will probably not use Securitize.**
DTC builds its infrastructure itself. Securitize's realistic clients are therefore transfer agents (Computershare, Continental), exchanges (NYSE), asset managers (BlackRock) and crypto-native brokers. It's still a big market.

## Draft section 3 (~190 words)
I put together your thesis, your cost-and-speed criterion, the 23/5 observation and the DRS precedent:

> **3. My view: the incumbents win, on new rails**
>
> Five years from now, the format that matters most will be the one incumbents control: shares held through brokers and DTC, increasingly settled on-chain. Incumbents adopt what threatens them. Nasdaq moved to 23-hour trading on 6 December without a single token [10], and DTC is tokenizing positions without touching the chain of ownership [11]. Trading hours can be extended without tokens; instant settlement, collateral mobility and a direct shareholder register cannot. Those are tokenization's real gains, and incumbents will want them.
>
> Direct registration is a warning: US investors can already hold shares directly with the transfer agent, and few do, because it offers no cost or speed advantage. Issuer-sponsored tokens will not win by asking investors to leave their broker.
>
> Securitize's path is to become the rails incumbents build on, as fintechs and asset managers now launch products on Aave and Morpho. BlackRock's BUIDL and the Computershare deal show it can [6][12]. The condition is neutrality: the more Securitize competes for the end client, the harder it is to be everyone's infrastructure.

With this section the memo reaches **about 610 words**, in line with the 600 requested.

**What I decided and what needs checking:**
- The first sentence answers the question **explicitly** ("which format will matter most"), because the rubric asks for a clear opinion.
- The last sentence, on neutrality, links the view to section 2: the two sections echo each other.
- Sources to add:
  - [10] Nasdaq press release, 7 December 2026
  - [11] SEC no-action letter to DTC, 11 December 2025
  - [12] BlackRock/Securitize release on the BUIDL launch (March 2024)
  - for Morpho, a source on Coinbase loans on Morpho (January 2025). Check it yourself, since you know that world well.

Do you recognise yourself in it? If so I'll put it in the draft and add the sources. If you want to change something, e.g. be more or less hard on Securitize's neutrality, tell me where.

**User** (2026-12-14 13:26 UTC):

translate it. also, I want to understand what the real advantages are for a company of knowing who owns its shares.

**Claude:**

## Section 3 in Italian

*[Italian translation of the draft above, omitted here.]*

## The real advantages, for a company, of knowing its shareholders

**How it works in the US today.** The company sees only "Cede & Co" in its register. To find out who is behind it, it has three tools, all imperfect:
- **NOBO lists** via Broadridge: they list only shareholders who haven't objected. Those who object (OBO, "objecting beneficial owner") stay anonymous.
- **Form 13F**: managers with over $100m report positions, but quarterly and with a 45-day delay.
- **Schedule 13D/13G**: only those above 5% report, within 5 business days.

The result is a picture that is **partial, late and expensive**.

### The concrete advantages

**1. Reaching quorum and getting shareholders to vote.**
The most concrete problem. Companies with many retail shareholders struggle to reach quorum at meetings, because retail votes little and is hard to reach. So they spend on **proxy solicitors**, firms that track down and solicit shareholders, and pay Broadridge to distribute voting materials. With a direct register the company can contact shareholders and have them vote directly and cheaply.

**2. Spotting an activist or a takeover early.**
Today an activist fund can build up almost 5% before having to disclose it, and the company finds out late. With a real-time register the company sees immediately who is buying, and has more time to engage or defend itself.

**3. More effective investor relations.**
If you know who your shareholders are you can understand who is selling and why, whom to retain and where to look for new ones. Many companies today pay for "shareholder identification" services precisely to reconstruct this.

**4. Simpler corporate actions and fewer errors.**
Dividends, cash/stock elections and mergers reach the shareholder directly, without going through five layers. This is the link with your Part 1: in the Teslo/SpaceY acquisition every election goes through the chain, with error risks and earlier deadlines set by each intermediary.

**5. Capital raising and loyalty.**
- Offering capital increases **directly** to your shareholders, with lower distribution costs.
- Loyalty programmes: rewarding long-term shareholders, e.g. with "loyalty shares" that give more votes to those who hold long, or with discounts and perks. Today, getting a shareholder benefit often requires asking your broker for a letter: it's cumbersome.

### The limits, for an honest view
- **For large companies the advantage is small.** Apple already has investors, analysts and reaches quorum without trouble. The advantage grows with the share of retail holders and as size decreases.
- **Privacy.** Many investors **don't want** to be known: that's why OBO status exists. A transparent register could discourage them, or require rules on who sees what.
- **In Europe it partly exists already.** The **SRD II** directive (Shareholder Rights Directive II) gives EU listed companies the right to identify their shareholders through intermediaries. The novelty of ISTs is mainly American; in Europe it's **speed** (real time instead of on request).
- **A wallet is not a person.** The company sees an address. The transfer agent knows the identity through KYC, so an intermediary is still needed to link the two.

### In short
The advantage is real but **concentrated**: it matters a lot for companies with many retail shareholders, activism risk or complex corporate actions, and little for large, well-covered companies. It fits your view: on its own it isn't enough to move incumbents, but it's a good argument for Securitize with specific companies.

If you like, in section 2 or 3 we can mention it in half a sentence, e.g. "*a direct shareholder register (faster quorum, earlier sight of activists)*". Tell me also whether section 3 convinces you as it is: I'll put it in the draft with the sources.

**User** (2026-12-14 13:33 UTC):

ok, let's continue along this line, that Securitize should collaborate with the incumbents. give me a practical example of how it could collaborate

**Claude:**

I'll give you three examples, from the most concrete to the most ambitious. The first is closest to the Morpho analogy, so I'll develop it in detail.

A premise so as not to mix levels: the agreements with Computershare, the NYSE, BlackRock (BUIDL) and the collaboration with **KB Securities** in Korea really exist. The flows below are instead **hypothetical scenarios** built on those agreements.

## Example 1: Securitize as "rails" for a broker (the Morpho model)

**The situation:** "NeoBroker", an imaginary European neobroker with 2 million clients, sells US shares. Today it buys them through a US correspondent broker, which settles T+1 via DTC. NeoBroker would like two things:
1. to let clients **use their shares as collateral** for a loan (Lombard loan) within minutes;
2. to **settle trades instantly in stablecoins**, even at weekends.

**How it collaborates with Securitize:**
1. NeoBroker integrates Securitize's APIs. For the client the app stays identical.
2. When the client buys Apple, under the hood the share is recorded as a token: an IST if Apple has opted in, otherwise an entitlement through Securitize Markets. The token sits in a wallet held by NeoBroker in the client's name.
3. The client asks for a loan in the app and posts the shares as collateral: the token moves into the collateral contract within minutes, without waiting for T+1.
4. When Apple pays a dividend, it arrives automatically in the client's account.

**Who gains what:**
- **NeoBroker** keeps the client, the brand and the fees, and has a new product (instant loans against shares) that competitors don't.
- **Securitize** takes a fee on every asset and every transaction, without having to acquire clients one by one.
- **The client** doesn't even know there is a blockchain: they just see the loan arrive in 5 minutes instead of 2 days.

**The parallel with Morpho:** it's the same pattern as Coinbase, which offers bitcoin loans using Morpho under the hood. Securitize becomes invisible, but every broker that integrates it multiplies its volumes.

## Example 2: Computershare and a company with many retail shareholders

**The situation:** an imaginary US mid-cap, very popular with small investors, struggles to reach quorum and spends a lot on proxy solicitors. It is already a Computershare client.

**How the collaboration works** (based on the real April 2026 agreement):
1. The company switches on the IST option with one click: Computershare offers it, Securitize provides the technology.
2. Shareholders who want to can convert their shares from "at the broker" to "token in my own wallet", which is still the same share.
3. For those who convert, the company sees shareholders in real time, lets them vote directly and pays dividends in stablecoins.
4. Those who don't convert notice nothing.

**Who gains what:**
- **The company** saves on voting costs and has a direct dialogue with shareholders.
- **Computershare** offers a new service and keeps the client instead of losing it to native transfer agents.
- **Securitize** is paid by Computershare, which brings it thousands of issuers.

## Example 3: the "bridge" between DTC and ISTs (the most ambitious)

**The problem:** if two forms of the same share coexist (tokenized DTC positions and ISTs), someone must allow **moving quickly from one to the other**. Otherwise liquidity stays split: it's the DRS problem, where moving shares between the two forms takes days.

**The collaboration:** Securitize, as a digital transfer agent, builds the bridge. An institutional investor moves shares from its DTC position to an IST, to use them on an on-chain venue, and back, within minutes. Securitize becomes the **conversion point** between the traditional and the on-chain world.

**Why it matters:** it's the most strategic role. It doesn't compete with DTC, but makes it compatible with ISTs. As with cross-chain bridges in crypto, whoever controls the passage between two worlds becomes indispensable to both.

## What it implies for Securitize: the neutrality knot
All three examples work only if incumbents **trust** Securitize. In example 1, NeoBroker will ask itself: *"Securitize Stocks sells the same shares directly to clients: am I building on a competitor's rails?"*

The path consistent with your thesis would be for Securitize to **distribute Securitize Stocks through partners** (white label) instead of competing directly for the end client. It's a concrete product suggestion, and in the call it makes a difference because it shows you think like a product person, not just an analyst.

## For the memo
There's no room for the examples (we're already at ~610 words), but **Example 1** is perfect to tell in the call. In the memo half a sentence is enough, e.g. in section 3: "*…as fintechs and asset managers now launch products on Aave and Morpho: a broker keeps the client, Securitize runs the settlement underneath.*"

Shall I put section 3 in the draft with this addition?

**User** (2026-12-14 13:55 UTC):

ok, let's rewrite this third part. remove this part: "Direct registration is a warning: US investors can already hold shares directly with the transfer agent, and few do, because it offers no cost or speed advantage." and add this:

a DeFi system that truly competes with banks, with a different UX, where an investor could choose the tokenized version over the traditional one to better meet their needs, which could be: speed of settlement, lower borrowing costs than a traditional bank, feeling like an engaged shareholder, being able to transfer or convert their securities more easily and instantly.

- `[tool] Edit` ×2
- `[tool] Bash`

**Claude:**

I rewrote section 3 and put it in memo_part2_draft.md. The direct registration (DRS) paragraph is gone. In its place there is a new paragraph with your idea: tokenization gives the investor a real choice, through a different UX. The section is 192 words and the **full memo reaches 620**, in line with the ~600 requested.

**In English (memo version):**

> **3. My view: the incumbents win, on new rails**
>
> Five years from now, the format that matters most will be the one incumbents control: shares held through brokers and DTC, increasingly settled on-chain. Incumbents adopt what threatens them. Nasdaq moved to 23-hour trading on 6 December without a single token [10], and DTC is tokenizing positions without touching the chain of ownership [11]. Trading hours can be extended without tokens; instant settlement, collateral mobility and a direct shareholder register cannot.
>
> That is where tokenized shares give investors a real choice. On-chain, the same share can settle instantly, back a loan at DeFi rates rather than a bank's margin rate, move or convert between venues in minutes, and make its holder a known, voting shareholder. A different user experience, not just a faster back office, is what will force banks to compete.
>
> Securitize's path is to become the rails both sides build on, as fintechs now launch products on Aave and Morpho [13]: the broker keeps the client, Securitize runs the settlement underneath. BUIDL and the Computershare deal show it can [6][12]. The condition is neutrality: the more Securitize competes for the end client, the harder it is to be everyone's infrastructure.

*[Italian translation of the same section omitted here.]*

**How I connected your paragraph to the thesis.** The delicate point was a possible contradiction: if incumbents win, how can DeFi "truly compete" with banks? I resolved it like this: incumbents remain the largest, but it's precisely the tokenized alternative, with its different UX, that forces them to innovate. That's why in the last paragraph I wrote "*the rails both sides build on*": Securitize serves both incumbents and new DeFi players.

**To check before submitting:**
1. **Sources 12 and 13** (BUIDL launch, Coinbase loans on Morpho) are marked "TO VERIFY" in the draft. You know the Morpho one better.
2. **"Back a loan at DeFi rates"**: there's a limit to keep in mind for the call. ISTs are permissioned, so they don't enter open DeFi pools, only DeFi markets with verified access. Aave launched one for tokenized assets (Horizon, in 2025 if I remember correctly): check it. If they ask, that's the right answer.
3. **"Make its holder a known, voting shareholder"** holds only for ISTs, not for wrappers or Securitize Stocks. With that "*can*" the sentence stays correct.

**User** (2026-12-14 14:03 UTC):

the concept is there but I don't like how you wrote it. Replace the term "incumbent" with something easier to understand. I don't like these sentences, change them to a more positive view of Securitize:

"Five years from now, the format that matters most will be the one incumbents control: shares held through brokers and DTC, increasingly settled on-chain."

"The condition is neutrality: the more Securitize competes for the end client, the harder it is to be everyone's infrastructure."

- `[tool] Edit` ×2
- `[tool] Bash`

**Claude:**

I updated section 3 in memo_part2_draft.md. "Incumbents" became **"established players"**, clearer for the reader, and the two sentences now look at Securitize positively. No "incumbent" is left in the memo. The total is **630 words**.

**The updated section (new parts in bold):**

> **3. My view: established players, on Securitize's rails**
>
> **In five years, the format that matters most will be real shares recorded on-chain and reached through the institutions investors already use: brokers, transfer agents and DTC. Established players are adopting what challenges them.** Nasdaq moved to 23-hour trading on 6 December without a single token [10], and DTC is tokenizing positions without touching the chain of ownership [11]. Trading hours can be extended without tokens; instant settlement, collateral mobility and a direct shareholder register cannot.
>
> That is where tokenized shares give investors a real choice. On-chain, the same share can settle instantly, back a loan at DeFi rates rather than a bank's margin rate, move or convert between venues in minutes, and make its holder a known, voting shareholder. A different user experience, not just a faster back office, is what will force banks to compete.
>
> **Securitize is well placed to** become the rails both sides build on, as fintechs now launch products on Aave and Morpho [13]: the broker keeps the client, Securitize runs the settlement underneath. BUIDL and the Computershare deal show **the model already works** [6][12]. **With a regulated stack in both the US and the EU, Securitize can be the infrastructure that banks and DeFi venues alike trust.**

*[Italian rendering of the changed sentences omitted here.]*

**What changed in tone:**
- Before, the view said "established players win" and Securitize looked like a supplier in difficulty. Now the winning format is **real shares on-chain**, i.e. Securitize's format, reached through established players. Securitize is the link between the two worlds.
- The neutrality sentence is gone. You don't lose the memo's balance, because the risks stay in section 2. If they ask about weaknesses in the call, neutrality remains a very good answer to give out loud.

**User** (2026-12-14 14:07 UTC):

what's the difference between my view and that of Securitize's CEO here? https://www.youtube.com/watch?v=J1mA8Bkq0xs

- `[tool] Agent` (could not read the video transcript)
- `[tool] ToolSearch`
- `[tool] navigate`
- `[tool] ToolSearch`
- `[tool] browser_batch`

**Claude:**

I opened the video in Chrome. It's a Yahoo Finance interview with Carlos Domingo, Securitize's CEO, from about a year ago. Now I'll open the transcript.

- `[tool] browser_batch` ×2
- `[tool] tabs_close_mcp`

**Claude:**

I read the transcript in Chrome. The video is a **Yahoo Finance interview with Carlos Domingo**, Securitize's founder and CEO, from **2 November 2025**, right after the SPAC listing announcement. It's over a year old, and that matters: a lot has happened since.

## What Domingo says, in 4 points
1. **What tokenization is:** moving ownership records from old, separate systems to a public blockchain. The advantages: broader access, securities easier to move and to use as collateral for a loan, timely dividends.
2. **"Native" token, not "twin":** Securitize works with issuers, and the token *is* the security, not a copy.
3. **How you get there:** today your shares are registered to Cede & Co (DTC). You can ask for them to be registered **in your name** with the transfer agent; if the transfer agent uses a blockchain, you receive a token, really own the share and vote directly.
4. **The future:** new technologies don't immediately replace old ones (he cites banks still using mainframes). **A parallel market** will emerge on blockchain, faster and cheaper, and "over time" the old one will migrate there. The strongest demand will come from **non-US** investors: in Europe many people don't have a brokerage account but use crypto.

## Where you agree
- **The current system won't disappear soon.** He uses the mainframe analogy; you say established players remain the main ones.
- **The advantages are the same.** Moving securities, using them as collateral, dividends and direct votes: your section 3 lists almost the same ones.
- **Neither bets on 24/7.** He doesn't cite it as an advantage, and you dropped it after Nasdaq's 23/5.

## Where you differ: three points

**1. Parallel market or rails inside the existing system?** The main difference.
- **Domingo:** a new, parallel market emerges, and the old one migrates towards it over time.
- **You:** the old system adopts blockchain, and Securitize becomes the rails *inside* that system (the Morpho model).

**2. Who leaves the broker?**
- **Domingo:** the investor takes shares out of DTC and registers them in their own name. Exactly the **DRS** mechanism, only on-chain.
- **You:** investors reach real shares **through** the broker they already use, without leaving it.

The DRS precedent, which we removed from the memo, is precisely the argument against Domingo's view: direct registration has existed for decades and remained a niche. Keep it ready for the call.

**3. Where does demand come from?**
- **Domingo:** mainly from **non-US** investors, who access shares through crypto.
- **You:** you don't mention it. Yet it's a point in your favour: wrappers (xStocks, Ondo) serve that demand today. Domingo's bet is to win it with real shares instead of wrappers.

## The most interesting detail for the call
In 2025 Domingo described a parallel market. But what Securitize **did** in 2026 goes in the direction of your view:
- **Computershare** (April 2026) and **NYSE** (March 2026): integration with established players, not a parallel market;
- **Securitize Stocks** (October 2026): shares through the broker, not registered in the investor's name.

In the call you can say: *"In 2025 the CEO talked about a parallel market; the 2026 moves show a strategy of integration with existing infrastructure, which is my thesis."* It shows you've followed the company over time, not just read one source.

**Watch out for a tension.** Domingo says there is "no other copy" of the security. Yet the legal record that prevails is the transfer agent's off-chain register. It isn't necessarily a contradiction: the token is the representation, the transfer agent's register is the legal reference. If they ask, you can separate the two levels.

## For the memo
Domingo could be cited in section 3 with a sentence that sharpens the view, e.g.:

> "Securitize's CEO describes a parallel on-chain market that the old one slowly migrates to [14]; I expect the opposite: the old market adopting Securitize's rails."

But the memo is already at 630 words: to fit the sentence I'd cut elsewhere.

**Source:** [Yahoo Finance, "Why companies are tokenizing their stocks", 2 Nov 2025](https://www.youtube.com/watch?v=J1mA8Bkq0xs)

**User** (2026-12-14 14:23 UTC):

No, only for the call

- `[tool] Write`

**Claude:**

OK, the comparison with Domingo stays out of the memo. I saved it in call_notes_part2.md, together with the other points we left out but you need out loud:
- Securitize's neutrality and the white-label suggestion;
- DTC staying inside the chain and ISTs shortening it;
- Nasdaq 23/5;
- the NeoBroker example;
- the advantages for companies of knowing their shareholders;
- what would change your mind.

That way you have everything in one place before the call.

**User** (2026-12-14 14:58 UTC):

for the note I want it like this:

Established players are adopting what challenges them. for example: Nasdaq moved to 23-hour trading on 6 December because crypto markets are starting to take some markets from them. but Trading hours can be extended without tokens; instant settlement, collateral mobility and a direct shareholder register cannot.

That is where tokenized shares give investors a real choice. On-chain, the same share can settle instantly, back a loan at DeFi rates rather than a bank's margin rate, move or convert between venues in minutes, and make its holder a known, voting shareholder. A different user experience, not just a faster back office, is what will force banks and brokers to compete and that's where the battle will be.

In both cases Securitize is well placed to become the rails both sides build on (who are this both sides). In the first case (the faster back office) Computershare keeps the client, Securitize runs the settlement underneath. In the second case the transfer agent model will win and the markets will converge into elimnate the other intermediaries but this will take more than five years.

In five years, the format that matters most will be the ones give investors more composability, liquidity and accessibility  Securitize  real shares recorded on-chain and reached through the institutions investors already use: brokers, transfer agents and DTC.

wdyt about this one?

**Claude:**

I like it: it's more yours and more interesting than my version. It has two strong ideas that were missing before:
1. **Two distinct battles:** the faster back office, where established players count, and the investor's UX, where the real game is played.
2. **Two time horizons:** a hybrid world at 5 years, and beyond 5 years the victory of the transfer-agent model. It's consistent and answers in advance the question "so does Securitize win or not?".

But there are five points to fix.

## What I would fix

**1. "Because crypto markets are starting to take some markets from them"**
It's a strong causal claim, and in the call they'd ask for the source. Nasdaq justified 23/5 mainly by international investor demand. The same idea can be said verifiably: *"to meet global demand for round-the-clock trading, which crypto venues already offer"*. It's a fact, and the reader makes the link with crypto competition on their own.

**2. "Both sides": who are they?**
In your text the "two sides" are really the **two cases** you describe right after: the back office (established players) and the investor experience (new on-chain and DeFi players). Just say so: *"Securitize is well placed in both battles"*, and the question in brackets disappears.

**3. The last paragraph has a hidden contradiction**
You write that the format that gives the most **composability, liquidity and accessibility** will win. But today, on these three criteria, **wrappers** win (xStocks and Ondo), not Securitize, whose tokens are permissioned. A careful reader would notice. The fix is to merge the two ideas: the winners will be **real on-chain shares that offer the composability and access wrappers offer today**. That way the sentence also says what Securitize must do to win.

**4. A piece of evidence is missing**
You removed the sentence on BUIDL and Computershare. The rubric asks for *"a clear opinion with sources"*, and that is the only proof that the "rails under the hood" model already works. I'd put it back in half a sentence.

**5. English to polish**
Some typos ("elimnate", "the ones give"), and "converge into eliminate" is grammatically wrong.

## Your version, polished
I kept your structure and your ideas, changing only the five points above:

> **3. My view: two battles, one set of rails**
>
> Established players are adopting what challenges them. Nasdaq moved to 23-hour trading on 6 December to meet global demand for round-the-clock trading, which crypto venues already offer [10]. But trading hours can be extended without tokens; instant settlement, collateral mobility and a direct shareholder register cannot.
>
> That is where tokenized shares give investors a real choice. On-chain, the same share can settle instantly, back a loan at DeFi rates rather than a bank's margin rate, move or convert between venues in minutes, and make its holder a known, voting shareholder. A different user experience, not just a faster back office, will force banks and brokers to compete, and that is where the battle will be.
>
> Securitize is well placed in both battles. In the back office, established players such as Computershare keep their clients while Securitize runs the settlement underneath, as fintechs now build on Aave and Morpho [13]; BUIDL and the Computershare deal show this already works [6][12]. In front of the investor, the transfer-agent model should win over time and remove intermediaries from the chain, but that will take longer than five years.
>
> In five years, then, the format that matters most will be real shares recorded on-chain that match the composability, liquidity and access wrappers offer today, reached through the institutions investors already use: brokers, transfer agents and DTC [11].

It's about 215 words, so the memo reaches about **650**. A bit over 600 but acceptable ("about 600 words"). If you want to get back under, something in section 1 can be shortened.

**A note on where the answer sits:** the conclusion comes at the end, which is a legitimate choice because the text builds the reasoning. The title ("two battles, one set of rails") still anticipates the thesis, so a hurried reader gets it straight away.

Is this OK? If so, I'll replace it in the draft.

**User** (2026-12-14 15:04 UTC):

what does this mean: "In five years, then, the format that matters most will be real shares recorded on-chain that match the composability, liquidity and access wrappers offer today,"

**Claude:**

The sentence says: **in five years the format that matters most will be the one that combines the best of both worlds.**

## The reasoning, piece by piece
- **"Real shares recorded on-chain"**: real shares, recorded on-chain. They give full rights (vote, dividends, legal ownership), i.e. the strength of Securitize and ISTs.
- **"that match the composability, liquidity and access wrappers offer today"**: that reach the same level of composability, liquidity and access that wrappers offer today. These are the strengths of xStocks and Ondo:
  - **composability**: using the token in DeFi, as collateral or in a pool;
  - **liquidity**: trading it easily, on many venues;
  - **access**: buying it from almost anywhere, in a few steps.

## Why I wrote it this way
Today there is a forced trade-off:

| | Legal rights | Composability, liquidity, access |
|---|---|---|
| **Wrappers** (xStocks, Ondo) | ❌ weak | ✅ strong |
| **Real on-chain shares** (Securitize ISTs) | ✅ strong | ❌ limited (permissioned) |

In your version you said the format with the most composability, liquidity and accessibility would win. Read that way, wrappers would win today, which isn't your thesis.

The sentence resolves the contradiction: the winner is whoever **removes the trade-off**, i.e. offers real shares *and* the ease of use of wrappers. It's also implicitly the challenge for Securitize: it already has the rights; it has to win ease of use.

## If it feels too dense
A simpler version:

> "In five years, the format that matters most will be real on-chain shares that are as easy to use as wrappers are today, reached through the institutions investors already use: brokers, transfer agents and DTC."

"As easy to use as wrappers" sums up composability, liquidity and access in simpler words. Which do you prefer?

**User** (2026-12-14 15:06 UTC):

give me an example of the composability, liquidity and access that wrappers give today

**Claude:**

Here are three concrete examples, one per feature. For each I compare with a Securitize IST.

## 1. Composability: using the token inside other products
**Example:** an investor holds xTSLA (xStocks' tokenized Tesla) on Solana. They can:
- **deposit it as collateral** on a DeFi lending protocol (e.g. Kamino, on Solana) and borrow USDC without selling the shares;
- **put it in a liquidity pool** on a DEX like Raydium, earning fees from traders.

The same token in three different uses (investment, collateral, liquidity), without asking anyone's permission: a wallet is enough.

**With an IST:** the token can only go to allowlisted wallets. It can't enter open DeFi pools, because any unverified wallet could receive it. It needs "permissioned" DeFi markets, with only verified participants, and there are few today.

## 2. Liquidity: trading it easily, on many venues
**Example:** xStocks trades at the same time on:
- **centralised exchanges**: Kraken, Bybit;
- **decentralised exchanges**: Jupiter, Raydium.

Also **on Saturdays and Sundays**, when the stock market is closed. By mid-2026, xStocks had passed **$25 billion in traded volume** since launch (June 2025).

**With an IST:** it trades only on authorised venues and between verified investors, e.g. Securitize Markets' ATS or the future platforms under the Innovation Exemption. Fewer venues and fewer counterparties, so less liquidity.

## 3. Access: buying it from almost anywhere, in a few steps
**Example:** Maria lives in Argentina and wants $20 of Tesla shares to protect herself against peso inflation.
- **With a traditional broker:** she has to find a broker that accepts Argentine clients, open an account, make an international transfer and wait days.
- **With xStocks:** she already has USDC in a wallet like Phantom. She goes to Jupiter, swaps USDC for xTSLA and within seconds has her Tesla exposure.

The identity check (KYC) is needed only by those who mint or redeem tokens directly with the issuer, not by those buying on the secondary market.

**With an IST:** Maria must first complete KYC with Securitize and get her wallet approved. Then she can buy only if her country is among those allowed.

## In short
| | Wrappers (xStocks) today | ISTs (Securitize) today |
|---|---|---|
| **Composability** | DeFi collateral, liquidity pools, permissionless | Only in markets with verified participants |
| **Liquidity** | CEX + DEX, 7 days a week | Few authorised venues |
| **Access** | A wallet and USDC are enough | KYC and an approved wallet |

This explains the sentence: Securitize already has **the rights**, and to win it must reach **this ease of use**, e.g. with broader permissioned DeFi markets and access through brokers.

**To check if you cite it in the call:** xStocks' integration as collateral on Kamino (I recall a 2025 announcement, but check it) and the $25 billion figure, which comes from earlier research dated June 2026.

**User** (2026-12-14 15:10 UTC):

I don't know, it feels like you're confusing me now. didn't we say that Securitize probably wouldn't compete with wrappers?

**Claude:**

You're right, I created the confusion with that last sentence. Let's put your thesis back in order.

## Your thesis, in four points
1. **Established players remain the main ones** (brokers, Computershare, DTC) and adopt the technology so as not to lose ground.
2. **The real battle is over the investor's experience**: instant settlement, cheaper loans, mobility of securities, voting.
3. **Securitize wins as "rails"** under established players, not by chasing the end client.
4. **Wrappers remain a niche** for a different audience: offshore crypto traders and open DeFi.

So yes: **Securitize doesn't compete directly with wrappers.** They serve different audiences:

| | Wrappers (xStocks, Ondo) | Securitize |
|---|---|---|
| Audience | Crypto traders, non-US investors, open DeFi | Investors going through brokers, transfer agents, institutions |
| How they get there | Wallet + USDC + DEX | Their own broker's app |
| What matters to them | Ease of use | Rights and reliability, with more speed |

## Where the confusion came from
In your draft the last paragraph said the format with *"more composability, liquidity and accessibility"* would win. I noticed that on those criteria wrappers win today, and to fix it I added the comparison ("that match… wrappers offer today"). But that brought wrappers back into a thesis that isn't about them. My mistake.

**The simplest fix is to drop the reference to wrappers entirely.** In your thesis ease of use doesn't come from open DeFi but **from brokers**: it's the NeoBroker example, where the client gets a loan on their shares in 5 minutes inside their usual app.

## The last sentence, corrected
> "In five years, then, the format that matters most will be real shares recorded on-chain, reached through the institutions investors already use: brokers, transfer agents and DTC [11]."

It's shorter, clear and consistent with the rest of the section.

**If they ask about wrappers in the call,** the answer is: *"They serve a different audience, crypto traders and offshore investors. They remain a niche, because rules limit their access to regulated channels and because most investors reach shares through a broker, not a wallet."*

Shall I put the polished section 3 with this last sentence into the draft?

**User** (2026-12-14 15:16 UTC):

this is more or less what the CEO said, except the CEO then sees that in the future markets could remove the traditional players, keeping only Securitize as transfer agent, correct?

**Claude:**

Almost, with two clarifications.

## What Domingo actually said
- The current system **won't be replaced entirely**, *"maybe over time, but over a very, very long period"*.
- Meanwhile **a new, parallel market** will emerge on blockchain rails, faster and cheaper, and *"over time"* the old one will migrate there.
- Investors can already take their shares out of DTC and register them in their own name **with the transfer agent**, which holds them on-chain.

**First clarification:** he doesn't explicitly say "remove the traditional players". But the implicit result of his view is that: if shares sit directly with the transfer agent, **DTC and the broker are no longer needed in the chain**.

**Second clarification:** in his model it isn't **only Securitize** that remains, it's **the transfer agent**. That can be Securitize, but also Computershare with Securitize's technology, or another on-chain transfer agent like Superstate. Securitize obviously hopes to be that one, or to supply its technology.

Other new players would probably remain too: wallet custodians, on-chain trading venues, lenders. The chain wouldn't shrink to just "company → Securitize → investor".

## Comparison with your view
On the **end point** you agree: in the long run the transfer-agent model wins and the chain gets shorter. You wrote it too: *"the transfer-agent model should win over time… but that will take longer than five years"*.

The difference is **the path**:

| | Domingo (2025) | You |
|---|---|---|
| **How you get there** | A new, parallel market grows and the old one migrates to it | Established players adopt Securitize's rails from the inside |
| **In the next 5 years** | The parallel market expands | Established players win, with Securitize under the hood |
| **Securitize's role** | Builder of the new market | Rails for brokers, Computershare and venues |
| **End point** | Short chain: transfer agent → investor | The same, but beyond 5 years |

**So your view doesn't contradict the CEO's; it's a more realistic version of it on timing.** You say the same destination is reached by going **through** established players, not **alongside** them. And Securitize's 2026 moves (Computershare, NYSE, Securitize Stocks via a broker) go in your direction.

In the call you can put it like this: *"I agree with Carlos Domingo on the destination; I think the path goes through the traditional players, which is what Securitize is already doing with Computershare and the NYSE."* It's a position that shows agreement with the company's vision and, at the same time, a thought of your own.

Have I added this comparison to the call notes? Not yet: if you like, I'll put it there, together with the updated section 3 in the draft.

**User** (2026-12-14 15:19 UTC):

ok, rewrite the memo then

- `[tool] Write`
- `[tool] Edit`
- `[tool] Bash`

**Claude:**

I rewrote the full memo in memo_part2_draft.md: **641 words**, i.e. 192 + 206 + 213 for the three sections.

---

# Tokenized public shares: what the investor actually owns

## 1. Three formats, three different things in the wallet

The ticker is the same; what the investor owns is not. The useful test is who keeps the legal record of ownership, and how many layers sit between the holder and the company.

**Custody-backed tokens** (xStocks, Ondo Global Markets). The holder owns a claim on an issuing vehicle, a tracker certificate (Backed) or a secured note (Ondo's BVI SPV), that holds the real shares with a custodian [1][2]. Price exposure and net dividends, but no vote. Only non-US investors can buy, yet once minted the token moves freely: DEXs, lending, 24/7 trading.

**Broker-platform shares** (Robinhood EU Stock Tokens, Securitize Stocks). The holder has a claim on the broker, as with any brokerage account. Rights depend on the broker: Robinhood's EU tokens are derivatives without votes [3]; Securitize Stocks pass on dividends and votes [4]. Open to the platform's clients only, and the token rarely leaves the platform.

**Transfer-agent shares** (Galaxy via Superstate, Securitize Issuer-Sponsored Tokens). The token is the share, recorded by the issuer's transfer agent, with full rights [5][6]. Only verified, allowlisted wallets can hold it. Even here, the transfer agent's master file, not the chain, is the final record [7].

## 2. Securitize's model: strengths that come with a price

Securitize bets on the transfer-agent format, and each of its strengths carries a matching weakness.

**A full regulated stack, but a permissioned one.** It is the only firm running a transfer agent, a broker-dealer, an ATS and an EU licence (CNMV) under one roof, so it can issue, record, trade and settle against stablecoins in one place [4]. The price: only verified, allowlisted wallets can hold its tokens, so they stay out of the open DeFi pools and crypto venues where custody-backed tokens find their liquidity.

**Real shares, but only if the issuer opts in.** Issuer-sponsored tokens (ISTs) carry full rights and fit where US rules are heading: the SEC's Innovation Exemption covers issuer-tokenized stock [9]. Partners such as Computershare and the NYSE bring distribution [6][8]. Yet every company must say yes, and Securitize's broad catalogue today, Securitize Stocks, is broker entitlements the issuers never sponsored [4]. One brand, two different things for the investor.

**An off-chain register that protects, and concentrates.** Because the transfer agent's record prevails, a stolen wallet does not mean lost title, and corporate actions run from a single book [7]. But the chain is not the final truth: holders depend on Securitize's systems, and the agent can cancel and reissue tokens.

## 3. My view: two battles, one set of rails

Established players are adopting what challenges them. Nasdaq moved to 23-hour trading on 6 December to meet global demand for round-the-clock trading, which crypto venues already offer [10]. But trading hours can be extended without tokens; instant settlement, collateral mobility and a direct shareholder register cannot.

That is where tokenized shares give investors a real choice. On-chain, the same share can settle instantly, back a loan at DeFi rates rather than a bank's margin rate, move or convert between venues in minutes, and make its holder a known, voting shareholder. A different user experience, not just a faster back office, will force banks and brokers to compete, and that is where the battle will be.

Securitize is well placed in both battles. In the back office, established players such as Computershare keep their clients while Securitize runs the settlement underneath, as fintechs now build on Aave and Morpho [13]; BUIDL and the Computershare deal show this already works [6][12]. In front of the investor, the transfer-agent model should win over time and remove intermediaries from the chain, but that will take longer than five years.

In five years, then, the format that matters most will be real shares recorded on-chain, reached through the institutions investors already use: brokers, transfer agents and DTC [11].

---

The 13 numbered sources are at the bottom of the file.

**What changed from the previous version:**
- **Section 3:** your "two battles" structure, with the last sentence without the reference to wrappers.
- **Section 2:** "24/7 venues" became "crypto venues", so it stays consistent with Nasdaq now being open 23 hours a day.
- **Call notes:** in call_notes_part2.md I added the comparison with Domingo, i.e. same destination but different path.

**To check before submitting:**
1. **Nasdaq's motive** ("to meet global demand…"): check in the 7 December release that Nasdaq really talks about global demand.
2. **Sources 12 and 13** (BUIDL launch, Coinbase on Morpho): they're marked "TO VERIFY" in the file.
3. **"The agent can cancel and reissue tokens"**: it needs a public source, because the one you have is an internal document. Otherwise remove the sentence.

**User** (2026-12-14 15:21 UTC):

do you think the last part is clear? or can we write it more clearly?

**Claude:**

It's understandable, but with some effort. There are three unclear points.

## What isn't clear today
1. **"Both battles": which are they?** The text never names them. The reader has to infer that the first is the back office and the second the investor's experience. Better to say it explicitly at the start.
2. **"In front of the investor"** is vague, and "remove intermediaries from the chain" doesn't say which intermediaries.
3. **The last sentence doesn't name a format.** The question asks *"which format will matter most"*, and "real shares recorded on-chain, reached through institutions" looks like a hybrid of formats 2 and 3. A reader could ask: "so which of the three?". Also, the paragraph before says the transfer-agent model wins *after* 5 years, and the last sentence doesn't explain how the two horizons fit together.

## A clearer proposal
> **3. My view: two battles, one set of rails**
>
> Tokenization is being fought on two fronts. The first is the back office, where established players adopt what challenges them: Nasdaq moved to 23-hour trading on 6 December to meet global demand that crypto venues already serve [10], and DTC is tokenizing positions without changing who owns them [11]. But trading hours can be extended without tokens; instant settlement, collateral mobility and a direct shareholder register cannot.
>
> The second front is the investor's experience, and that is where the real battle is. On-chain, the same share can settle instantly, back a loan at DeFi rates rather than a bank's margin rate, move between venues in minutes, and make its holder a known, voting shareholder. That choice is what will force banks and brokers to compete.
>
> Securitize can win on both fronts. In the back office, it is the rails underneath: Computershare keeps its clients while Securitize runs the settlement, as fintechs now build on Aave and Morpho [13]; BUIDL and the Computershare deal show this already works [6][12]. On the investor's side, the transfer-agent model should win over time and take DTC and brokers out of the chain, but not within five years.
>
> So, in five years, the format that matters most will be transfer-agent shares: issued on-chain, but still bought and held through the brokers investors already use.

## What changes
- **The two battles are named from the start:** "the back office" and "the investor's experience". Each paragraph says which one it's about.
- **DTC comes back as an example of the first battle:** it makes "back office" concrete, next to Nasdaq.
- **"Intermediaries" becomes "DTC and brokers":** the reader knows exactly who leaves the chain.
- **The last sentence names the format:** *transfer-agent shares*, i.e. format 3 from section 1. It also explains how the two horizons combine: within 5 years shares are already on-chain with the transfer agent but still bought through the broker; beyond 5 years the broker can leave the chain.

The length is about the same (~220 words). Do you like it? If so, I'll replace it in the draft.

**User** (2026-12-15 12:30 UTC):

What does this mean: "Even here, the transfer agent's master file, not the chain, is the final record [7]." / "But the chain is not the final truth: holders depend on Securitize's systems, and the agent can cancel and reissue tokens."

remove this part, it adds no value: "as fintechs now build on Aave and Morpho [13]; BUIDL and the Computershare deal show this already works [6][12]"

- `[tool] Bash`
- `[tool] Edit` ×2
- `[tool] Bash`

**Claude:**

## What the two sentences mean
They say the same thing: **even when the token is "the real share", the legal record of reference isn't the blockchain but the transfer agent's database.**

**1. "Even here, the transfer agent's master file, not the chain, is the final record."**
- The **master file** is the official shareholder register kept by the transfer agent (the "master securityholder file").
- The blockchain shows who holds the tokens, but if blockchain and register don't match, **the register wins**.
- "Even here" means that even in the strongest of the three formats the chain isn't the final reference.

**2. "But the chain is not the final truth: holders depend on Securitize's systems, and the agent can cancel and reissue tokens."**
- It's the **downside** of the same thing. If the reference is Securitize's database, an operational error there can override what your wallet shows.
- **"Cancel and reissue"**: the transfer agent can void a token and create a new one. Useful if your wallet is stolen, because you recover the shares, but it also means a central party has this power.

In section 2 the two sentences go together. First the advantage: *"a stolen wallet does not mean lost title"*. Then the disadvantage: you depend on Securitize.

## Change made
I removed *"as fintechs now build on Aave and Morpho [13]; BUIDL and the Computershare deal show this already works [6][12]"*. I also put in the clearer version of section 3, with the two battles named and the format explicit in the last sentence. Sources 12 and 13 were no longer needed and I removed them, so there's nothing left to verify on BUIDL and Morpho.

> Securitize can win on both fronts. In the back office, it is the rails underneath: Computershare keeps its clients while Securitize runs the settlement [6]. On the investor's side, the transfer-agent model should win over time and take DTC and brokers out of the chain, but not within five years.

Section 3 is now 201 words and the **memo is 629**, in memo_part2_draft.md.

## One thing to know
Memory shows that in another session you worked on **Part 2A**, the dashboard on xStocks on Solana with data from a Helius node. The `securitize-2a/` folder already contains a README, data, results and a PDF of the AI log for 2A. The brief asks you to choose **only one** option for Part 2, so you need to decide which to submit. If you choose the memo, the Part 2 AI log must be rewritten for 2B. If you choose the dashboard, the memo is still useful to prepare for the call.

**User** (2026-12-15 12:34 UTC):

since we don't have the reference documents to say that token holders depend on Securitize's systems and not the blockchain, let's remove it

- `[tool] Edit`
- `[tool] Bash`

**Claude:**

Done: I removed the sentence *"But the chain is not the final truth: holders depend on Securitize's systems, and the agent can cancel and reissue tokens."* I also changed the paragraph title from "protects, and concentrates" to **"protects the holder"**, because the "concentrates" part is gone. The memo is now **608 words**.

> **An off-chain register that protects the holder.** Because the transfer agent's record prevails, a stolen wallet does not mean lost title, and corporate actions run from a single book [7].

**Two problems remain:**

1. **The stolen-wallet sentence has the same source problem.** "A stolen wallet does not mean lost title" also comes from non-public documents, not a public source. Source [7], Davis Polk, supports only that the transfer agent's register is the reference, not the theft part. To be consistent it should go too, or be rephrased: "*Because the transfer agent's record prevails, ownership does not depend on the wallet alone*".

2. **Section 2 has lost balance.** It opens by saying *"each of its strengths carries a matching weakness"*, but the third pair now has only the advantage. The rubric asks for *"a balanced view of Securitize"*. It can be fixed by replacing the third pair with a documented weakness. The best candidate is **dependence on regulation**, which has public sources: the Innovation Exemption is conditional and temporary, lasting 5 years [9], and Securitize has bet everything on the US regulated path. For example:

> **A regulated path, on temporary rules.** Securitize's model is built for regulated venues, but the Innovation Exemption that opens them is conditional and lasts five years [9]. A change at the SEC would hit a fully regulated player harder than offshore wrappers.

It's about the same number of words as the current paragraph, and the memo would stay around 610.

**User** (2026-12-15 12:38 UTC):

ok, apply these changes

- `[tool] Edit`
- `[tool] Bash`

**Claude:**

I applied the two changes to section 2 of memo_part2_draft.md. I merged them into a single pair, so the section keeps the "advantage + mirrored weakness" structure it opens with.

> **An official register, on temporary rules.** Because the transfer agent's record prevails, ownership does not depend on the wallet alone, and corporate actions run from a single book [7]. But the on-chain venues for these shares rest on the Innovation Exemption, which is conditional and lasts five years [9]: a change at the SEC would hit a fully regulated player harder than offshore wrappers.

**What changed:**
- The stolen-wallet sentence became *"ownership does not depend on the wallet alone"*. It is supported by source [7], because the transfer agent's register is the reference, and no longer needs non-public documents.
- The weakness is now **dependence on regulation**, with a public source [9].
- Section 2 again has three complete pairs, so the "balanced view" the rubric asks for is intact.

The memo is **642 words**, a bit over ~600. If it doesn't fit on one page when laid out, the easiest place to shorten is section 1.

**User** (2026-12-15 13:05 UTC):

in my opinion the third paragraph should be more along this line:
In the long run Securitize will win on the back-office side (taking over from DTC) only if it manages to add value and build, for the tokenized side, a DeFi ecosystem that is simpler and more useful for the end investor than the traditional systems that exist. so over 5 years Securitize must work a lot with the DeFi ecosystem and with Computershare, so as to gradually make users aware of the on-chain world, and do it so well that in the long run people want more ISTs

- `[tool] Edit`
- `[tool] Bash`
- `[tool] Edit`

**Claude:**

I rewrote the third paragraph of section 3 along your line, in memo_part2_draft.md:

> Securitize can win both fronts, but the order matters. Over the next five years it should work with Computershare to bring issuers' shares on-chain [6], and with DeFi protocols to make those shares useful: borrowing, collateral and settlement that are simpler and cheaper than what a bank offers. If investors come to prefer that experience, demand will shift to ISTs on its own, and in the long run the transfer-agent model can take over the role DTC plays today.

**How I translated your ideas:**
- **"Taking over from DTC"** became *"take over the role DTC plays today"*: DTC's role, not DTC as a company. More precise and less aggressive.
- **"Make users aware of the on-chain world"** became *"make those shares useful"*: people don't become aware through education, but because the product is more useful. That's your criterion (cost and speed).
- **"People want more ISTs"** became *"demand will shift to ISTs on its own"*: demand comes from investors, not pushed by Securitize.
- **"But the order matters"**: first the investor experience, then the back office. That's the sequence of your reasoning.

**A question they'll ask in the call:** ISTs are permissioned, so they can't enter open DeFi protocols. The answer is that Securitize must work with DeFi protocols **with verified access**: markets where only approved wallets take part, but with the same lending and collateral logic. I recall Aave launched one for tokenized assets (Horizon), but check it before citing it.

**Length:** the memo rose to about **670 words**, above the ~600 requested. To get back down I'd cut mainly section 1, which describes the formats at more length than needed.

**User** (2026-12-15 13:26 UTC):

The first part doesn't convince me, I don't think 24/7 trading is back office.
the final part: considering regulation still plays in Securitize's favor and that Securitize team has done an incredible job in developing the defi ecosystem in five years the request for tokenzed assets will grow and start challenging the traditional system.

On a side note, how do you think we could use the xStocks data we calculated in section 2A?

- `[tool] Bash`
- `[tool] Edit` ×3
- `[tool] Bash`

**Claude:**

You're right, 23/5 trading isn't back office. I rewrote section 3 in memo_part2_draft.md and dropped the "two fronts" structure:

> **3. My view: the battle is the investor's experience**
>
> Established players are copying what they can. Nasdaq moved to 23-hour trading on 6 December, closing much of the gap with crypto venues that never close [10], and DTC is tokenizing positions without changing who owns them [11]. But trading hours can be extended without tokens; instant settlement, collateral mobility and a direct shareholder register cannot.
>
> That is where the real battle is: the investor's experience. On-chain, the same share can settle instantly, back a loan at DeFi rates rather than a bank's margin rate, move between venues in minutes, and make its holder a known, voting shareholder. That choice is what will force banks and brokers to compete.
>
> Securitize can win it, but the order matters. Over the next five years it should work with Computershare to bring issuers' shares on-chain [6], and with DeFi protocols to make those shares useful: borrowing, collateral and settlement that are simpler and cheaper than what a bank offers. If investors come to prefer that experience, demand will shift to ISTs on its own, and in the long run the transfer-agent model can take over the role DTC plays today.
>
> Regulation still favours issuer-sponsored shares [9], and Securitize is already linking its tokens to DeFi, as with Neuberger's HINC fund on Loopscale [4]. If it keeps building, in five years demand for tokenized shares will grow enough to start challenging the traditional system. The format that matters most will be transfer-agent shares: issued on-chain, still mostly bought through brokers, but increasingly used where banks cannot follow.

**On your ending:**
- I kept your idea: regulation favours Securitize, the DeFi ecosystem grows and demand starts to challenge the traditional system.
- I replaced *"the Securitize team has done an incredible job"* with a **fact**: Neuberger's HINC fund integrated with Loopscale on Solana, which is in Securitize's Q3 release [4]. In an application *to* Securitize a compliment without proof sounds sycophantic, while a concrete example shows the same thing more credibly.
- I added a final sentence that explicitly answers the question ("which format will matter most"), because the rubric asks for it.

**The problem:** the memo rose to **694 words**, well above ~600. It needs cutting.

## How to use the 2A xStocks data
They're very useful, because they're **your own data, taken directly from the blockchain**. No other candidate will have them. And they support exactly your thesis, i.e. that the DeFi ecosystem still has to be built. From the 14 December 2026 snapshot on Solana:
- **42.9%** of the ~$864m of xStocks **has never left the issuer's wallet**;
- only **4.8%** of value sits in **DeFi lending** protocols;
- no DEX pool is among the top 25 holders;
- only **1.7%** of DEX volume is "organic" according to Jupiter, the rest is mostly bots.

**What they show:** even wrappers, which in theory have maximum composability, are **barely used in DeFi** today. The promise in paragraph 2 ("back a loan at DeFi rates…") exists, but nobody is using it yet. The value isn't in the wrapper itself but in a useful ecosystem, which is what you say Securitize must build.

**Proposal:** one sentence in section 3, at the end of paragraph 2:

> "Today that promise is mostly unused: of $864M of xStocks on Solana, 43% has never left the issuer's wallet and under 5% sits in DeFi lending [12]."

With source [12]: *"Author's analysis, Solana node data, snapshot 14 Dec 2026"* and the link to the repository or dashboard.

To get back to ~600 words with this sentence, I'd cut:
- **section 1**, shortening the format descriptions;
- in section 3, the sentence *"If investors come to prefer that experience…"*, which the final paragraph partly repeats.

**A caveat:** if you submit 2B, 2A must not be submitted as a second option. Using one of its figures as a source is fine, as long as it's cited as your own analysis.

**User** (2026-12-15 13:36 UTC):

let's rewrite the third part. this has to be the structure:

**Claude:**

The message stopped after "this has to be the structure:", and the structure didn't arrive. Can you paste

**User** (2026-12-15 13:57 UTC):

I think the real battle for tokenized stocks is on it's composability and user experience. We've already seen that Established players are embracing what challenges them, Nasdaq for example  moved to 23-hour trading on 6 December, closing much of the gap with crypto venues.
On the otherside defi should do the same and be able to offer a user experience as  closer as the ones they have with they banks or brokers and go beyond with better rates for borrowing and easier transfer of titles.

If In five years Regulation still favours issuer-sponsored and Securitize has expanded the defi ecosystem for its tokens, in five years demand for tokenized shares will grow enough to start challenging the traditional system.

- `[tool] Bash`

**Claude:**

I rewrote section 3 following your structure and fixing the English, in memo_part2_draft.md:

> **3. My view: the battle is composability and user experience**
>
> I think the real battle for tokenized stocks will be fought on composability and user experience. Established players are already embracing what challenges them: Nasdaq moved to 23-hour trading on 6 December, closing much of the gap with crypto venues [10].
>
> DeFi has to do the same from the other side. It must offer an experience as simple as the one investors have with their bank or broker, and then go beyond it, with cheaper borrowing against shares and easier, faster transfers.
>
> If regulation keeps favouring issuer-sponsored shares [9] and Securitize expands the DeFi ecosystem around its tokens, as it has started to do with Neuberger's HINC fund on Loopscale [4], demand for tokenized shares will grow enough in five years to start challenging the traditional system. The format that matters most will then be the transfer-agent one: real shares, issued on-chain.

**What I changed from your text:**
- **English:** "it's" became "its", and "as closer as" became "as simple as". "On the other side, DeFi should do the same" became *"DeFi has to do the same from the other side"*, which strengthens the parallel: traditional players move towards crypto, DeFi must move towards banks' UX.
- **The double "in five years"** in the last paragraph is reduced to one.
- **I added the HINC on Loopscale example [4]** as proof that Securitize is already building the DeFi ecosystem, with no need for compliments.
- **I added the last sentence**, *"The format that matters most will then be the transfer-agent one"*. The brief explicitly asks which format will matter most, and without this sentence the view didn't say.
- **I removed the DTC source** [11], which is no longer cited.

The memo is now **584 words**, within the ~600 limit. There's also room to add the 2A xStocks figure, a sentence of about 30 words, at the end of the second paragraph:

> "Today that gap is wide: of $864M of xStocks on Solana, 43% has never left the issuer's wallet and under 5% sits in DeFi lending [11]."

With source [11]: *"Author's analysis, Solana node data, snapshot 14 Dec 2026"*.

**User** (2026-12-15 14:04 UTC):

demand for tokenized shares will grow enough in five years to start challenging the traditional system and collaborations like the one with Computershares can widen

- `[tool] Edit`
- `[tool] Bash`

**Claude:**

I added the sentence with source [6], the Computershare–Securitize agreement. The last paragraph now reads:

> If regulation keeps favouring issuer-sponsored shares [9] and Securitize expands the DeFi ecosystem around its tokens, as it has started to do with Neuberger's HINC fund on Loopscale [4], demand for tokenized shares will grow enough in five years to start challenging the traditional system, and partnerships like the one with Computershare can widen [6]. The format that matters most will then be the transfer-agent one: real shares, issued on-chain.

"Collaborations" became **"partnerships"**, the more common English term for agreements between companies. The memo is **594 words**, in memo_part2_draft.md.

**A small note on meaning:** "can widen" is correct, but leaves *how* open. If you want to be more precise, two alternatives:
- *"…and partnerships like the one with Computershare can extend to more transfer agents and brokers"* (more players);
- *"…and partnerships like the one with Computershare can bring more issuers on-chain"* (more companies).

The second links better to the limit cited in section 2, i.e. that every company must say yes.

**User** (2026-12-15 14:06 UTC):

if the second, doesn't that go against Computershare?

**Claude:**

No, quite the opposite: it works in Computershare's favour.

**Why.** In the real agreement (April 2026) companies **remain Computershare clients**. Computershare offers them an extra option, issuing their shares also as ISTs, and Securitize provides the technology. When "more issuers go on-chain" through this partnership:
- **the company** stays with Computershare as transfer agent;
- **Computershare** sells a new service to its own clients and earns from it;
- **Securitize** is paid as technology provider.

**It would go against Computershare** only if companies **left** Computershare to use Securitize directly as transfer agent. But the sentence talks about partnership: the scenario is growth *together*, not overtaking.

**To avoid any ambiguity** you can say explicitly that they are *Computershare's* issuers:

> "…and partnerships like the one with Computershare can bring more of its issuers on-chain [6]."

"Its issuers" means Computershare's. The reader immediately understands it's shared growth, consistent with your thesis: Securitize wins by working with traditional players, not against them.

Shall I put this version in place of "can widen"?

**User** (2026-12-15 14:07 UTC):

yes, put this version in. so, based on what you said, today Computershare offers the tokenized version but only if the company wants it. is that correct?

- `[tool] Edit`

**Claude:**

Done, the memo now has *"…and partnerships like the one with Computershare can bring more of its issuers on-chain [6]."*

Yes, that's correct: **it's an option the company chooses (opt-in), not something Computershare imposes.** Sources on the April 2026 agreement say Computershare's client companies *can choose* to issue their shares also in tokenized form (Issuer-Sponsored Tokens), **alongside** traditional shares.

In practice there are two levels of choice:
1. **The company decides** whether to switch on the tokenized version. Without its yes, the IST doesn't exist. That's the limit you cite in section 2: *"every company must say yes"*.
2. **Once switched on, the shareholder decides** whether to keep shares in traditional or tokenized form. The two forms coexist, as with Galaxy (GLXY), where shareholders can choose to tokenize their shares.

The second point, that with Computershare too it's the individual shareholder who chooses the form, is consistent with "alongside traditional shares" and with the Galaxy case. But I haven't verified it in the full text of the agreement: if they ask in the call, present it as "according to the announcements".

**Why it matters for your thesis:** it explains well why growth is gradual. Two "yeses" are needed in sequence, first the company's and then the investor's, and the second comes only if the on-chain experience is really better. That's exactly the heart of your section 3.

**User** (2026-12-15 14:11 UTC):

remove this: "The format that matters most will then be the transfer-agent one: real shares, issued on-chain."
Next to "It must offer an experience as simple as the one investors have with their bank or broker", put in brackets the data we found in section 2A

and then lay it out

- `[tool] Bash` ×3
- `[tool] Read`
- `[tool] Bash`

**Claude:**

The PDF fits on one page. I'll fix one detail: double citations like [1][2] came out as "12"; now they become "1,2". Then I'll regenerate the file.

- `[tool] Bash`
- `[tool] Read`
- `[tool] SendUserFile`

**Claude:**

The memo is laid out: Memo_Part2B_Federica_Migliaro.pdf fits on **one A4 page**, with 610 words and 11 sources in two columns at the bottom. I checked the preview: all the text fits, double citations read as "1,2" and there's a small free margin at the bottom.

**Changes made:**
- Removed the final sentence *"The format that matters most will then be the transfer-agent one…"*.
- Added in section 3, in brackets, the 2A figure: *"(today it does not: of the $864M of xStocks on Solana, 43% has never left the issuer's wallet and under 5% sits in DeFi lending [11])"*.
- Added source 11: *"Author's analysis of Solana node data (Helius RPC): xStocks holders and supply, snapshot 14 Dec 2026, slot 481,511,569"*.

**Three things to check before submitting:**
1. **Without the final sentence, the memo no longer explicitly names "which format will matter most"**, which is the brief's question. The answer can be inferred ("demand for tokenized shares… issuer-sponsored shares"), but an evaluator might look for it in writing. If you like, half a sentence is enough.
2. **Source 11:** it would help to add the link to the 2A repository or dashboard, so readers can verify the figure. It fits the rubric, which rewards traceable data.
3. **Nasdaq's motive** ("closing much of the gap with crypto venues"): it's your reading, not a motive stated by Nasdaq. Fine as an opinion, but in the call be ready to say it's an interpretation.

The PDF is regenerated from memo_part2_draft.md, so if you change the text I'll update it in a moment.

**User** (2026-12-15 14:13 UTC):

yes, do the log

- `[tool] Bash`
- `[tool] Write`
- `[tool] Bash` ×2
- `[tool] Read`

**Claude:**

The log is ready and fits on one page. I'll send it and flag the two points to complete.

- `[tool] SendUserFile`

**Claude:**

The log is ready: Working_with_AI_Part2B.pdf, one A4 page, with editable text in WORKING_WITH_AI_Part2B.md. I followed the same structure and tone as the Part 1 and 2A logs, so the three documents are consistent.

**What it contains:**
- **Context given to the AI:** the brief, your earlier research on tokenization in two versions, primary sources (Securitize's 8-K, SEC, Computershare, ICE, CEO interview), your 2A data and the "step by step" method.
- **Where the AI got it wrong and how you noticed**, the section they read most closely. 6 points, all of which really happened in this session:
  1. 24/7 trading presented as a unique advantage, until you cited Nasdaq 23/5;
  2. 23/5 trading filed under "back office";
  3. the last sentence contradicting your thesis on wrappers;
  4. claims taken from non-public documents, without a public source;
  5. predictions presented as facts (regulation, small caps);
  6. the view too negative on Securitize.
- **What you decided:** option B, the thesis, what to leave out, the use of your on-chain data.
- **Time and what you'd do differently.**

**To complete:**
1. **Hours:** I left "About [X] hours", because I don't know how much time you really spent. In 2A you wrote the hours derived from the transcripts: here the session runs from 13 to 15 December.
2. **The transcript link** is marked "TO ADD". I used the same path as the other parts (`ai-log/en/part2b-industry-memo.md` in your GitHub repository). It needs to be exported, translated into English and uploaded like the others.

**One thing to review:** point 6 mixes two things. The first half is an AI error (the view too negative). The second is the AI correcting you: your "incredible job" replaced with a fact. It's honest and shows you accepted a correction, but if you prefer the section to contain only AI errors, the second half can move to "What I decided myself".

**A note on the memo:** in source 11 it's worth adding the link to the 2A repository (`github.com/Fedexyz/Securitize-exercise-`), so the xStocks figure is verifiable. Tell me if I should add it and regenerate the PDF.

**User** (2026-12-15 14:18 UTC):

remove this: "Pick between 2A and 2B before starting, instead of working on both." and put 3 for the hours
then export this session's transcript for the log link

- `[tool] Bash`
- `[tool] ToolSearch`
- `[tool] export_transcript`
