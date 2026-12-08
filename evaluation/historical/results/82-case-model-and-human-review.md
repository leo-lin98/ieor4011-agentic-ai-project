# Your 82 historical reviews and the model results

Your initial decisions are from commit `398e6e7`, the snapshot used for the test. You may have made later changes in the review page; those are not reflected here. Every listed Polymarket candidate was tested separately as a one-to-one, same-side pair.

**How to read:** The model proposes a tier (Equivalent, Minor, Material or Blocking); code checks and policy can produce a stricter final tier and decision (eligible, eligible_capped, hold or excluded). Missing Kalshi product terms imposed a Material floor; the unset cap prevents final capped decisions. “Hold” means unresolved, not rejected. The model received saved later-captured rules and an international-venue adaptation. Its statements and probability assumptions are suggestions, not verified facts.

For cases with multiple candidates, the result for each candidate appears below; a whole case has no qualifying one-to-one match among the selected candidates only if every candidate is excluded. Failed reviews cannot establish exclusion.

## Case index

| # | Kalshi contract ID | Your initial decision | Candidate count |
|---:|---|---|---:|
| 1 | [KX1SONGJUSTINBIEBER-DEC2726](#01-kx1songjustinbieber-dec2726) | rejected | 1 |
| 2 | [KXAFDPERCENT-25-17.45](#02-kxafdpercent-25-1745) | capped | 1 |
| 3 | [KXAIRDROPHYPE-26JAN01](#03-kxairdrophype-26jan01) | rejected | 1 |
| 4 | [KXAIRDROPMEGA-26FEB01](#04-kxairdropmega-26feb01) | rejected | 3 |
| 5 | [KXALLVOTETG-25](#05-kxallvotetg-25) | capped | 1 |
| 6 | [KXARGENTINAPARTY-LLA](#06-kxargentinaparty-lla) | rejected | 1 |
| 7 | [KXBOLIVIARUNOFF-25-SMED](#07-kxboliviarunoff-25-smed) | capped | 1 |
| 8 | [KXBOLIVIASENATE-25-LIBRE](#08-kxboliviasenate-25-libre) | capped | 1 |
| 9 | [KXEOCOUNTDAY1-25JAN20-16](#09-kxeocountday1-25jan20-16) | rejected | 2 |
| 10 | [KXWL-25-CHLOE](#10-kxwl-25-chloe) | rejected | 1 |
| 11 | [KXAIRDROPPUMPFUN-25DEC01](#11-kxairdroppumpfun-25dec01) | rejected | 6 |
| 12 | [KXAOCENDORSE-25-JJON](#12-kxaocendorse-25-jjon) | rejected | 5 |
| 13 | [KXBOLIVIAFIRSTROUND-25-JQUI](#13-kxboliviafirstround-25-jqui) | capped | 1 |
| 14 | [KXBTCMAX100INAUG-25-JAN19-99999.99](#14-kxbtcmax100inaug-25-jan19-9999999) | capped | 1 |
| 15 | [KXBTCMAX150-25-DEC31-149999.99](#15-kxbtcmax150-25-dec31-14999999) | capped | 1 |
| 16 | [KXBTCMENTIONVANCE-25MAY28-HAR](#16-kxbtcmentionvance-25may28-har) | rejected | 19 |
| 17 | [KXCABOUT-29-SB](#17-kxcabout-29-sb) | rejected | 1 |
| 18 | [KXCANADAPM-45-BQ](#18-kxcanadapm-45-bq) | rejected | 5 |
| 19 | [KXCANCONSEATS-25-109.5](#19-kxcanconseats-25-1095) | capped | 1 |
| 20 | [KXCANCONSEATS-25-144.5](#20-kxcanconseats-25-1445) | capped | 1 |
| 21 | [KXCANCONSEATS-25-154.5](#21-kxcanconseats-25-1545) | capped | 1 |
| 22 | [KXCANGREENSEATS-25-0.0](#22-kxcangreenseats-25-00) | capped | 1 |
| 23 | [KXAOCENDORSE-25-BLAN](#23-kxaocendorse-25-blan) | rejected | 1 |
| 24 | [KXCABOUT-29-TG](#24-kxcabout-29-tg) | rejected | 1 |
| 25 | [KXCANADAPM-45-L](#25-kxcanadapm-45-l) | rejected | 5 |
| 26 | [KXCANLIBSEATS-25-109.5](#26-kxcanlibseats-25-1095) | capped | 1 |
| 27 | [KXCANADAPM-45-P](#27-kxcanadapm-45-p) | rejected | 5 |
| 28 | [KXCANLIBSEATS-25-210](#28-kxcanlibseats-25-210) | capped | 1 |
| 29 | [KXCANNDPSEATS-25-12.5](#29-kxcanndpseats-25-125) | capped | 1 |
| 30 | [KXNYCMAYOR2ND-25-ZMAM](#30-kxnycmayor2nd-25-zmam) | match | 1 |
| 31 | [KXNEXTDEF-29-SFEI](#31-kxnextdef-29-sfei) | rejected | 12 |
| 32 | [KXNEWPOPE-70-PPAR](#32-kxnewpope-70-ppar) | rejected | 1 |
| 33 | [KXNEWPOPE-70-MZUP](#33-kxnewpope-70-mzup) | rejected | 26 |
| 34 | [KXMCPOKEMONLEGENDSZA-64](#34-kxmcpokemonlegendsza-64) | rejected | 5 |
| 35 | [KXMCPOKEMONLEGENDSZA-89](#35-kxmcpokemonlegendsza-89) | capped | 1 |
| 36 | [KXMCPOKEMONLEGENDSZA-94](#36-kxmcpokemonlegendsza-94) | capped | 1 |
| 37 | [KXINAUG-25-CS](#37-kxinaug-25-cs) | rejected | 31 |
| 38 | [KXINAUG-25-EM](#38-kxinaug-25-em) | match | 1 |
| 39 | [KXINAUG-25-MO](#39-kxinaug-25-mo) | match | 1 |
| 40 | [KXINAUG-25-XJ](#40-kxinaug-25-xj) | match | 1 |
| 41 | [KXCRITICSFOREIGN-25-EP](#41-kxcriticsforeign-25-ep) | capped | 1 |
| 42 | [KXCRITICSFOREIGN-25-F](#42-kxcriticsforeign-25-f) | capped | 1 |
| 43 | [KXCRITICSFOREIGN-25-GT](#43-kxcriticsforeign-25-gt) | rejected | 6 |
| 44 | [KXEOCOUNTDAY1B-25JAN20-32.0](#44-kxeocountday1b-25jan20-320) | rejected | 4 |
| 45 | [KXEOCOUNTDAY1B-25JAN20-37.0](#45-kxeocountday1b-25jan20-370) | rejected | 4 |
| 46 | [KXEOCOUNTDAY1B-25JAN20-47.0](#46-kxeocountday1b-25jan20-470) | rejected | 4 |
| 47 | [KXEOCOUNTDAY2-25JAN21-3.0](#47-kxeocountday2-25jan21-30) | rejected | 5 |
| 48 | [KXEOCOUNTDAY3-25JAN22-4.0](#48-kxeocountday3-25jan22-40) | rejected | 5 |
| 49 | [KXESPYTENNIS-25-TIE](#49-kxespytennis-25-tie) | rejected | 4 |
| 50 | [KXESPYSOCCER-25-LAM](#50-kxespysoccer-25-lam) | capped | 1 |
| 51 | [KXEUROVISION-25-AZE](#51-kxeurovision-25-aze) | capped | 1 |
| 52 | [KXEUROVISION-25-FRA](#52-kxeurovision-25-fra) | capped | 1 |
| 53 | [KXEUROVISION-25-GRE](#53-kxeurovision-25-gre) | capped | 1 |
| 54 | [KXEUROVISION-25-MAL](#54-kxeurovision-25-mal) | capped | 1 |
| 55 | [KXEUROVISION-25-NOR](#55-kxeurovision-25-nor) | capped | 1 |
| 56 | [KXEUROVISION-25-SLO](#56-kxeurovision-25-slo) | capped | 1 |
| 57 | [KXEUROVISION-25-SWE](#57-kxeurovision-25-swe) | capped | 1 |
| 58 | [KXEUROVISIONJURY-25-ICE](#58-kxeurovisionjury-25-ice) | rejected | 15 |
| 59 | [KXCANNDPSEATS-25-23.0](#59-kxcanndpseats-25-230) | capped | 1 |
| 60 | [KXCANNDPSEATS-25-28.0](#60-kxcanndpseats-25-280) | capped | 1 |
| 61 | [KXCHOPSTICKS-25](#61-kxchopsticks-25) | capped | 1 |
| 62 | [KXNEWROLEX-26JAN-JDOR](#62-kxnewrolex-26jan-jdor) | capped | 1 |
| 63 | [KXNEWROLEX-26JAN-NBIE](#63-kxnewrolex-26jan-nbie) | capped | 1 |
| 64 | [KXNEWROLEX-26JAN-SSAN](#64-kxnewrolex-26jan-ssan) | capped | 1 |
| 65 | [KXSUPERBOWLHEADLINE-26-CHA](#65-kxsuperbowlheadline-26-cha) | rejected | 1 |
| 66 | [KXSUPERBOWLHEADLINE-26-HAR](#66-kxsuperbowlheadline-26-har) | rejected | 1 |
| 67 | [KXTOPALBUMRECORDTLOASG-TLOASG-1](#67-kxtopalbumrecordtloasg-tloasg-1) | rejected | 21 |
| 68 | [KXTOPALBUMRECORDTLOASG-TLOASG-4](#68-kxtopalbumrecordtloasg-tloasg-4) | rejected | 21 |
| 69 | [KXTOPALBUMRECORDTLOASG-TLOASG-7](#69-kxtopalbumrecordtloasg-tloasg-7) | rejected | 21 |
| 70 | [KXOSCARINTLFILM-25-TSOTSF](#70-kxoscarintlfilm-25-tsotsf) | capped | 1 |
| 71 | [KXOSCARNOMBCASTING-26-ROB](#71-kxoscarnombcasting-26-rob) | capped | 1 |
| 72 | [KXVOTEPERCENTCUOMO-25NOV04-27](#72-kxvotepercentcuomo-25nov04-27) | match | 1 |
| 73 | [KXVOTEPERCENTPIRATES-25OCT04](#73-kxvotepercentpirates-25oct04) | capped | 1 |
| 74 | [KXRTSMURFS-30](#74-kxrtsmurfs-30) | rejected | 6 |
| 75 | [KXRTSUPERMAN-80](#75-kxrtsuperman-80) | rejected | 6 |
| 76 | [KXMCMETALGEARSOLIDDELTASNAKEEATER-69](#76-kxmcmetalgearsoliddeltasnakeeater-69) | rejected | 5 |
| 77 | [KXMCMETALGEARSOLIDDELTASNAKEEATER-89](#77-kxmcmetalgearsoliddeltasnakeeater-89) | capped | 1 |
| 78 | [KXFEDCHAIRNOM-29-DMAL](#78-kxfedchairnom-29-dmal) | capped | 1 |
| 79 | [KXFEDCHAIRNOM-29-LK](#79-kxfedchairnom-29-lk) | capped | 1 |
| 80 | [KXFEDCHAIRNOM-29-PJEF](#80-kxfedchairnom-29-pjef) | capped | 1 |
| 81 | [KXFEDCHAIRNOM-29-SBES](#81-kxfedchairnom-29-sbes) | capped | 1 |
| 82 | [KXGABBARDCOUNT-25-B53](#82-kxgabbardcount-25-b53) | capped | 1 |

## 01. KX1SONGJUSTINBIEBER-DEC2726

**Kalshi market:** Will Justin Bieber have a #1 hit by Dec 27, 2026?

**Your initial decision:** rejected.

**Your initial reason:** 4 day difference means the song could hit the #1 spot in these 4 days while the contract on Kalshi already experied

### Polymarket 588007 — Will a Justin Bieber song reach #1 this year?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The two YES outcomes cover materially different periods: Kalshi includes a qualifying chart by the issue for the week of Dec 27, 2026, whereas Polymarket only covers September 4 through December 31, 2025. A #1 hit in 2026 can therefore pay Kalshi YES and Polymarket NO, so the same-direction YES/NO hedge does not reliably return exactly $1. The supplied outcome-verification record says “identical,” but its timing, operator, strike, units, and side-mapping checks are unverified; the pair_findings independently flag missing Kalshi terms and outcome verification as Material. The early-close clause is trading metadata, not a settlement cutoff.

**Model review 2 — proposed tier: Blocking.**

The outcome windows are materially different: Kalshi covers the Billboard issue for the week of Dec 27, 2026, while Polymarket covers only September 4 through December 31, 2025. A Bieber #1 outside Polymarket's window can therefore make the selected YES outcomes differ, so the same-direction YES/NO hedge can pay more or less than $1. The supplied outcome_verification independently reports the pair as identical but leaves operator, strike, units, timing, and side mapping unverified; pair_findings separately flags missing Kalshi terms and outcome verification as Material. Those checks do not establish equivalence. The Kalshi early-close clause is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard, Billboard.com is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A Justin Bieber song reaches #1 on the Billboard Hot 100 during 2026, after the Polymarket window has ended and by the Kalshi chart issue for the week of Dec 27, 2026. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Justin Bieber song reaches #1 in the Billboard issue for the week of Dec 27, 2026, but no Justin Bieber song reaches #1 during Polymarket's September 4–December 31, 2025 window. A divergence in the normal course of the event.


## 02. KXAFDPERCENT-25-17.45

**Kalshi market:** What share of the vote will the AfD get in the German election?

**Your initial decision:** capped.

**Your initial reason:** While there is a slight gap between 19.9 and 20, the source for Kalshi seems to report the results in 0.1 increments

### Polymarket 515897 — Will the AfD win 15-20% of the vote in the German election?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The YES buckets are not demonstrably equivalent: Kalshi states 15% to 19.9% without specifying endpoint inclusivity, while Polymarket explicitly covers 15% inclusive to 20% exclusive. For a reported share strictly above 19.9% and below 20%, the same-direction YES/NO hedge can pay zero in total. The supplied outcome verification marks the bucket and side mapping unverified, and the pair findings independently flag missing Kalshi terms and outcome verification as Material; these checks reinforce, but do not replace, the rules-based interval divergence.

**Model review 2 — proposed tier: Material.**

Material: the stated buckets are not demonstrably identical from the supplied rules. Kalshi gives a 15%–19.9% range without specifying endpoint inclusivity or how vote percentages are rounded; Polymarket specifies 15% inclusive to 20% exclusive. The rules also differ in specificity about the vote measure: Polymarket explicitly uses all party list votes, while Kalshi says only share of the vote. The supplied outcome_verification independently reports the bucket as unverified and side mapping as unverified; pair_findings independently flags missing Kalshi terms and an unverified ordinary-outcome check, both at Material. The election date and Kalshi early-close language do not supply a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Returning Officer of Germany, German government, specifically the Federal Returning Officer (Bundeswahlleiter) is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The official vote share is strictly greater than 19.9% and strictly less than 20% (for example, 19.95%). A divergence in the normal course of the event.
- **divergence_edge (Material):** Assume the controlling reported AfD vote-share measure is 19.95%. This lies above Kalshi's stated 19.9% upper endpoint but below Polymarket's exclusive 20% endpoint. rare_probability is not set (TODO: team decision).
- **judge_disagreement (Material):** The two judge runs reached different tiers (Blocking, Material).


## 03. KXAIRDROPHYPE-26JAN01

**Kalshi market:** Will Hyperliquid conduct an airdrop before Jan 1, 2026?

**Your initial decision:** rejected.

**Your initial reason:** The timeframes do not line up and the event can happen at Polymarket after the Kalshi contract closes

### Polymarket 254468 — Hyperliquid airdrop by June 30?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The rules are not equivalent: Kalshi covers qualifying distributions through the end of 2025 and requires actual distribution, while Polymarket's specified window ended June 30, 2024 and requires a token launch plus an announcement that an airdrop was performed. Those differences permit ordinary outcomes where one selected YES pays and the other does not, so the proposed same-direction hedge cannot reliably return exactly $1. The supplied outcome verifier labels the relationship identical but leaves timing and side mapping unverified; its pair findings also flag missing terms and unverified ordinary-outcome checks. Those checks do not resolve the differences stated in the market rules.

**Model review 2 — proposed tier: Blocking.**

The rules do not describe equivalent outcomes: Kalshi tests for an actual qualifying distribution before Jan 1, 2026, while Polymarket requires a token launch and announcement of a performed airdrop in a much earlier, closed window ending June 30, 2024, and excludes locked or non-swappable tokens. Ordinary scenarios can therefore make the selected YES sides disagree, so the same-direction YES/NO hedge can total $0 or $2 rather than exactly $1. This also accords with the independent pair findings identifying missing frozen Kalshi terms and unverified ordinary-outcome checks, and with the outcome-verification timing check being unverified.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, Hyperliquid, Hyperliquid team, On-chain information, Polygonscan, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A qualifying airdrop is actually distributed after June 30, 2024 and before Jan 1, 2026. This is within Kalshi's stated cutoff but outside Polymarket's stated date window. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Within Polymarket's date window, Hyperliquid launches a token and announces an airdrop that was performed, but the distribution does not meet Kalshi's definition—for example, recipients pay 10% or more of market value. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A qualifying Kalshi airdrop is distributed within the overlapping period, but Hyperliquid does not announce that it has performed an airdrop. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Hyperliquid distributes qualifying fungible tokens before Jan 1, 2026, but after June 30, 2024, with no airdrop announcement in Polymarket's stated window. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Hyperliquid launches a token and announces an airdrop within Polymarket's date window, distributing fungible tokens to multiple wallets, but those tokens are locked or non-swappable. A divergence in the normal course of the event.


## 04. KXAIRDROPMEGA-26FEB01

**Kalshi market:** Will MegaETH conduct an airdrop before Feb 1, 2026?

**Your initial decision:** rejected.

**Your initial reason:** The deadlines do not line up and the event can happen after the market on polymarket closes. Similarly the event can happen on kalshi before the June contract on Polymarket closes

### Polymarket 556106 — Will MegaETH perform an airdrop by September 30? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The pair is not equivalent despite the supplied outcome_verification labeling the relationship identical: the Kalshi cutoff is before Feb 1, 2026, while Polymarket's cutoff is September 30, 2025, 11:59 PM ET, and Polymarket additionally requires a token launch and excludes locked or non-swappable tokens. An ordinary qualifying airdrop in the intervening period can make both selected YES contracts pay the same, breaking the YES/NO hedge. The independent outcome_verification checks also leave timing and side mapping unverified, and pair_findings flags missing Kalshi terms and material outcome-verification concerns. The rules do not establish a controlling hierarchy among Kalshi's listed settlement sources.

**Model review 2 — proposed tier: Material.**

The selected sides share the broad subject of a MegaETH airdrop, but the deadlines differ substantially: Kalshi requires distribution before Feb 1, 2026, while Polymarket requires a qualifying launch and airdrop by September 30, 2025, 11:59 PM ET. A qualifying airdrop in the intervening period pays YES on Kalshi and NO on Polymarket, so the same-direction hedge does not return exactly $1. The definitions also are not demonstrably identical: Polymarket adds an express token-launch requirement and excludes locked or non-swappable tokens. The supplied outcome-verification record reports timing as unverified, side mapping as unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks; those checks do not establish equivalence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, MegaETH, On-chain information, Polygonscan, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** MegaETH launches a token and conducts a qualifying fungible-token airdrop on October 15, 2025, with recipients receiving transferable tokens without paying full market value. This is after the Polymarket cutoff but before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** MegaETH conducts an airdrop that meets both markets' stated qualifying conditions after September 30, 2025, 11:59 PM ET and before Feb 1, 2026. The selected sides then disagree because Polymarket's deadline has passed while Kalshi's has not. A divergence in the normal course of the event.

### Polymarket 556107 — Will MegaETH perform an airdrop by December 31? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets are not equivalent: Kalshi covers qualifying distributions before Feb 1, 2026, while Polymarket requires a token launch and a qualifying airdrop by Dec 31, 2025, 11:59 PM ET, and explicitly excludes locked or non-swappable tokens. In ordinary cases, an airdrop during January 2026 or a qualifying distribution of locked tokens can make the selected YES outcomes diverge, so the same-direction YES/NO hedge need not pay exactly $1. The supplied outcome_verification independently flags timing as unverified and side mapping as unverified; pair_findings independently rates missing frozen terms and the verification issue Material.

**Model review 2 — proposed tier: Material.**

The venues have a material ordinary-course timing mismatch: Kalshi can resolve YES for a qualifying distribution during January 2026, while Polymarket's explicit cutoff is December 31, 2025 at 11:59 PM ET. For a qualifying January distribution, Kalshi YES pays 1 and Polymarket YES pays 0, so the same-direction YES/NO hedge pays 2 rather than 1. Their event definitions also differ: Kalshi specifies qualifying distributions and exclusions, while Polymarket additionally requires a token launch and excludes locked or non-swappable tokens. The supplied outcome_verification independently flags timing as unverified and side mapping as unverified, with passed=null; pair_findings independently assigns Material to terms_missing and outcome_verification. The supplied verifier's identical relationship does not remove the mismatch visible in the rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, MegaETH, Polygonscan, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, on-chain information, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** MegaETH launches a token and conducts an otherwise qualifying airdrop during January 2026, before Feb 1 but after Polymarket’s Dec 31, 2025 cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before Polymarket’s cutoff, MegaETH distributes qualifying fungible tokens to multiple wallets without full market-value payment, but the tokens are locked or non-swappable. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** MegaETH conducts a fungible-token airdrop that meets Kalshi's stated definition during January 2026, before Feb 1, but after Polymarket's December 31, 2025, 11:59 PM ET cutoff, and no qualifying airdrop occurred by Polymarket's cutoff. A divergence in the normal course of the event.

### Polymarket 556108 — Will MegaETH perform an airdrop by June 30? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi requires an actual qualifying distribution before Feb 1, 2026, while Polymarket requires a token launch and airdrop by June 30, 2026, and explicitly excludes locked or non-swappable tokens. Those differences permit ordinary scenarios where the same-direction YES/NO hedge does not total $1. Independently, the supplied outcome_verification reports timing as unverified, and pair_findings flags missing Kalshi terms and outcome verification as Material. The evidence does not support treating the pair as equivalent.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi's cutoff is before Feb 1, 2026, while Polymarket's is June 30, 2026, and the airdrop criteria are not identical. A qualifying event in the intervening period can make Kalshi YES and Polymarket YES, so the same-direction YES/NO hedge pays zero rather than $1. The locked/non-swappable exclusion creates a further potential mismatch. The supplied outcome_verification flags timing as unverified and the pair_findings separately flag missing terms and unverified ordinary-outcome checks; these checks do not establish equivalence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, MegaETH, Polygonscan, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, the Associated Press is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** MegaETH launches a token and conducts an otherwise qualifying airdrop after Feb 1, 2026 but by June 30, 2026, 11:59 PM ET. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before Feb 1, 2026, MegaETH distributes fungible, non-NFT tokens to multiple wallets as an airdrop, but the tokens are locked or non-swappable. A divergence in the normal course of the event.
- **divergence_edge (Material):** A qualifying token distribution occurs on Feb 1, 2026, and MegaETH has launched a token; it is before the Polymarket deadline but not before the Kalshi deadline. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** MegaETH launches a token and performs an airdrop that meets Kalshi's definition after the Kalshi cutoff but by Polymarket's June 30, 2026 cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before Feb 1, 2026, MegaETH actually distributes fungible tokens to multiple addresses without recipients paying full market value, but those tokens are locked or non-swappable; no qualifying Polymarket airdrop occurs by June 30, 2026. A divergence in the normal course of the event.


## 05. KXALLVOTETG-25

**Kalshi market:** Will every Republican Senator vote for Tulsi Gabbard?

**Your initial decision:** capped.

**Your initial reason:** Kalshi explicitly says a voice vote resolves Yes; Polymarket specifies the first roll-call vote. A voice vote without a roll-call is a potential divergent exceptional scenario

### Polymarket 518612 — Will every Republican Senator vote to confirm Tulsi Gabbard?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The core all-Republican-votes condition is similar, but Kalshi expressly treats a voice vote as YES and refers to the first vote, whereas Polymarket specifies the first roll-call vote and also has its own no-vote deadline and party-caucus rule. A concrete divergence is possible if a voice vote occurs first and a later first roll-call vote does not satisfy Polymarket’s condition. This is a material mismatch, not an exact hedge. The supplied outcome-verification result independently reports timing as unverified and the pair findings flag missing frozen Kalshi terms; those checks do not establish equivalence.

**Model review 2 — proposed tier: Material.**

The markets substantially align on the all-Republican-votes requirement, but they do not specify the same voting event: Kalshi expressly treats a voice vote as YES, while Polymarket requires the first roll-call vote and explicitly resolves NO if no vote occurs by its deadline. A first voice vote with no roll-call vote by that deadline therefore breaks the hedge. Polymarket also expressly defines caucus treatment and several no-vote/alternative-appointment outcomes that Kalshi does not state. The supplied independent checks also mark timing and side mapping unverified and identify missing frozen Kalshi terms; those checks support caution but do not replace the quoted market rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether U.S. Senate is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A voice vote is the first vote and resolves Kalshi YES; a later first roll-call vote occurs on which at least one Republican Senator does not vote to confirm Tulsi Gabbard, resolving Polymarket NO. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The first Senate vote is a voice vote for Tulsi Gabbard, and no roll-call vote occurs before Polymarket's stated deadline. A divergence in the normal course of the event.


## 06. KXARGENTINAPARTY-LLA

**Kalshi market:** Will the La Libertad Avanza party win the most seats in the 2025 Argentine legislative elections?

**Your initial decision:** rejected.

**Your initial reason:** Both concern the most seats contested, but Kalshi says all resolve No on a tie and uses official caucus assignments at swearing-in; Polymarket uses alphabetical order and election results. A tie can produce different results. Also, the captured Polymarket market and event descriptions conflict on the no-election deadline and on seats won versus seats held.

### Polymarket 521932 — Will LLA win the most seats in the Chamber of Deputies following the 2025 Argentina election?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: both selected sides concern the leading party by contested seats, but Kalshi uses official caucus assignments at the December swearing-in session while Polymarket uses seats won in the election and ordinarily relies on a consensus of credible reporting. A post-election change in caucus membership can therefore make the selected YES outcomes disagree. Their tie rules also differ: Kalshi resolves all contracts No on a tie between the top two, while Polymarket uses alphabetical abbreviation order. Polymarket's two stated no-vote deadlines conflict, adding uncertainty. The supplied outcome_verification labels the relationship identical, but its side_mapping check is unverified and passed is null; pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material. These independent checks do not remove the divergences supported by the supplied rules.

**Model review 2 — proposed tier: Material.**

The rules differ on the electorate-to-settlement measure: Kalshi uses the official caucus assignments at the December swearing-in, while Polymarket bases resolution on seats won in the election. A post-election change in affiliation could therefore make the YES outcomes diverge. Their tie provisions also differ, but the tie-only discrepancy is not listed as a divergence under the accepted policy. Polymarket additionally gives conflicting dates for its Other fallback, so the contingency timing is unclear. The supplied outcome verifier labels the pair identical, but its side mapping is unverified; the pair findings separately flag missing Kalshi terms and unverified outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Argentine Chamber of Deputies is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The election seat totals put LLA behind another party, but between the election and the swearing-in session enough newly elected deputies are assigned to the LLA caucus for it to have the most seats. Kalshi's official-caucus test is YES while Polymarket's election-seat-won test is NO. A divergence in the normal course of the event.
- **divergence_edge (Material):** LLA ties another party for the most seats, and LLA's listed abbreviation comes first alphabetically. Kalshi resolves all contracts No on a tie between the top two; Polymarket's alphabetical tie rule favors LLA. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** LLA wins the most contested seats by election results, but post-election caucus assignments at the December swearing-in leave another party with more seats in the official blocs. A divergence in the normal course of the event.


## 07. KXBOLIVIARUNOFF-25-SMED

**Kalshi market:** Who will win Bolivia's Presidential Runoff?

**Your initial decision:** capped.

**Your initial reason:** Both texts ask whether Samuel Doria Medina advances to the presidential runoff. Polymarket explicitly resolves No if the election result is unknown by December 31, 2025; the captured Kalshi text does not specify that fallback.

### Polymarket 573305 — Will Samuel Doria Medina qualify for Bolivia’s presidential runoff?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The stated core event is the same, but Polymarket has an explicit No-by-deadline override that is not present in the supplied Kalshi rule, so the outcomes can diverge in a delayed-result contingency. The independent outcome_verification reports timing as passing but side mapping as unverified; pair_findings separately flag missing Kalshi terms and unverified ordinary-outcome checks, both at Material. The disclosed clauses do not establish a separate opposite-direction pair to tier.

**Model review 2 — proposed tier: Material.**

The stated YES outcomes describe the same candidate advancing to the runoff, but the rules do not ensure identical settlement in a delayed-result case: Polymarket explicitly resolves No if the result is unknown by its stated deadline, while the Kalshi excerpt gives no corresponding cutoff. Kalshi also names settlement sources without specifying their priority or a result-known deadline. The supplied outcome_verification reports the pair as identical but leaves side mapping unverified; pair_findings independently flags missing Kalshi terms and ordinary-outcome verification as Material. The explicit early-close clause is trading metadata, not an observation or settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Bolivian Government, Politico is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** Samuel Doria Medina is determined to have advanced to the runoff, but the election result remains unknown at Polymarket’s December 31, 2025, 11:59 PM ET cutoff. Kalshi’s supplied rule pays Yes for advancement, while Polymarket’s explicit cutoff condition resolves No. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** The election result is delayed and remains unknown at Polymarket's December 31, 2025, 11:59 PM ET cutoff, but is later established to show that Samuel Doria Medina advances to the runoff. Kalshi's quoted rule has no matching cutoff. rare_probability is not set (TODO: team decision).


## 08. KXBOLIVIASENATE-25-LIBRE

**Kalshi market:** Who will win the next Bolivian Senate election?

**Your initial decision:** capped.

**Your initial reason:** Polymarket awards a tied lead alphabetically. If Libre ties for first and wins that alphabetical tie-break, Polymarket can resolve Yes while the quoted Kalshi condition is not met. Polymarket also has an explicit January 31, 2026 no-vote fallback; the captured Kalshi text does not explain its counterpart.

### Polymarket 567673 — Will Libre win the most seats in the next Bolivia Senate election?

**Status:** incomplete; no valid final decision.

**Reason:** review_error: Expected an ISO-8601 date and time


## 09. KXEOCOUNTDAY1-25JAN20-16

**Kalshi market:** Will Trump issue 15 executive orders on the first day?

**Your initial decision:** rejected.

**Your initial reason:** We are only looking for 1 to 1 contract matches. This would require multiple contracts to match

### Polymarket 517888 — Will Trump issue less than 10 executive orders on Day 1?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The same-direction YES/NO hedge is not equivalent: Kalshi YES requires more than 15 orders, while Polymarket YES requires fewer than 10, so ordinary counts on either side of those thresholds can make both hedge legs win or both lose. The supplied independent outcome_verification check also fails the operator and strike checks and marks timing and side mapping unverified; its pair_findings separately marks outcome_verification Blocking and terms_missing Material. Those checks support, but do not replace, the rule-text comparison. The accepted policy for boundary-only ties does not account for these differences.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes use materially different thresholds and are not complements: Kalshi YES requires more than 15 orders in a window beginning at noon ET, while Polymarket YES requires fewer than 10 signed orders dated January 20. For a same-direction hedge, either condition can make both held legs lose or both win, rather than paying exactly $1 in total. The independent outcome verification failed its operator and strike checks, and pair_findings separately marks outcome verification Blocking; the missing frozen Kalshi product terms add concern. The stated time tolerance and boundary-only tie policy do not reconcile these differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Fewer than 10 qualifying Executive Orders are issued and signed on January 20, 2025, including a case where all are issued after Kalshi's 12:00 PM ET start. Kalshi's threshold is not met, while Polymarket's is met. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** More than 15 qualifying Executive Orders are issued on January 20, 2025, with the count meeting Kalshi's stated time window. Kalshi's threshold is met, while Polymarket's fewer-than-10 condition is not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 9 Executive Orders are issued on January 20, all after noon ET, and Trump signs them that day. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 16 Executive Orders are issued on January 20, all after noon ET, and Trump signs them that day. A divergence in the normal course of the event.

### Polymarket 517889 — Will Trump issue 10-14 executive orders on Day 1?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

Blocking: the YES outcomes are not complements. In an ordinary 10–14-order outcome, Polymarket YES pays while Kalshi YES does not, so the proposed Kalshi-YES/Polymarket-NO hedge can pay $0 total. If more than 15 qualifying orders are issued after Kalshi’s stated noon start, Kalshi YES and Polymarket NO both pay, for $2 total. The venues also differ on the time/counting scope: Kalshi specifies a start at noon ET, while Polymarket counts orders by issuance date. The supplied outcome_verification independently flags the operator mismatch and does not pass; pair_findings independently rates the outcome mismatch Blocking.

**Model review 2 — proposed tier: Blocking.**

The same-direction hedge pairs Kalshi YES with Polymarket NO, but the YES outcomes are materially different: Kalshi YES requires more than 15 orders, whereas Polymarket YES requires 10–14 inclusive. Thus ordinary counts in either range can make both hedge legs lose or both win, so this is not a reliable $1 hedge. Independent checks: outcome_verification marks the operator check as failed (> vs. between), timing and side mapping as unverified, and the overall verification as failed despite its relationship label of “identical.” pair_findings independently reports terms_missing as Material and outcome_verification as Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Trump issues and signs 10–14 Executive Orders with issuance dates of January 20, 2025, and no more than 15 qualifying orders are issued from Kalshi’s stated noon ET start. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** More than 15 qualifying Executive Orders are issued from Kalshi’s stated noon ET start on January 20, 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Trump issues and signs 10–14 qualifying executive orders on January 20, 2025, and the Kalshi count is also within its stated period. Kalshi’s selected YES loses while Polymarket’s selected YES wins. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** More than 15 qualifying executive orders are issued on January 20, 2025. Kalshi’s selected YES wins while Polymarket’s selected YES loses because the count exceeds its 10–14 bucket. A divergence in the normal course of the event.


## 10. KXWL-25-CHLOE

**Kalshi market:** Will Chloe die in the White Lotus season 3 finale?

**Your initial decision:** rejected.

**Your initial reason:** Kalshi asks whether Chloe dies in the season 3 finale; Polymarket asks whether she dies at any point in season 3. If she dies in an earlier episode, Polymarket can resolve Yes while Kalshi resolves No. Could be relevant once only the season finale is left

### Polymarket 533189 — Will Chloe die in Season 3 of the White Lotus?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets are not equivalent: Kalshi limits the event to the finale, while Polymarket covers all of season 3. If Chloe dies earlier in the season but not in the finale, the selected YES sides pay differently and the same-direction YES/NO hedge does not return exactly $1. Polymarket also specifies a stronger-argument resolution if death is unclear, while Kalshi's supplied rule gives no corresponding ambiguity rule. The independent verification material reports timing and side mapping as unverified, and pair findings flag missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce that equivalence is not established.

**Model review 2 — proposed tier: Material.**

The rules differ in their reference period: Kalshi asks whether Chloe dies in the finale, while Polymarket asks whether she dies at any point in season 3. Thus an ordinary plot outcome in which she dies before the finale but not in the finale can make both selected YES contracts lose/pay differently, so the YES/NO hedge does not reliably total $1. The supplied outcome_verification marks timing unverified and side mapping unverified, with passed null; pair_findings independently assigns Material for missing Kalshi terms and unverified ordinary-outcome checks. These checks are consistent with the material scope mismatch.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The Hollywood Reporter, The White Lotus, Variety is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chloe dies in an episode earlier in season 3 but does not die in the season 3 finale. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chloe dies in an earlier season 3 episode but does not die in the season 3 finale. A divergence in the normal course of the event.


## 11. KXAIRDROPPUMPFUN-25DEC01

**Kalshi market:** Will PumpFun conduct an airdrop before Dec 1, 2025?

**Your initial decision:** rejected.

**Your initial reason:** The timeframes do not line up

### Polymarket 549617 — Will Pump.fun perform an airdrop by June 30? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets are not equivalent: Kalshi's qualifying period extends beyond Polymarket's June 30, 2025 cutoff, and Kalshi expressly counts certain distributions (including qualifying distributions of tokens that are locked or non-swappable) that Polymarket excludes. Either can make YES differ, so a YES/NO hedge can pay other than $1 in total. The supplied outcome-verification record independently marks timing and side mapping unverified, and pair findings flag missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the need for a Material tier rather than establish the payout rules themselves.

**Model review 2 — proposed tier: Material.**

The pair is not equivalent: the Polymarket cutoff is June 30, 2025, 11:59 PM ET, while Kalshi tests whether the airdrop occurs before Dec 1, 2025. Thus a qualifying distribution in the intervening period yields different YES outcomes. The definitions also differ: Kalshi specifies multiple wallets and excludes several distribution types, while Polymarket requires a token launch and expressly excludes locked/non-swappable tokens and NFTs. The supplied outcome_verification independently flags timing as unverified, and pair_findings identifies material verification and terms issues. The boundary-only tie policy does not cure these substantive differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, Polygonscan, Pump.fun, PumpFun, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, on-chain information, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** PumpFun conducts a qualifying airdrop after June 30, 2025, 11:59 PM ET, but before Dec 1, 2025. The earlier Polymarket deadline has passed while the Kalshi deadline has not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before June 30, 2025, 11:59 PM ET, PumpFun distributes fungible tokens to multiple wallets without recipients paying full market value, but the tokens are locked or non-swappable. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** PumpFun actually distributes fungible tokens to multiple wallets without recipients paying full market value after June 30, 2025, 11:59 PM ET but before Dec 1, 2025, and the distribution otherwise meets both venues' stated airdrop requirements. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** By June 30, 2025, 11:59 PM ET, Pump.fun launches a token and actually distributes fungible tokens to multiple wallets without recipients paying full market value, but the distributed tokens are locked or non-swappable. A divergence in the normal course of the event.

### Polymarket 549618 — Will Pump.fun perform an airdrop by July 31? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The rules do not describe equivalent event windows or identical airdrop criteria. A qualifying Kalshi airdrop after Polymarket's July 31 cutoff but before Kalshi's Dec 1 cutoff can produce YES on Kalshi and NO on Polymarket, so a same-direction YES/NO hedge can pay $2 rather than $1. Kalshi also defines qualifying distributions in detail, while Polymarket separately requires a token launch and excludes locked/non-swappable tokens. The independent outcome_verification check marks timing and side mapping unverified, and pair_findings independently assigns Material for missing terms and unverified ordinary-outcome checks. The Kalshi close/expire-early clause and the definition exclusions are captured above; no cancellation, postponement, abandonment, forfeit, revision, tie, or void clause is stated.

**Model review 2 — proposed tier: Material.**

The YES definitions are not equivalent: Kalshi's stated cutoff is before Dec 1, 2025, while Polymarket's cutoff is July 31, 2025 at 11:59 PM ET. A qualifying airdrop in the intervening period can therefore make Kalshi YES and Polymarket NO, leaving the same-direction YES/NO hedge with a total payout other than $1. The definitions also differ in their stated qualifying conditions. The supplied outcome_verification reports timing and side-mapping as unverified, and pair_findings independently rates missing terms and outcome verification Material; those checks reinforce that equivalence is not established.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, Polygonscan, Pump.fun, PumpFun, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, on-chain information, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** PumpFun conducts a qualifying Kalshi airdrop after July 31, 2025, 11:59 PM ET, but before Dec 1, 2025. The event is after Polymarket's deadline and before Kalshi's deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before July 31, 2025, 11:59 PM ET, Pump.fun performs an airdrop of an existing token that otherwise meets Kalshi's distribution definition, but does not launch a token as required by Polymarket. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** PumpFun conducts a qualifying fungible-token airdrop after July 31, 2025 and before Dec 1, 2025. This satisfies Kalshi's stated deadline but occurs after Polymarket's cutoff. A divergence in the normal course of the event.

### Polymarket 561699 — Will Pump.fun perform an airdrop by July 18? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi's cutoff is before Dec 1, 2025, while Polymarket's is July 18, 2025 at 11:59 PM ET, and the definitions also differ. A qualifying distribution during the period after Polymarket's cutoff and before Kalshi's cutoff makes the same-direction YES/NO hedge pay $0 rather than $1. This is a material ordinary-course mismatch. The supplied outcome_verification independently flags timing and side mapping as unverified, and pair_findings flags missing terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Material.**

The markets are not equivalent: Kalshi's cutoff is before Dec 1, 2025, while Polymarket's is July 18, 2025, 11:59 PM ET, and Polymarket additionally requires a token launch and excludes locked or non-swappable tokens. A qualifying distribution after Polymarket's cutoff but before Kalshi's cutoff makes both selected YES contracts pay YES, so the same-direction YES/NO hedge does not net to $1. The independent outcome_verification check flags timing as unverified and the selected-side mapping as unverified; pair_findings independently flags missing frozen Kalshi terms and unverifiable ordinary-outcome checks as Material. The time difference is not within the accepted 60-second tolerance.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, Polygonscan, Pump.fun, PumpFun, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, on-chain information, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** PumpFun actually distributes fungible tokens to multiple wallet addresses before Dec 1, 2025, after July 18, 2025 at 11:59 PM ET, in a manner satisfying Kalshi's definition. For example, the qualifying distribution occurs in August 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A qualifying PumpFun airdrop is actually conducted after July 18, 2025, 11:59 PM ET but before Dec 1, 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before both deadlines, fungible tokens are actually distributed to multiple wallets in a qualifying Kalshi airdrop, but the tokens are locked or non-swappable. A divergence in the normal course of the event.

### Polymarket 561700 — Will Pump.fun perform an airdrop by August 31? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The venues do not define the same outcome window: Polymarket's cutoff is August 31, 2025 at 11:59 PM ET, while Kalshi accepts a qualifying airdrop before Dec 1, 2025. A qualifying, actually distributed airdrop in the interval after Polymarket's cutoff and before Kalshi's cutoff produces opposite YES outcomes, so the same-direction YES/NO hedge can fail to pay exactly $1. The outcome-verification timing is not verified in the supplied check, and the terms-missing finding is independently consistent with the absent Kalshi cutoff time and unspecified source hierarchy; neither check overrides the clauses in the source texts.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi's cutoff is before Dec 1, 2025, while Polymarket's is August 31, 2025 at 11:59 PM ET, and their airdrop qualifications are not identical. An otherwise qualifying distribution in the interval after the Polymarket cutoff and before the Kalshi cutoff can make Kalshi YES and Polymarket NO, so the same-direction YES/NO hedge does not guarantee exactly $1. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified; its relationship label of identical does not resolve those checks. The pair_findings independently rate missing Kalshi terms and outcome verification as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, Polygonscan, Pump.fun, PumpFun, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, on-chain information, the Associated Press is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** PumpFun conducts an airdrop that meets Kalshi's definition, with tokens actually distributed after August 31, 2025 at 11:59 PM ET and before Dec 1, 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** PumpFun conducts a qualifying airdrop after August 31, 2025, 11:59 PM ET, but before Dec 1, 2025. This meets Kalshi's stated definition and timing, but is after Polymarket's cutoff. A divergence in the normal course of the event.

### Polymarket 567468 — Will Pump.fun perform an airdrop by September 30? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The same-direction hedge is not equivalent: Kalshi's cutoff is before Dec 1, while Polymarket's is by September 30 at 11:59 PM ET, so an otherwise qualifying October airdrop can make Kalshi YES pay 1 while Polymarket YES pays 0. The definitions also differ: Kalshi includes certain phased distributions and low-donation distributions, while Polymarket expressly excludes locked or non-swappable tokens. These are substantive payout differences, not merely boundary-tie differences under the accepted policy. Independently, the supplied outcome_verification marks timing unverified and side mapping unverified; pair_findings separately identify missing Kalshi terms and an ordinary-outcome verification issue, each at Material.

**Model review 2 — proposed tier: Material.**

The pair findings flag missing Kalshi product terms and unverified outcome checks as Material; the supplied outcome-verification record also shows timing and side mapping unverified. Independently, the written rules have a material cutoff mismatch: Kalshi YES can resolve from an actual qualifying distribution before Dec 1, while Polymarket YES ends at 11:59 PM ET on Sep 30. A qualifying distribution during the intervening period makes the same-direction YES/NO hedge fail to pay exactly $1. The different treatment of locked or non-swappable tokens is also explicit in Polymarket’s rules, but Kalshi’s supplied definition does not clearly resolve that case.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, Polygonscan, Pump.fun, PumpFun, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, on-chain information, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Pump.fun actually distributes qualifying fungible tokens to multiple wallets on October 15, 2025, with recipients paying less than 10% of market value. This is before Kalshi's Dec 1 cutoff but after Polymarket's Sep 30 cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before September 30, Pump.fun distributes fungible tokens to multiple wallets under the Kalshi definition, but the tokens are locked or non-swappable at the relevant time. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** PumpFun actually distributes qualifying fungible airdrop tokens after September 30, 2025, 11:59 PM ET and before Dec 1, 2025. Kalshi YES pays 1 under its stated deadline; Polymarket YES pays 0 because its deadline has passed. A divergence in the normal course of the event.

### Polymarket 567469 — Will Pump.fun perform an airdrop by December 31? 

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The same-direction YES/NO hedge is materially exposed because Kalshi requires distribution before Dec 1, 2025, while Polymarket allows performance through December 31, 2025, 11:59 PM ET. An otherwise qualifying airdrop in that interval makes both selected YES contracts pay differently. Polymarket also expressly excludes locked or non-swappable tokens, a restriction not stated in the Kalshi definition. Independently, the supplied outcome-verification check marks timing unverified, and pair_findings reports missing Kalshi terms and unverified ordinary-outcome checks at Material; those findings reinforce rather than replace the direct rules comparison.

**Model review 2 — proposed tier: Material.**

The markets are not equivalent: Kalshi requires the airdrop before Dec 1, 2025, while Polymarket allows it through December 31, 2025, 11:59 PM ET, and their qualifying-distribution terms differ. The verifier's timing and side-mapping checks are unverified, and the pair findings independently mark missing Kalshi terms and outcome verification as Material. A 60-second time tolerance does not bridge the different dates; the accepted boundary-tie policy is not implicated.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Arbiscan, Axios, Base Explorer, Bloomberg News, CoinDesk, CoinTelegraph, DeFi Llama, Decrypt, Etherscan, Polygonscan, Pump.fun, PumpFun, Reuters, Solscan, The Block, The Information, The New York Times, The Wall Street Journal, official blockchain explorers for the relevant network, on-chain information, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** PumpFun actually distributes fungible tokens to multiple wallets on December 15, 2025, without recipients paying full market value, and the tokens otherwise meet both markets' stated airdrop criteria. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before Dec 1, 2025, PumpFun distributes fungible tokens to multiple wallets, but the tokens are locked or non-swappable at the time relevant to resolution. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Pump.fun conducts an otherwise qualifying airdrop after Dec 1, 2025 and by December 31, 2025, 11:59 PM ET. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before Dec 1, recipients receive fungible tokens from a distribution in which they pay at least 10% but less than full market value, and the distribution otherwise qualifies as a Pump.fun airdrop. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Before Dec 1, Pump.fun distributes fungible tokens to multiple wallet addresses without recipients paying full market value, but the tokens are locked or non-swappable. A divergence in the normal course of the event.


## 12. KXAOCENDORSE-25-JJON

**Kalshi market:** Who will AOC endorse for Mayor?

**Your initial decision:** rejected.

**Your initial reason:** There is a timing difference

### Polymarket 546086 — Will Alexandria Ocasio-Cortez endorse Zohran Mamdani?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes concern different people: Kalshi YES requires an endorsement of Jennifer Jones Austin, while Polymarket YES concerns Zohran Mamdani. Thus an endorsement of either person can make both selected YES contracts pay the same, so the YES/NO hedge can return $0 or $2 rather than exactly $1. The rules also differ in timing: Polymarket explicitly assigns “No one” if there is no endorsement by its stated deadline, while Kalshi states a 2025 endorsement condition without an equivalent cutoff or no-endorsement rule. The independent outcome_verification reports relationship “identical,” but its timing check is unverified because it cannot compare an on-trigger rule with a deadline rule; side_mapping is also unverified. The independent pair_findings flag terms_missing and outcome_verification as Material. These checks do not eliminate the substantive person and timing differences evident in the supplied rules.

**Model review 2 — proposed tier: Material.**

The selected Yes outcomes concern different candidates: Jennifer Jones Austin on Kalshi and Zohran Mamdani on Polymarket. Ordinary endorsement outcomes can therefore make both selected Yes contracts pay 0 or make only one pay 1, so the YES/NO hedge is not payout-equivalent. The pair's independent outcome_verification also reports timing and side_mapping as unverified, and pair_findings rates both terms_missing and outcome_verification Material. The Polymarket deadline fallback and Kalshi's early-close clause are separately captured in the fields above.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Alexandria Ocasio-Cortez, Axios, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found tie_rule stated.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** AOC endorses Zohran Mamdani as the first individual for NYC Mayor or as the Democratic candidate for NYC Mayor, and does not endorse Jennifer Jones Austin as the qualifying 2025 mayoral endorsement. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses Jennifer Jones Austin for Mayor in 2025, and does not make Mamdani the first individual endorsed for NYC Mayor or as the Democratic candidate for NYC Mayor. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses Zohran Mamdani as her first-ranked candidate for New York City Mayor during 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses Jennifer Jones Austin as her first-ranked candidate for Mayor during 2025, and does not endorse Mamdani by the Polymarket cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Material):** AOC makes no endorsement by June 23, 2025, 11:59 PM ET. The judge reported a divergence whose stated payouts do not differ.

### Polymarket 546087 — Will Alexandria Ocasio-Cortez endorse Brad Lander?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets do not define the same candidate: Kalshi YES is tied to Jennifer Jones Austin, while Polymarket YES is tied to Brad Lander. Ordinary endorsements of either candidate can therefore make the held YES/NO hedge pay 2 or 0 rather than 1. The Polymarket no-endorsement cutoff also supplies a result condition absent from the Kalshi text. Independently, the supplied outcome_verification marks timing and side mapping unverified, and pair_findings reports missing frozen terms and an ordinary-outcome verification issue; these checks are consistent with a Material tier.

**Model review 2 — proposed tier: Material.**

The pair is not equivalent: the selected YES outcomes concern different candidates, and Polymarket has an explicit June 23, 2025 cutoff while Kalshi describes an endorsement during 2025 without a corresponding cutoff. For a same-direction hedge (Kalshi YES plus Polymarket NO), an endorsement of either named candidate can make the combined payout 0 or 2 rather than 1. The independent outcome_verification reports timing as unverified and side mapping as unverified, with passed=null; pair_findings independently assigns Material to missing frozen Kalshi terms and to unverified ordinary-outcome checks. Those checks support a Material tier.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Alexandria Ocasio-Cortez, Axios, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Wall Street Journal, The Washington Post, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** AOC endorses Jennifer Jones Austin for Mayor in 2025, and does not endorse Brad Lander as the first individual or indicated first-ranked candidate. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses Brad Lander as the first individual or indicated first-ranked candidate for New York City Mayor, and does not endorse Jennifer Jones Austin for Mayor in 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Material):** AOC has not endorsed an individual by June 23, 2025, 11:59 PM ET. The judge reported a divergence whose stated payouts do not differ.
- **divergence_normal_course (Blocking):** AOC endorses Jennifer Jones Austin for Mayor in 2025. If that endorsement occurs after the Polymarket cutoff, the Polymarket market has already resolved to No one; if it occurs by the cutoff, Brad Lander is still not the selected person. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses Brad Lander by the Polymarket cutoff and does not endorse Jennifer Jones Austin for Mayor in 2025. A divergence in the normal course of the event.

### Polymarket 546088 — Will Alexandria Ocasio-Cortez endorse Andrew Cuomo?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the YES outcomes identify different candidates, so an ordinary endorsement of one candidate can make the selected YES contracts pay differently and the YES/NO hedge total either $0 or $2 rather than $1. Polymarket also has an explicit June 23, 2025 cutoff and a “No one” outcome, while Kalshi's cited rule specifies an endorsement in 2025 without stating a missing-endorsement fallback or deadline. Independently, the supplied outcome_verification reports timing and side mapping as unverified, with passed=null; pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes concern different candidates: Jennifer Jones Austin on Kalshi and Andrew Cuomo on Polymarket. Consequently, an endorsement of either candidate can make the same-direction YES/NO hedge pay a total other than $1. The supplied independent checks also report timing as unverified, side mapping as unverified, and pair findings of Material for missing frozen Kalshi terms and an ordinary-outcome check that could not be verified. These issues support a Material tier rather than treating the pair as equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Alexandria Ocasio-Cortez, Axios, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** AOC endorses Jennifer Jones Austin for Mayor in 2025, before the Polymarket no-endorsement cutoff, and does not endorse Andrew Cuomo as the relevant first/ranked-first individual. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses Andrew Cuomo as the relevant first/ranked-first individual for New York City Mayor, and does not endorse Jennifer Jones Austin for Mayor in 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses Jennifer Jones Austin for Mayor in 2025, and does not indicate Andrew Cuomo as the first-ranked endorsement. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses Andrew Cuomo as the first individual for New York City Mayor by the Polymarket deadline, and does not endorse Jennifer Jones Austin for Mayor in 2025. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** AOC endorses Jennifer Jones Austin after June 23, 2025, 11:59 PM ET but within 2025, so the Polymarket market has already resolved to "No one." rare_probability is not set (TODO: team decision).

### Polymarket 546089 — Will Alexandria Ocasio-Cortez endorse someone else?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material rather than equivalent: the Kalshi YES condition names Jennifer Jones Austin and says “in 2025,” while Polymarket describes the first individual endorsement and expressly resolves to “No one” if no endorsement occurs by June 23, 2025. The supplied Polymarket resolution text does not unambiguously define which endorsement is its selected YES outcome, so the side mapping itself remains uncertain. The provided outcome_verification reports timing and side_mapping as unverified, and pair_findings separately flags missing terms and an ordinary-outcome verification issue; its “identical” relationship label does not resolve those issues.

**Model review 2 — proposed tier: Material.**

The central candidate-specific outcomes may complement one another in an ordinary endorsement, but the supplied Poly terms add a June 23 cutoff and a “No one” resolution that Kalshi does not state. That creates a material period/outcome mismatch, including the possibility of a later 2025 endorsement after Poly has fixed its result. The verifier reports timing and side mapping as unverified, and pair_findings flags both missing frozen Kalshi terms and unverified ordinary-outcome checks at Material. The multi-endorsement ranking rule is shared; the early-close clause is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Alexandria Ocasio-Cortez, Axios, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Before the Polymarket cutoff, AOC endorses a different individual for NYC Mayor (or as the Democratic candidate) and does not endorse Jennifer Jones Austin. Under the market title's apparent “someone else” reading, Polymarket YES wins while Kalshi's named-candidate YES does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC first endorses Jennifer Jones Austin after June 23, 2025, 11:59 PM ET but during 2025. Kalshi's stated YES condition is met, while Polymarket has already resolved to “No one” at its cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC endorses a person other than Jennifer Jones Austin by the Poly cutoff. Interpreting the selected Poly “someone else” outcome as an endorsement of someone other than Jones Austin, the selected YES outcomes differ. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** AOC does not endorse anyone by June 23, 2025, 11:59 PM ET, so Poly fixes its outcome as “No one,” and then endorses Jennifer Jones Austin later in 2025. Poly YES is No under its cutoff resolution, while Kalshi YES is Yes under its 2025 candidate-specific rule. rare_probability is not set (TODO: team decision).

### Polymarket 546090 — Will Alexandria Ocasio-Cortez endorse no one?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi YES concerns an endorsement of Jennifer Jones Austin during 2025, while Polymarket YES means no individual endorsement by June 23, 2025 at 11:59 PM ET. An endorsement of Jones Austin before that deadline makes both selected YES contracts pay differently, and no endorsement by the deadline also creates a different payout pair. These are ordinary, payout-changing outcomes, not the accepted boundary-only tie case. The supplied outcome_verification also leaves timing unverified and side mapping unverified; pair_findings independently flags missing Kalshi terms and an unverified ordinary-outcome check.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not complements: Kalshi asks whether AOC endorses Jennifer Jones Austin in 2025, while Polymarket YES is specifically the absence of any individual endorsement by its June 23, 2025 cutoff. An endorsement of another candidate can therefore make both selected YES contracts lose (and the YES/NO hedge pay $0); an endorsement after the Polymarket cutoff can make Polymarket YES win while Kalshi YES loses. The Kalshi terms also do not state a cutoff or an explicit no-endorsement fallback. Independently, outcome_verification flags timing as unverified and side_mapping as unverified; pair_findings separately marks terms_missing and outcome_verification Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Alexandria Ocasio-Cortez, Axios, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** AOC endorses Jennifer Jones Austin for Mayor before June 23, 2025 at 11:59 PM ET. Kalshi YES pays 1; Polymarket YES (“No one”) pays 0. The same-direction hedge therefore pays 2 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC has not endorsed an individual by June 23, 2025 at 11:59 PM ET, and does not endorse Jennifer Jones Austin for Mayor during 2025. Kalshi YES pays 0; Polymarket YES (“No one”) pays 1. The same-direction hedge therefore pays 0 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Material):** AOC endorses an individual other than Jennifer Jones Austin by the Polymarket deadline. The judge reported a divergence whose stated payouts do not differ.
- **divergence_normal_course (Blocking):** AOC has not endorsed an individual by the Polymarket deadline and does not endorse Jennifer Jones Austin during 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC first endorses an individual other than Jennifer Jones Austin after the Polymarket deadline but during 2025, having made no individual endorsement by that deadline. A divergence in the normal course of the event.


## 13. KXBOLIVIAFIRSTROUND-25-JQUI

**Kalshi market:** Who will win the first round of the Bolivian presidential election?

**Your initial decision:** capped.

**Your initial reason:** The supplied rules are not fully identical: Polymarket specifies valid votes and has an explicit deadline outcome, while the Kalshi rules supplied here do not specify a valid-vote denominator or corresponding deadline.

### Polymarket 563719 — Will Jorge “Tuto” Quiroga win the most votes in the first round of the 2025 Bolivia presidential election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

Both YES outcomes concern Quiroga receiving the most votes in the first round, so they are closely aligned in the ordinary case. However, Polymarket expressly resolves to Other if results are not known by its December 31, 2025 cutoff, while the supplied Kalshi rules state no corresponding cutoff or fallback. This can break the hedge if Quiroga ultimately wins but results are still unknown at Polymarket's deadline. The supplied outcome_verification also leaves side mapping unverified, and pair_findings flags missing Kalshi terms and an unverified ordinary-outcome check; those independent checks reinforce that equivalence is not established.

**Model review 2 — proposed tier: Material.**

The outcome definitions are substantially aligned on the candidate receiving the greatest number of first-round votes, consistent with the supplied verifier’s timing check. However, Polymarket has an explicit cutoff after which unresolved results settle to Other, while the Kalshi text supplies no corresponding cutoff or payout treatment. A delayed or disputed count that remains unknown at Polymarket’s deadline can therefore produce a different settlement path; the Kalshi settlement timing and result in that situation are not fully specified by the supplied text. The verifier also marks side mapping unverified, and the pair findings flag missing Kalshi terms and an unverified ordinary-outcome check. The accepted tie policy is not counted as a divergence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, CBS, CNN, Energy Information Administration, MSNBC, New York Times, Politico, Reuters, Semafor, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** First-round results remain unknown at Polymarket's December 31, 2025, 11:59 PM ET deadline, but later results establish that Quiroga received the most votes. Polymarket resolves this selected YES to Other, while Kalshi's stated YES condition is met. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** Quiroga ultimately wins the most votes, but first-round results are still not known by December 31, 2025, 11:59 PM ET—for example, because the count or certification is substantially delayed. Polymarket resolves to Other at its deadline; Kalshi’s rules state no comparable cutoff, so its payout is based on the eventual winner under the stated outcome condition. rare_probability is not set (TODO: team decision).


## 14. KXBTCMAX100INAUG-25-JAN19-99999.99

**Kalshi market:** Will Bitcoin hit $100k before Trump's inauguration?

**Your initial decision:** capped.

**Your initial reason:** The candidate covers the same Bitcoin $100,000-before-inauguration event, but its YES condition is not identical to Kalshi's. Polymarket uses a Binance one-minute candle high; Kalshi uses a trimmed average of CF Benchmarks' index values over a sixty-second period. Those measures and sources can produce different YES outcomes, so the match is capped for this identified divergence.

### Polymarket 518182 — Will Bitcoin hit $100k before Trump inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi uses a trimmed average of CF Benchmarks' BRTI over any sixty-second period and requires a value strictly above 99,999.99 by the deadline, while Polymarket uses Binance BTCUSDT one-minute candle Highs, requires at least $100,000.00, and limits observations to a window beginning January 9. These differences permit ordinary outcome disagreements, including an out-of-window qualifying observation or different feed/aggregation readings. This supports the supplied outcome_verification failure and Blocking pair finding; the accepted 60-second tolerance does not reconcile the different measurement methods, threshold, or stated window.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi uses a trimmed average of BRTI values over any 60-second period and a strict threshold above 99999.99, while Polymarket uses any Binance BTCUSDT one-minute candle High at or above 100000.00, and its stated observation window begins January 9. These differences permit ordinary price-feed and measurement divergences, including opposite YES/NO settlements. The supplied outcome verification also flags the operator mismatch and does not pass; its pair findings separately identify a Blocking outcome-verification issue and Material missing Kalshi terms. The early-close clause does not itself change the stated payout condition.

**Checks and policy findings:**

- **authority_mismatch (Blocking):** Different authorities measure the value (['CF_BENCHMARKS'] vs ['BINANCE']).
- **aggregation (Material):** Different explicit values for aggregation.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_edge (Material):** A Binance BTCUSDT one-minute candle has a final High of exactly $100,000.00, while the Kalshi BRTI trimmed average for every relevant sixty-second period is no greater than 99,999.99. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Bitcoin meets the Kalshi threshold before January 9, 2025, and does not meet Polymarket's candle-High condition during the January 9–19 observation window. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the stated period, the CF Benchmarks BRTI trimmed average for a qualifying sixty-second period is above 99,999.99, but no Binance BTCUSDT one-minute candle has a final High of at least $100,000.00. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the stated period, a Binance BTCUSDT one-minute candle has a final High of at least $100,000, while no qualifying BRTI 60-second trimmed average is above 99999.99 by the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A BRTI 60-second trimmed average is above 99999.99 by the Kalshi cutoff, but no Binance BTCUSDT one-minute candle in Polymarket's stated window has a final High of at least $100,000. A divergence in the normal course of the event.
- **divergence_edge (Material):** A qualifying BRTI trimmed average is strictly between 99999.99 and 100000.00, while Binance BTCUSDT candle Highs remain below $100,000.00. rare_probability is not set (TODO: team decision).


## 15. KXBTCMAX150-25-DEC31-149999.99

**Kalshi market:** When will Bitcoin hit $150k?

**Your initial decision:** capped.

**Your initial reason:** Kalshi uses a CF Benchmarks index averaged over a trimmed 60-second period and a strict threshold; Polymarket uses the high of any Binance one-minute candle and an inclusive threshold. Those rule differences could produce different YES outcomes, so this is capped rather than an exact match.

### Polymarket 573656 — Will Bitcoin hit $150k by December 31, 2026?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected sides are both Yes, but the terms are not equivalent: Kalshi's deadline is Dec 31, 2025, while Polymarket's title specifies Dec 31, 2026; their thresholds and boundary operators also differ, and their controlling price sources and measurements are distinct. Thus ordinary price paths can produce non-complementary payouts for the same-direction YES/NO hedge. The supplied outcome_verification independently reports an operator failure, unverified strike and timing, and a failed overall verification; pair_findings separately labels outcome verification Blocking and missing terms Material.

**Model review 2 — proposed tier: Blocking.**

The supplied outcome_verification check fails on the threshold operator and does not verify the strike, units, timing, or side mapping; it reports the proposed ordinary outcomes differ. Independently, the rules use different observation sources and measures, and the Kalshi cutoff is December 31, 2025 while the Polymarket title specifies December 31, 2026. Thus ordinary price paths can produce different YES payouts, in addition to a narrow threshold-boundary divergence. The pair_findings also flag missing frozen Kalshi terms as Material and outcome verification as Blocking. The early-close clause is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **authority_mismatch (Blocking):** Different authorities measure the value (['CF_BENCHMARKS'] vs ['BINANCE']).
- **aggregation (Material):** Different explicit values for aggregation.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Bitcoin does not meet Kalshi's condition by its Dec 31, 2025 cutoff, but a Binance BTC/USDT one-minute candle reaches at least $150,000 by Polymarket's Dec 31, 2026 cutoff. A divergence in the normal course of the event.
- **divergence_edge (Material):** Before the common deadline, Binance records a one-minute candle High of at least $150,000, while the Kalshi BRTI sixty-second trimmed average does not exceed 149999.99. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Bitcoin first reaches the Polymarket title price during 2026, after Kalshi's December 31, 2025 cutoff, and Binance records a qualifying one-minute candle High by the Polymarket deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** By the shared 2025 period, Binance records a one-minute candle High at or above $150,000, while the Kalshi BRTI 60-second trimmed average does not exceed 149999.99. A divergence in the normal course of the event.
- **divergence_edge (Material):** The relevant Kalshi BRTI trimmed average is exactly 149999.99 while Binance's relevant one-minute candle High remains below $150,000. The judge reported a divergence whose stated payouts do not differ.


## 16. KXBTCMENTIONVANCE-25MAY28-HAR

**Kalshi market:** What will JD Vance say during Keynote Address at the  Bitcoin 2025 Conference originally scheduled for Wednesday May 28th at 9:00 AM ET?

**Your initial decision:** rejected.

**Your initial reason:** Word checked 'Harris' does not match across Kalshi and Polymarket

### Polymarket 544998 — Will JD Vance say "Coin" 25+ times during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected Yes outcomes test different speech predicates: the Kalshi contract concerns saying “Harris,” while the Polymarket contract concerns saying its listed term. Ordinary appearances can satisfy either predicate without satisfying the other, so holding Kalshi Yes against Polymarket No does not reliably hedge the exposure. The supplied outcome-verification record also marks timing unverified and side mapping unverified, and the pair findings identify missing frozen Kalshi terms and an ordinary-outcome verification issue.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different words and different tests: saying “Harris” at all versus saying “Coin” at least 25 times. Ordinary speech outcomes can therefore make the same-direction YES/NO hedge pay either $0 or $2, so the pair is not a reliable hedge. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; pair_findings independently flags material verification issues and missing Kalshi terms. Those checks do not resolve the outcome-definition mismatch in the supplied rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but does not say the Polymarket listed term. Kalshi’s selected Yes wins and Polymarket’s selected Yes loses. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says the Polymarket listed term but does not say “Harris.” Kalshi’s selected Yes loses and Polymarket’s selected Yes wins. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The event does not occur before May 28, 2025, but is made available after Polymarket’s stated cutoff. Kalshi’s selected Harris strike resolves No under its non-occurrence rule; the Polymarket rule states No if the event is not made available by its cutoff, but does not specify the outcome for this late-availability contingency. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** During the specified speech, Vance says “Harris” in a qualifying form, but says “Coin” fewer than 25 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified speech, Vance says “Coin” at least 25 times, but does not say “Harris” in a qualifying form. A divergence in the normal course of the event.

### Polymarket 544999 — Will JD Vance say "Coin" 35+ times during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545000 — Will JD Vance say "Coin" 50+ times during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test different words in the same broad speech, and the Polymarket market title additionally describes a 50+ count while its supplied resolution passages do not state that threshold. Thus the YES/NO hedge does not reliably offset ordinary speech outcomes. The independent outcome_verification reports timing as unverified and side mapping as unverified, with passed null; pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material. Those checks reinforce that equivalence is not established, while the substantive mismatch between the markets supports Blocking. The listed cancellation/nonoccurrence clauses are captured in the venue fields; they do not create an additional divergence here because both selected YES sides resolve No when the event is unavailable by the stated cutoff.

**Model review 2 — proposed tier: Material.**

These YES outcomes test different speech content: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 50 times. Ordinary speech can therefore produce either YES/NO mismatch, so the pair is not a reliable $1 hedge. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and unverified ordinary-outcome checks as Material. The cancellation clauses do not create a payout mismatch for these selected YES outcomes: both rules resolve their selected YES to No in the stated non-occurrence/cancellation contingencies.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address at the Bitcoin 2025 Conference, Video of the event is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** During the address, Vance says “Harris” but does not say the listed Polymarket term at all. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified appearance, Vance says “Harris” but says “Coin” fewer than 50 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified appearance, Vance says “Coin” at least 50 times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545001 — Will JD Vance say "Trump" 10+ times during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

Blocking: the selected YES outcomes concern different words, and the Polymarket title additionally requires “Trump” 10+ times while Kalshi asks whether “Harris” is said at all. Ordinary speech outcomes can therefore make both selected YES contracts pay or only Polymarket YES pay, so holding YES on Kalshi and NO on Polymarket does not reliably return exactly $1. The supplied outcome-verification checks also leave timing and side mapping unverified, and pair_findings independently flags missing terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Material.**

The pair is not equivalent: Kalshi’s selected YES concerns saying “Harris,” while Polymarket’s title asks whether Vance says “Trump” 10+ times. The supplied Polymarket rule passages refer only to the “listed term” and do not independently state that term or its count, so those details are not represented as passage-supported field values. Ordinary speech content can therefore make the selected YES contracts pay differently, defeating the same-direction hedge. The independent outcome-verification record leaves timing and side mapping unverified, and the pair findings flag missing frozen terms and an unverified ordinary-outcome check; these reinforce a Material tier.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** During the specified speech, Vance says “Harris” in a qualifying form but says “Trump” fewer than 10 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified speech, Vance says “Trump” 10 or more times but does not say “Harris” in a qualifying form. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified speech Vance says “Harris,” but says “Trump” fewer than 10 times (using the Polymarket market title’s stated question). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified speech Vance says “Trump” at least 10 times but never says “Harris.” A divergence in the normal course of the event.

### Polymarket 545002 — Will JD Vance say "Million", "Billion", and/or "Trillion" 5+ times during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test different speech content: Kalshi tests whether Vance says “Harris,” while Polymarket tests whether he says one of its listed terms at the stated frequency. They can both resolve YES or both resolve NO in ordinary speech outcomes, so holding YES on one and NO on the other is not a reliable $1 hedge. The event-not-occurring/cancellation clauses do not repair that mismatch: for these selected markets, the stated event-absence contingencies resolve both YES contracts NO. The timing and evidence-source details also differ, but the principal issue is the distinct outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected outcomes are not equivalent: Kalshi tests whether Vance says “Harris,” while Polymarket tests whether he says listed term(s) during the event (the market title also states a 5+ count). For example, he could say “Harris” but none of the Polymarket listed terms, producing a non-$1 combined payout on the same-direction YES/NO hedge. The event-cancellation/non-occurrence terms are different but do not themselves create a reported divergence here because they resolve both selected YES sides to No. The supplied independent checks also report timing and side mapping as unverified, and pair_findings flags missing Kalshi terms and outcome verification as Material; these checks do not establish that the outcomes are identical.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different deadline_utc.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** During the specified appearance, Vance says “Harris” but does not satisfy Polymarket's listed-term condition (for example, he does not say any listed term five or more times). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified appearance, Vance satisfies Polymarket's listed-term condition but does not say “Harris.” A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified speech, Vance says “Harris” but says none of the listed Polymarket terms. Kalshi YES resolves Yes and Polymarket YES resolves No; the same-direction YES/NO hedge therefore pays 2.00 in total. A divergence in the normal course of the event.

### Polymarket 545003 — Will JD Vance say "Inflation" 3+ times during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The markets do not define the same event outcome: Kalshi Yes concerns saying “Harris,” while Polymarket Yes concerns saying “Inflation” at least three times. In ordinary speech outcomes, either selected Yes can pay while the other does not, so holding Kalshi Yes against Polymarket No does not reliably produce exactly $1. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified and its evidence does not reconcile the different outcome definitions in the supplied market titles and rules. The cancellation/nonoccurrence clauses are also distinct in wording and cutoff, though the stated failure outcomes are No for these selected Yes contracts.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says a listed term. The Polymarket market title identifies “Inflation” and “3+ times,” but the supplied rule passages do not state those details, so they cannot be extracted as supported rule fields here. Even on an ordinary completed speech, one condition can be met while the other is not, breaking the same-direction hedge. The independent checks reinforce this concern: outcome_verification reports side_mapping as unverified, and pair_findings flags both missing terms and outcome verification as Material. The supplied cancellation/non-availability clauses do not themselves create a divergence when both contracts resolve NO on their selected YES sides.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Inflation” fewer than three times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Inflation” at least three times but does not say “Harris.” A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** In the speech, Vance says “Harris” but does not say the term required for Polymarket YES. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** In the speech, Vance says the term required for Polymarket YES but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545004 — Will JD Vance say "Reserve" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

Blocking: the selected YES outcomes test different words—“Harris” on Kalshi and “Reserve” on Polymarket—so their results can diverge in ordinary speech outcomes, rather than providing complementary exposure to the same event. The supplied independent checks also flag the side mapping as unverified and the referenced Kalshi terms as missing; those checks do not establish equivalence. The event date aligns, but that does not cure the outcome-definition mismatch.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Reserve.” In an ordinary speech, either term can be said without the other, so the same-direction YES/NO hedge can fail to total $1. The supplied outcome_verification reports timing as passing but side_mapping as unverified; the independent pair_findings also flag terms_missing and outcome_verification as Material. The cancellation/nonoccurrence clauses are separately captured, and both resolve the selected YES side to NO under their stated contingencies.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** During the specified speech, Vance says “Harris” but does not say “Reserve.” A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified speech, Vance says “Reserve” but does not say “Harris.” A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified event speech, Vance says “Reserve” but does not say “Harris.” A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified event speech, Vance says “Harris” but does not say “Reserve.” A divergence in the normal course of the event.

### Polymarket 545005 — Will JD Vance say "Decentralized" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test different words: Kalshi tests “Harris,” while Polymarket tests “Decentralized.” Thus an ordinary speech can make one YES and the other NO, so holding Kalshi YES with Polymarket NO is not a reliably offsetting hedge. The cancellation/unavailability clauses both resolve the selected YES to No and do not themselves create a payout divergence. The supplied outcome_verification reports “identical,” but its timing check is unverified and side mapping is unverified; pair_findings independently flags terms_missing and outcome_verification as Material. Those checks do not reconcile the different terms stated in the supplied market texts.

**Model review 2 — proposed tier: Blocking.**

The selected outcomes concern different words: Kalshi YES is about saying “Harris,” while Polymarket YES is about saying “Decentralized.” In an ordinary speech, either word can be said without the other, so the same-direction YES/NO hedge can pay either $0 or $2 rather than reliably $1. Independently, the supplied outcome_verification reports timing as unverified and side mapping as unverified, and pair_findings flags missing Kalshi terms and ordinary-outcome verification as Material; those checks reinforce rather than replace the direct mismatch in the supplied rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Event video is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but does not say “Decentralized.” A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Decentralized” but does not say “Harris.” A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address Vance says “Harris” but does not say “Decentralized.” A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified appearance Vance says “Decentralized” but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545006 — Will JD Vance say "Biden" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545007 — Will JD Vance say "David Sacks" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545008 — Will JD Vance say "Tariff" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545009 — Will JD Vance say "China" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545010 — Will JD Vance say "Gold" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545011 — Will JD Vance say "Bank" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545012 — Will JD Vance say "Dinner" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545013 — Will JD Vance say "Free speech" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545014 — Will JD Vance say "Blockchain" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545015 — Will JD Vance say "Fund" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.

### Polymarket 545016 — Will JD Vance say "AI" or "Artificial Intelligence" during Bitcoin 2025 appearance on May 28?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test unrelated speech conditions: Kalshi asks whether Vance says “Harris,” while Polymarket asks whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both selected YES contracts pay 1 or both pay 0, so the same-direction YES/NO hedge does not reliably pay exactly $1. There is also a separate video-availability contingency: Polymarket explicitly resolves No if the event is not made available by its deadline, while Kalshi permits transcript-based resolution if video consensus cannot be reached. The supplied outcome_verification calls the relationship identical but leaves side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks do not overcome the divergence evident in the supplied outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns whether Vance says “Harris,” while Polymarket concerns whether he says “Coin” at least 35 times. Ordinary speech outcomes can therefore make both YES contracts pay or neither pay, so holding YES on one venue and NO on the other does not reliably return $1. The cancellation/non-occurrence terms do not cure this mismatch. The supplied outcome_verification labels the relationship identical, but its side mapping is unverified; the supplied pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Video of the Keynote Address, Video of the event is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Harris” during the Keynote Address, and he says “Coin” fewer than 35 times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The scheduled appearance occurs, Vance says “Coin” at least 35 times, and he does not say “Harris” during the Keynote Address. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The appearance occurs, but its video is not made available by Polymarket’s deadline; Kalshi’s video consensus cannot be reached and transcript evidence supports that Vance said “Harris.” rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Harris” but says “Coin” fewer than 35 qualifying times. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** During the specified address, Vance says “Coin” at least 35 qualifying times but does not say “Harris.” A divergence in the normal course of the event.


## 17. KXCABOUT-29-SB

**Kalshi market:** Will Scott Bessent be the first person to leave the Trump Cabinet?

**Your initial decision:** rejected.

**Your initial reason:** If Bessent is first among Polymarket’s listed individuals during 2025, that candidate resolves Yes. But a departure outside 2025, or an earlier departure by someone included in only one market’s Cabinet definition, could produce different outcomes. The supplied rules do not establish whether any such scenario occurred.

### Polymarket 564396 — Will Scott Bessent be the first to leave the Trump Cabinet in 2025?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The contracts are similar in their basic first-to-leave structure, but they are not outcome-equivalent. Polymarket has an explicit 2025 cutoff while the supplied Kalshi rules state no corresponding cutoff. The covered office sets also differ: Polymarket includes the Vice President and excludes OSTP, while Kalshi's stated set includes OSTP and does not list the Vice President. Those differences can make the selected YES outcomes disagree in ordinary event scenarios. The supplied outcome_verification independently marks timing unverified, and pair_findings independently flags the pair as Material because terms are missing and an ordinary-outcome check could not be verified.

**Model review 2 — proposed tier: Material.**

The markets are not equivalent: Polymarket has an explicit 2025 cutoff, includes the Vice President, and excludes OSTP, while Kalshi gives no calendar-year cutoff, includes OSTP, and excludes death as a qualifying departure. These differences can make the selected YES outcomes disagree in ordinary event sequences, so the same-direction YES/NO hedge can pay either $0 or $2 rather than exactly $1. The supplied outcome-verification record also marks timing unverified and side mapping unverified, and its pair findings identify material verification concerns.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Trump administration, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** No one leaves by Polymarket's December 31, 2025 deadline, but Scott Bessent is the first included Kalshi Cabinet member to leave or announce that he will leave after that cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Vice President leaves first, before Scott Bessent, and Bessent later leaves before Polymarket's 2025 deadline; no other Kalshi-included person leaves first. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The OSTP Director leaves first, before Scott Bessent, and Bessent later leaves before Polymarket's 2025 deadline; no other Polymarket-included person leaves first. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Bessent is the first qualifying Kalshi Cabinet member to announce or make a departure, but the announcement or departure occurs after December 31, 2025, 11:59 PM ET. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The OSTP Director leaves first, and Bessent subsequently leaves during 2025 before any other person included by both markets leaves. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Vice President leaves first, and Bessent subsequently leaves during 2025 before any other person included by both markets leaves. A divergence in the normal course of the event.


## 18. KXCANADAPM-45-BQ

**Kalshi market:** Will  win the Canadian Prime Ministry?

**Your initial decision:** rejected.

**Your initial reason:** Multiple contracts needed to form equivalent contract

### Polymarket 516767 — Will Pierre Poilievre be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament belongs to the Bloc Québécois, while Polymarket tests whether Pierre Poilievre is the next Prime Minister following the election and excludes interim or caretaker Prime Ministers. Either selected YES can therefore differ in an ordinary outcome, causing the same-direction YES/NO hedge to pay less or more than $1. The Polymarket no-Prime-Minister deadline also has no stated counterpart in the Kalshi terms. The supplied outcome_verification marks timing and side mapping unverified, and pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a Bloc Québécois member, while Polymarket tests whether Pierre Poilievre becomes the next Prime Minister. Either selected outcome can occur without the other, so the same-direction YES/NO hedge can pay $0 or $2 rather than exactly $1 in ordinary outcomes. Polymarket also expressly excludes interim/caretaker Prime Ministers and has a no-appointment deadline, while Kalshi's provided text does not state matching provisions. The supplied outcome_verification is unverified on timing and side mapping, and pair_findings separately flags material terms and outcome-verification concerns; these checks reinforce, but do not replace, the rule-based comparison.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The first Prime Minister for the 45th Parliament is a Bloc Québécois member who is not Pierre Poilievre. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Pierre Poilievre becomes the next Prime Minister following the election, and the first Prime Minister for the 45th Parliament is not a Bloc Québécois member. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Pierre Poilievre becomes the next Prime Minister following the election, and the first Prime Minister for the 45th Parliament is not a member of the Bloc Québécois Party. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The first Prime Minister for the 45th Parliament is a member of the Bloc Québécois Party, and that Prime Minister is not Pierre Poilievre. A divergence in the normal course of the event.

### Polymarket 516768 — Will Chrystia Freeland be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The YES outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a Bloc Québécois member, while Polymarket tests whether Freeland is the next Prime Minister following the election and excludes interim/caretaker officeholders. Ordinary outcomes can therefore make the selected YES payouts differ, so the same-direction YES/NO hedge can pay a total other than $1. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; pair_findings also flags missing frozen terms and ordinary-outcome verification as Material. Those independent checks do not establish equivalence.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a Bloc Québécois member, while Polymarket tests whether Chrystia Freeland is the next Prime Minister following the election. Thus ordinary candidate outcomes can make the paired YES/NO hedge pay either $0 or $2 rather than $1. The Polymarket caretaker exclusion and its explicit no-appointment deadline add terms not shown in Kalshi’s cited rule. Independently, the supplied outcome_verification marks timing and side mapping unverified, and pair_findings flags missing Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the Material tier.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Material):** A non-Bloc Québécois person other than Freeland becomes the first Prime Minister for the 45th Parliament. Kalshi YES is false and Polymarket YES is false. The judge reported a divergence whose stated payouts do not differ.
- **divergence_normal_course (Blocking):** Freeland becomes the next Prime Minister following the election, and she is not a member of the Bloc Québécois Party. Kalshi YES is false and Polymarket YES is true. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Bloc Québécois member becomes the first Prime Minister for the 45th Parliament, while the next non-caretaker Prime Minister is not Freeland—for example, Freeland serves only as an interim/caretaker Prime Minister before another person is instated. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chrystia Freeland is instated as the next Prime Minister following the election, and she is not a member of the Bloc Québécois Party. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Bloc Québécois member other than Chrystia Freeland is instated as the first Prime Minister for the 45th Parliament following the election. A divergence in the normal course of the event.

### Polymarket 516769 — Will Mark Carney be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets test different propositions: Kalshi asks whether the first Prime Minister for the 45th Parliament belongs to the Bloc Québécois, while Polymarket asks whether Mark Carney is the next Prime Minister. Those outcomes are not complements, so holding YES on Kalshi and NO on Polymarket does not reliably pay exactly $1. The supplied outcome-verification record labels the relationship identical, but its timing and side-mapping checks are unverified; the pair findings also flag material terms and verification issues.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes do not describe the same event: Kalshi tests whether the first Prime Minister for the 45th Parliament is a Bloc Québécois member, while Polymarket tests whether Mark Carney is the next Prime Minister following the election and excludes interim/caretaker Prime Ministers. These definitions can diverge in ordinary outcomes, producing a total hedge payout of either 0 or 2 rather than 1. The supplied verification record also leaves timing and side mapping unverified, and reports missing frozen Kalshi terms; these are independent reasons not to treat the pair as equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Mark Carney is the next Prime Minister following the election, and the first Prime Minister for the 45th Parliament is not a Bloc Québécois member. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Bloc Québécois member is the first Prime Minister for the 45th Parliament, and that person is not Mark Carney. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Mark Carney is instated as the next Prime Minister following the election, and is the first Prime Minister for the 45th Parliament; he is not a member of the Bloc Québécois Party. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Bloc Québécois member is the first Prime Minister for the 45th Parliament, and Mark Carney is not the next Prime Minister following the election. A divergence in the normal course of the event.

### Polymarket 516770 — Will Jagmeet Singh be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

These are not equivalent outcomes: Kalshi YES concerns a first Prime Minister who is a Bloc Québécois member, while Polymarket YES specifically requires Jagmeet Singh to be the next Prime Minister. A Bloc member other than Singh becoming Prime Minister makes the selected YES sides pay 1 and 0, respectively, so a YES/NO hedge can return 2 rather than 1. Polymarket also excludes interim/caretaker Prime Ministers and has an explicit no-appointment deadline, while Kalshi's supplied rule does not specify those treatments. The supplied outcome_verification reports timing as unverified and side mapping as unverified, and pair_findings flags missing Kalshi terms and ordinary-outcome verification; those checks do not establish equivalence.

**Model review 2 — proposed tier: Material.**

The outcomes are materially different despite the supplied outcome-verification record labeling the relationship identical: Kalshi tests whether the first Prime Minister for the 45th Parliament is a Bloc Québécois member, while Polymarket tests whether Jagmeet Singh is the next Prime Minister and excludes interim/caretaker officeholders. Thus ordinary appointments of a different person can make the selected YES payouts diverge. Polymarket also has an explicit no-appointment deadline absent from the Kalshi evidence. The independent verification checks mark timing and side mapping unverified, and the pair findings independently flag missing terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A member of the Bloc Québécois Party other than Jagmeet Singh becomes the first Prime Minister for the 45th Parliament. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No next Prime Minister of Canada is instated by the stated December 31, 2025, 11:59 PM ET cutoff, while the first Prime Minister for the 45th Parliament is a Bloc Québécois member other than Singh. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** A Bloc Québécois member other than Jagmeet Singh is instated as the first Prime Minister for the 45th Parliament. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Jagmeet Singh is instated as the next Prime Minister following the election, and the first Prime Minister for the 45th Parliament is not a Bloc Québécois member. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No next Prime Minister is instated by the Polymarket deadline, and a Bloc Québécois member is subsequently instated as the first Prime Minister for the 45th Parliament. rare_probability is not set (TODO: team decision).

### Polymarket 516771 — Will Justin Trudeau be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

These are not equivalent YES events: Kalshi asks whether the first Prime Minister for the 45th Parliament is a Bloc Québécois member, while Polymarket asks whether Justin Trudeau is the next Prime Minister. A non-Trudeau Bloc Prime Minister makes the selected YES payouts differ in one direction; Trudeau as a non-Bloc Prime Minister makes them differ in the other. Polymarket also excludes interim/caretaker Prime Ministers and has an explicit no-result deadline, while Kalshi's supplied rules state no corresponding treatment. The supplied outcome_verification marks timing and side mapping unverified, and pair_findings independently rates missing terms and outcome verification Material; these checks do not establish equivalence. The substantive mismatch warrants Blocking.

**Model review 2 — proposed tier: Blocking.**

These are not equivalent outcomes: Kalshi asks whether the first Prime Minister for the 45th Parliament is a Bloc Québécois member, while Polymarket asks whether Justin Trudeau is the next Prime Minister after the election. In ordinary outcomes where one condition is true and the other false, the same-direction YES/NO hedge does not total $1. Polymarket also expressly excludes interim or caretaker Prime Ministers and has a no-payout-to-Yes deadline rule if no next Prime Minister is instated by its stated cutoff; Kalshi's supplied terms do not specify corresponding provisions. The independent outcome verification does not verify timing or side mapping, and the pair findings identify missing frozen terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The first Prime Minister for the 45th Parliament is a Bloc Québécois member other than Justin Trudeau. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Justin Trudeau is the next Prime Minister following the election and is not a member of the Bloc Québécois Party. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No next Prime Minister of Canada is instated by December 31, 2025, 11:59 PM ET. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** A Bloc Québécois member becomes the first Prime Minister for the 45th Parliament, and that person is not Justin Trudeau. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Justin Trudeau becomes the next Prime Minister following the election, and the first Prime Minister for the 45th Parliament is not a Bloc Québécois member. A divergence in the normal course of the event.


## 19. KXCANCONSEATS-25-109.5

**Kalshi market:** between 100 to 119 Conservative seats won?

**Your initial decision:** capped.

**Your initial reason:** If the election results are available in the ordinary course, YES corresponds to the same 100–119-seat range in both markets. If the Polymarket results-unknown-by-deadline condition applies, its fallback could differ from Kalshi’s resolution.

### Polymarket 528703 — Will the Conservatives win between 100-119 seats in the next Canadian Election?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The stated election and party seat-count subject are aligned, but the supplied Poly passages do not establish its exact selected seat bucket, while Kalshi gives a 100–119-seat condition. Their settlement sources and evidence standards also differ: CBC for Kalshi versus consensus credible reporting, with Elections Canada used by Poly in ambiguity. Poly additionally specifies a half payout if results are not known by its cutoff, while the supplied Kalshi rules state no corresponding contingency. The independent outcome-verification evidence reports the pair as identical, but its operator, bucket, and side-mapping checks are unverified; the pair findings also flag missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Material.**

Material: the supplied Kalshi rule gives a 100–119-seat affirmative bucket and names CBC, while the supplied Polymarket rules do not state the affirmative bucket and instead specify a 50-50 payout if results are still unknown at its explicit cutoff. The potential cutoff divergence is therefore material. The independent outcome-verification record also leaves the operator, strike, bucket, and side mapping unverified, and pair_findings flags missing Kalshi product terms and unverified ordinary-outcome checks. No opposite-direction pair was supplied.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** At settlement, CBC reports 119 Conservative seats while the consensus of credible reporting used by Polymarket reports 120, with no ambiguity that invokes the Elections Canada fallback. Kalshi's 100–119 condition is YES and the Polymarket selected outcome is NO. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** Election results are not known by December 31, 2025, 11:59 PM ET, but CBC has reported a Conservative seat count of 110 for the election, so the Kalshi YES condition is met. rare_probability is not set (TODO: team decision).
- **judge_disagreement (Material):** The two judge runs reached different tiers (Blocking, Material).


## 20. KXCANCONSEATS-25-144.5

**Kalshi market:** between 140 to 149 Conservative seats won?

**Your initial decision:** capped.

**Your initial reason:** If the results are known, both markets’ YES outcomes correspond to 140–149 Conservative seats. If results are not known by Polymarket’s deadline, that market resolves 50-50; the supplied Kalshi rules do not specify the corresponding outcome.

### Polymarket 528705 — Will the Conservatives win between 140-149 seats in the next Canadian Election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Polymarket rules specify a 50-50 payout if results are not known by their stated cutoff, while the Kalshi rules provide no corresponding fallback. That creates a concrete payout divergence if results remain unknown at the cutoff and are later established in the Kalshi bucket. Also, the supplied Polymarket rule passages do not state the target seat range, so the ordinary-outcome equivalence is not fully supported by the rules evidence.

**Model review 2 — proposed tier: Material.**

The ordinary seat-count outcome is intended to match, but Polymarket expressly pays 50-50 if election results are not known by its stated cutoff, while the supplied Kalshi rules provide no corresponding fallback. In a delayed-results scenario, the venues can therefore pay differently. The outcome-verification record also leaves the operator, bucket, and side mapping unverified for Polymarket, and the pair findings flag missing Kalshi terms; these are verification limitations, not accepted-policy differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** Election results are not known by December 31, 2025, 11:59 PM ET, but are later established to show that the Conservative Party won 140–149 seats. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** Election results are not known by December 31, 2025, 11:59 PM ET, but CBC subsequently reports a Conservative seat count of 145. Kalshi YES then pays on the stated seat-count condition; Polymarket YES pays its explicit 50-50 fallback. rare_probability is not set (TODO: team decision).


## 21. KXCANCONSEATS-25-154.5

**Kalshi market:** between 150 to 159 Conservative seats won?

**Your initial decision:** capped.

**Your initial reason:** If the results are known, both markets’ YES outcomes correspond to 150–159 Conservative seats. If results are not known by Polymarket’s deadline, that market resolves 50-50; the supplied Kalshi rules do not specify the corresponding outcome.

### Polymarket 528706 — Will the Conservatives win between 150-159 seats in the next Canadian Election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

Material: the supplied Polymarket rule passages do not state the selected YES bucket, so its outcome test cannot be verified against Kalshi’s 150–159-seat bucket. The venues also name different controlling settlement sources, and Polymarket has an explicit 50-50 fallback if results are not known by its deadline while Kalshi’s supplied rules state no corresponding fallback. The evidence does not establish a concrete payout divergence for those differences, so none is asserted.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.


## 22. KXCANGREENSEATS-25-0.0

**Kalshi market:** between 0 to 0 Green Party seats won?

**Your initial decision:** capped.

**Your initial reason:** The same election yields zero Green Party seats and results are known in time: both markets’ YES conditions align. If results are still unknown at Polymarket’s stated deadline, its 50-50 fallback may differ from the Kalshi settlement.

### Polymarket 529258 — Will the Green Party win 0 seats in the next Canadian Election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The stated seat-count outcome appears aligned, but equivalence is not established: Polymarket explicitly pays 50-50 if results are not known by its stated deadline, while the supplied Kalshi rules provide no corresponding contingency payout. In that contingency the Polymarket YES payout is specified, but the Kalshi YES payout—and therefore whether the hedge total differs from $1—cannot be determined from the supplied rules. Independent outcome-verification check: the supplied verifier reports operator, strike, bucket, and side mapping as unverified, with units and timing passing. Independent pair-finding check: it flags missing frozen Kalshi product terms and the unverified outcome comparison as Material.

**Model review 2 — proposed tier: Material.**

The stated seat-count outcomes appear aligned, but the terms do not establish full equivalence. Polymarket explicitly pays 50-50 if results are not known by its stated cutoff, while Kalshi's supplied rules state no corresponding fallback. The independent verification record also leaves the Polymarket operator, strike, bucket, and side mapping unverified, and pair findings flag missing frozen Kalshi product terms. These uncertainties warrant a Material tier rather than treating the pair as equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** The election results are not known by December 31, 2025, 11:59 PM ET. A payout in this situation is not determined by the rules.
- **divergence_exceptional (Material):** The election results are not known by December 31, 2025, 11:59 PM ET, triggering Polymarket's 50-50 resolution, while the supplied Kalshi terms state no result-unknown fallback. A payout in this situation is not determined by the rules.


## 23. KXAOCENDORSE-25-BLAN

**Kalshi market:** Who will AOC endorse for Mayor?

**Your initial decision:** rejected.

**Your initial reason:** Different timelines allow for different outcomes

### Polymarket 546087 — Will Alexandria Ocasio-Cortez endorse Brad Lander?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets share the selected candidate and the stated first-ranked rule for multiple endorsements, but their event definitions are not identical: Kalshi resolves YES if AOC endorses Lander for Mayor in 2025, whereas Polymarket concerns her first individual endorsement and has an explicit June 23 cutoff after which no endorsement resolves to “No one.” AOC could first endorse someone else (or make no endorsement by the Polymarket cutoff) and later endorse Lander during 2025, producing different YES outcomes and a non-$1 combined hedge payout. The provided outcome_verification itself reports timing unverified and side mapping unverified; pair_findings independently flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Material.**

The core endorsement and multiple-candidate ranking terms substantially align. However, Polymarket has an explicit June 23, 2025 cutoff and resolves to "No one" if no individual has been endorsed by then, while Kalshi's cited rule defines a 2025 endorsement outcome without the corresponding cutoff or no-endorsement fallback. A later 2025 endorsement can therefore produce different YES outcomes and make the same-direction YES/NO hedge pay $2 rather than $1. The independent outcome-verification record reports timing as unverified and side mapping as unverified; the pair findings also identify missing Kalshi terms and rate the verification issue Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Alexandria Ocasio-Cortez, Axios, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** AOC first endorses a candidate other than Lander (or has made no endorsement by the stated Polymarket cutoff), then endorses Lander for Mayor later in 2025. Kalshi's YES criterion is met; Polymarket's first-endorsement result is not Lander, or its no-endorsement-by-cutoff fallback applies. With the same-direction hedge of Kalshi YES and Polymarket NO, the selected-side YES payouts sum to 2.00. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** AOC has not endorsed anyone by June 23, 2025, 11:59 PM ET, but endorses Brad Lander for Mayor later in 2025. Kalshi's 2025 YES condition is met; Polymarket resolves to "No one" at its earlier cutoff. A divergence in the normal course of the event.


## 24. KXCABOUT-29-TG

**Kalshi market:** Will Tulsi Gabbard be the first person to leave the Trump Cabinet?

**Your initial decision:** rejected.

**Your initial reason:** Different timings for the contracts can lead to different results

### Polymarket 564412 — Will Tulsi Gabbard be the first to leave the Trump Cabinet in 2025?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: the Polymarket rules explicitly include the Vice President and exclude the Director of OSTP, while the Kalshi roster does not include the Vice President and does include OSTP. Polymarket also has an explicit 2025 cutoff and an immediate resolution rule for a qualifying announcement, while the supplied Kalshi rules state no corresponding deadline. The independent outcome_verification check leaves timing and side mapping unverified, and pair_findings independently marks both missing Kalshi terms and outcome verification as Material. These differences can produce mismatched selected-side payouts, so the hedge is not equivalent.

**Model review 2 — proposed tier: Material.**

The two YES outcomes are not equivalent: the Polymarket definition includes the Vice President but excludes OSTP, while Kalshi’s stated Cabinet definition excludes the Vice President and includes OSTP. Polymarket also has an explicit 2025 cutoff, while no corresponding cutoff is stated in the Kalshi rules. These differences permit ordinary events in which the selected YES contracts settle oppositely. The supplied independent checks also report that timing and side mapping are unverified, and pair_findings flags missing frozen Kalshi terms and an unverified ordinary-outcome check.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Trump administration, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Vice President leaves before Tulsi Gabbard, and Tulsi is the first person to leave among the people covered by Kalshi's stated Cabinet roster. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Director of OSTP leaves before Tulsi Gabbard, and Tulsi is the first person to leave among the people included in Polymarket's defined Cabinet. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No one leaves by the Polymarket cutoff, and Tulsi Gabbard is the first qualifying person to leave after December 31, 2025. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The Vice President leaves before Tulsi Gabbard, and Gabbard later becomes the first person in Kalshi’s defined Cabinet to leave. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Director of OSTP leaves before Tulsi Gabbard, and Gabbard later becomes the first person in Polymarket’s defined Cabinet to leave. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** No one leaves by the Polymarket deadline in 2025; Tulsi Gabbard is the first qualifying Kalshi Cabinet member to leave in 2026. A divergence in the normal course of the event.


## 25. KXCANADAPM-45-L

**Kalshi market:** Will  win the Canadian Prime Ministry?

**Your initial decision:** rejected.

**Your initial reason:** Requires purchasing multiple contracts in order to create the same outcome

### Polymarket 516767 — Will Pierre Poilievre be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is Liberal, while Polymarket tests whether that next Prime Minister is Pierre Poilievre. A Liberal who is not Poilievre can produce Kalshi YES and Polymarket NO; Poilievre becoming Prime Minister can produce Kalshi NO and Polymarket YES. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; its pair_findings also flag missing frozen Kalshi terms and material verification concerns. Those independent checks reinforce a Material tier rather than establishing equivalence.

**Model review 2 — proposed tier: Material.**

Material: the selected YES outcomes test different things—whether the first Prime Minister for the 45th Parliament is Liberal, versus whether Pierre Poilievre is the next Prime Minister. Ordinary outcomes can therefore make the two YES contracts disagree, causing the same-direction YES/NO hedge to pay either $0 or $2 rather than exactly $1. Polymarket also has an explicit no-instated-PM deadline and excludes interim/caretaker PMs, while the supplied Kalshi clauses do not specify matching terms. Independently, outcome_verification reports timing and side mapping as unverified and passed=null; pair_findings independently flags missing frozen terms and ordinary-outcome verification as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Pierre Poilievre becomes the next Prime Minister of Canada and is the first Prime Minister for the 45th Parliament. He is not a member of the Liberal Party. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Liberal Party member other than Pierre Poilievre becomes the first Prime Minister for the 45th Parliament and is instated as the next Prime Minister of Canada. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Pierre Poilievre becomes the next Prime Minister following the election, and he is not a Liberal Party member. Kalshi YES is false while Polymarket YES is true. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Liberal other than Pierre Poilievre becomes the first Prime Minister for the 45th Parliament, and is the next Prime Minister following the election. A divergence in the normal course of the event.

### Polymarket 516768 — Will Chrystia Freeland be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the selected outcomes are not equivalent. Kalshi tests whether the first Prime Minister for the 45th Parliament is Liberal, while Polymarket tests whether Freeland is the next Prime Minister, excludes interim/caretaker officeholders, and has an explicit no-result deadline. An ordinary outcome in which another Liberal becomes Prime Minister can therefore make both selected YES contracts pay, so the same-direction YES/NO hedge does not net to $1. The supplied outcome_verification labels the pair identical, but its timing and side-mapping checks are unverified; pair_findings also flags missing Kalshi terms and unverified ordinary-outcome checks. Those independent checks do not resolve the substantive differences in the quoted rules.

**Model review 2 — proposed tier: Material.**

The definitions are materially different: Kalshi tests whether the first Prime Minister for the 45th Parliament is a Liberal, while Polymarket tests whether the specific person Chrystia Freeland is the next Prime Minister and excludes interim/caretaker officeholders. For example, another Liberal becoming first Prime Minister produces Yes on Kalshi and No on Polymarket, so the same-direction YES/NO hedge can pay 2 rather than 1. The explicit Polymarket deadline creates an additional timing distinction. The independent outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A Liberal other than Chrystia Freeland becomes the first Prime Minister for the 45th Parliament, and that person is the next Prime Minister following the election. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No next Prime Minister is instated by the Polymarket deadline, but afterward the first Prime Minister for the 45th Parliament is instated and is a Liberal. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Following the election, a Liberal Party member other than Chrystia Freeland becomes the first Prime Minister for the 45th Parliament, and Freeland is not the next Prime Minister. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** Freeland serves only as an interim or caretaker first Prime Minister for the 45th Parliament, and a different person becomes the next non-caretaker Prime Minister. rare_probability is not set (TODO: team decision).

### Polymarket 516769 — Will Mark Carney be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes test different conditions: Kalshi tests whether the first Prime Minister for the 45th Parliament is Liberal, while Polymarket tests whether Mark Carney is the next Prime Minister following the election and excludes interim or caretaker Prime Ministers. Thus an ordinary outcome in which another Liberal becomes Prime Minister can make the two selected YES contracts disagree, so the same-direction YES/NO hedge can pay more or less than $1 in total. Independently, the supplied outcome_verification marks timing and side mapping unverified, and pair_findings identifies missing Kalshi terms and unverified ordinary-outcome checks; these checks reinforce that equivalence is not established.

**Model review 2 — proposed tier: Material.**

The YES definitions are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a Liberal, while Polymarket tests whether Mark Carney is the next Prime Minister following the election and excludes interim or caretaker Prime Ministers. Thus a different Liberal can make Kalshi YES and Polymarket NO; the caretaker exclusion can also produce the reverse. Polymarket additionally has an explicit no-Prime-Minister-by-deadline resolution that Kalshi's supplied terms do not specify. The independent outcome_verification reports an identical relationship but marks timing and side mapping unverified; pair_findings separately flags missing Kalshi terms and unverifiable ordinary-outcome checks as Material. The stated tie-only accepted policy does not remove these differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A Liberal other than Mark Carney becomes the next Prime Minister following the election and is the first Prime Minister for the 45th Parliament. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** A Liberal interim or caretaker Prime Minister is the first Prime Minister for the 45th Parliament, and no non-caretaker next Prime Minister is instated by the Polymarket deadline. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** A Liberal other than Mark Carney is the first Prime Minister for the 45th Parliament and is the next Prime Minister following the election. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** A non-Liberal interim or caretaker Prime Minister is the first Prime Minister for the 45th Parliament, followed by Mark Carney as the next Prime Minister following the election. rare_probability is not set (TODO: team decision).

### Polymarket 516770 — Will Jagmeet Singh be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes are different propositions: Kalshi tests whether the first Prime Minister for the 45th Parliament is a Liberal, while Polymarket tests whether Jagmeet Singh becomes the next Prime Minister. In an ordinary Liberal-PM outcome the same-direction YES/NO hedge can pay $2 total; if Singh becomes PM it can pay $0. The supplied outcome_verification labels the relationship identical, but its timing check is unverified and its side mapping is unverified; pair_findings independently flags missing Kalshi terms and an unverified ordinary-outcome check. Those checks reinforce rather than cure the substantive mismatch.

**Model review 2 — proposed tier: Material.**

The payout conditions are not equivalent: Kalshi YES turns on the first Prime Minister for the 45th Parliament being a Liberal, while Polymarket YES requires Jagmeet Singh to be the next Prime Minister following the election. A Liberal Prime Minister other than Singh is an ordinary outcome that makes both selected YES contracts pay, so the same-direction YES/NO hedge returns more than $1. Polymarket also has an explicit no-appointment deadline and excludes interim/caretaker Prime Ministers, while the supplied Kalshi text states no corresponding provisions. The independent outcome_verification reports timing as unverified and side mapping as unverified; pair_findings independently rates missing Kalshi terms and outcome verification Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The first Prime Minister for the 45th Parliament is a Liberal Party member, and that Prime Minister is not Jagmeet Singh. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Jagmeet Singh becomes the next Prime Minister following the election. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Following the election, a Liberal Party member other than Jagmeet Singh is the first Prime Minister for the 45th Parliament and the next Prime Minister of Canada. A divergence in the normal course of the event.

### Polymarket 516771 — Will Justin Trudeau be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected outcomes are not equivalent: Kalshi asks whether the first Prime Minister for the 45th Parliament is a Liberal, while Polymarket asks whether that person is Justin Trudeau and excludes interim/caretaker Prime Ministers (ak1; ap2; ap4). A different Liberal becoming the qualifying Prime Minister can therefore make Kalshi YES and Polymarket NO. The independent outcome_verification check marks timing and side_mapping unverified, and pair_findings separately flags missing terms and outcome verification as Material; these checks reinforce, but do not replace, the rule-based mismatch.

**Model review 2 — proposed tier: Material.**

The outcomes are not equivalent: Kalshi’s Yes test is whether the first Prime Minister for the 45th Parliament is Liberal, while Polymarket’s Yes test is specifically whether Justin Trudeau is next Prime Minister. A different Liberal Prime Minister can therefore make the selected YES payouts differ in an ordinary course of events. The Polymarket no-appointment deadline and caretaker exclusion are additional terms not stated in the Kalshi evidence. The supplied outcome_verification independently leaves timing and side mapping unverified, and pair_findings marks both terms_missing and outcome_verification Material. The Kalshi early-close clause is trading metadata, not a settlement deadline.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A Liberal other than Justin Trudeau becomes the first Prime Minister for the 45th Parliament, and is the next non-interim/non-caretaker Prime Minister following the election. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Liberal other than Justin Trudeau becomes the first Prime Minister for the 45th Parliament following the election. A divergence in the normal course of the event.


## 26. KXCANLIBSEATS-25-109.5

**Kalshi market:** between 100 to 119 Liberal Party seats won?

**Your initial decision:** capped.

**Your initial reason:** Outcome match but polymarket could resolve to 50/50 in case the result is not known by 31st December 2025

### Polymarket 528921 — Will the Liberals win between 100-119 seats in the next Canadian Election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

Material: the supplied Polymarket resolution passages do not establish the 100–119 seat YES bucket, while Kalshi explicitly does. In addition, Polymarket explicitly pays 50-50 if results are not known by its cutoff, and no corresponding Kalshi fallback is stated. The supplied outcome_verification flags the bucket, operator, and side mapping as unverified, and pair_findings independently flags missing terms and unverified ordinary-outcome checks; these are material uncertainties rather than proof of equivalence. CBC is Kalshi’s named settlement source, whereas Polymarket primarily uses credible-reporting consensus and only turns to Elections Canada in ambiguity.

**Model review 2 — proposed tier: Material.**

The stated subject is closely aligned, but the supplied rules do not establish the same verifiable settlement terms: Kalshi names CBC without a stated cutoff or fallback, while Polymarket uses a consensus of credible reporting, switches to Elections Canada if results are ambiguous, and pays 50-50 if results are still unknown at its explicit deadline. The Polymarket description passages also do not state the 100–119 range, leaving its selected outcome unverified from those passages. These are independent concerns reflected by the supplied outcome_verification checks (including unverified operator, bucket, and side mapping) and pair_findings (Material for terms_missing and outcome_verification). The divergences below describe contingent source disagreement and the explicit delayed-results payout, not the accepted boundary-only tie policy.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** Election results are still unknown at Polymarket's stated cutoff, but the eventual seat count is within 100–119. Polymarket then applies its stated 50-50 settlement, while Kalshi has no stated missing-results fallback and its YES condition is ultimately met. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** A disputed or changing count leaves credible reporting consensus at 100–119 seats while the count reported by CBC, Kalshi's named settlement source, is outside that range. A payout in this situation is not determined by the rules.
- **divergence_exceptional (Material):** CBC reports a Liberal seat count within 100–119, while the reporting is ambiguous and Elections Canada's official result is outside that range. Kalshi follows its named CBC settlement source; Polymarket applies its stated ambiguity rule and official result. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** CBC reports a Liberal seat count outside 100–119, while reporting is ambiguous and Elections Canada's official result is within that range. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** CBC reports a count within 100–119, but the election results remain unknown to Polymarket by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).


## 27. KXCANADAPM-45-P

**Kalshi market:** Will  win the Canadian Prime Ministry?

**Your initial decision:** rejected.

**Your initial reason:** Need to combine multiple in order to create a matching outcome

### Polymarket 516767 — Will Pierre Poilievre be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The available direction is same: Kalshi YES is paired with Polymarket NO. The contracts do not define the same event: Kalshi asks whether the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket asks whether Pierre Poilievre is the next Prime Minister following the election, excludes interim/caretaker Prime Ministers, and has a specific no-appointment deadline. Ordinary outcomes can therefore produce non-complementary YES results and a hedge total other than $1. The supplied outcome verification also leaves timing and side mapping unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks; these unresolved issues reinforce a Blocking tier.

**Model review 2 — proposed tier: Material.**

The markets are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket tests whether the next Prime Minister is Pierre Poilievre, excludes interim/caretaker Prime Ministers, and has an explicit no-result deadline. Ordinary outcomes can therefore make the YES results differ. The supplied outcome_verification independently marks timing and side mapping unverified; pair_findings independently flags missing frozen Kalshi terms and an unverified outcome check, both Material. These verification findings reinforce, but do not replace, the rules-based payout comparison.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Pierre Poilievre is the first Prime Minister for the 45th Parliament and is the next Prime Minister following the election, but is not a member of the People's Party. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A People's Party member is the first Prime Minister for the 45th Parliament, and Pierre Poilievre is not the next Prime Minister following the election. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** A People's Party member serves as the first Prime Minister for the 45th Parliament in an interim/caretaker capacity, and the next non-caretaker Prime Minister is not Pierre Poilievre. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** No next Prime Minister of Canada is instated by December 31, 2025, 11:59 PM ET. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** Pierre Poilievre becomes the next Prime Minister following the election, but is not a member of the People's Party. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A People's Party member other than Pierre Poilievre becomes the first Prime Minister for the 45th Parliament. A divergence in the normal course of the event.

### Polymarket 516768 — Will Chrystia Freeland be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket tests whether Chrystia Freeland is the next Prime Minister and excludes interim/caretaker officeholders. Either an ordinary People's Party prime minister other than Freeland or Freeland becoming Prime Minister can make the selected YES payouts differ, so the same-direction hedge can fail to return exactly $1. The supplied outcome_verification independently reports timing and side mapping as unverified, and pair_findings independently marks terms_missing and outcome_verification Material; those checks reinforce, but do not replace, the mismatch in the quoted rules.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes test different things: Kalshi asks whether the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket asks whether Chrystia Freeland is the next Prime Minister and excludes interim/caretaker officeholders. Thus YES on one does not establish YES on the other, and the proposed same-direction position does not reliably hedge. The supplied outcome_verification labels the relationship identical, but its own checks leave timing and side mapping unverified; the supplied pair_findings independently flag terms_missing and outcome_verification as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A People's Party member other than Chrystia Freeland becomes the first Prime Minister for the 45th Parliament following the election. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chrystia Freeland becomes the next Prime Minister following the election, and she is not a People's Party member. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The first Prime Minister for the 45th Parliament is a People's Party member other than Chrystia Freeland. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chrystia Freeland is the next Prime Minister following the election, but the first Prime Minister for the 45th Parliament is not a People's Party member. A divergence in the normal course of the event.

### Polymarket 516769 — Will Mark Carney be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket tests whether Mark Carney is the next Prime Minister following the election. Either ordinary outcome can make the selected YES payouts differ, so the YES/NO hedge can pay 0 or 2 rather than exactly 1. The independent outcome-verification data labels the relationship identical, but its timing and side-mapping checks are unverified; the pair findings also flag missing Kalshi terms and an unverified outcome check. Those checks do not remove the explicit outcome-definition mismatch.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not identical: Kalshi's quoted affirmative criterion is that the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket's is that Mark Carney is the next Prime Minister following the election. A People's Party member other than Carney becoming first Prime Minister yields a concrete mismatch. The supplied outcome_verification independently marks timing and side mapping unverified, and pair_findings independently flags missing Kalshi terms and unverified ordinary-outcome checks as Material. These uncertainties, together with the possibility of different affirmative outcomes, support a Material tier.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Mark Carney is the next Prime Minister following the election, but the first Prime Minister for the 45th Parliament is not a member of the People's Party. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A People's Party member is the first Prime Minister for the 45th Parliament, and Mark Carney is not the next Prime Minister following the election. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A People's Party member other than Mark Carney becomes the first Prime Minister for the 45th Parliament following the election. A divergence in the normal course of the event.

### Polymarket 516770 — Will Jagmeet Singh be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament belongs to the People's Party, while Polymarket tests whether the specific person Jagmeet Singh becomes the next Prime Minister, and excludes interim/caretaker officeholders. In ordinary outcomes these tests can disagree, so the same-direction YES/NO hedge can pay either $2 or $0 rather than exactly $1. The supplied outcome_verification reports the relationship as identical, but its timing and side-mapping checks are unverified; pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks as Material. Those checks do not resolve the substantive mismatch.

**Model review 2 — proposed tier: Blocking.**

The YES outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket tests whether Jagmeet Singh is the next Prime Minister following the election. Those distinct conditions can produce selected-side payouts of 0/1 or 1/0, so the same-direction YES/NO hedge can return 0 or 2 rather than 1. Independently, outcome_verification labels the relationship identical but leaves timing and side mapping unverified; pair_findings separately flags missing Kalshi terms and an unverified outcome check, both as Material. Those checks do not eliminate the outcome mismatch visible in the supplied clauses.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Jagmeet Singh becomes the next Prime Minister following the election, and the first Prime Minister for the 45th Parliament is not a People's Party member. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A People's Party member other than Jagmeet Singh becomes the first Prime Minister for the 45th Parliament. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** An interim or caretaker People's Party member is the first Prime Minister for the 45th Parliament, and the subsequent next Prime Minister is not Jagmeet Singh. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Jagmeet Singh becomes the next Prime Minister following the election and is the first Prime Minister for the 45th Parliament, but is not a member of the People's Party. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A People's Party member other than Jagmeet Singh becomes the first Prime Minister for the 45th Parliament, and Jagmeet Singh is not the next Prime Minister following the election. A divergence in the normal course of the event.

### Polymarket 516771 — Will Justin Trudeau be the next Canadian Prime Minister?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The YES outcomes are not equivalent: Kalshi tests whether the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket tests whether Justin Trudeau is the next Prime Minister. Either outcome can occur without the other, so the same-direction YES/NO hedge can fail to pay exactly $1 in ordinary circumstances. Polymarket also expressly excludes interim or caretaker Prime Ministers and sets a no-resolution deadline, while no corresponding terms are supplied for Kalshi. The supplied outcome_verification reports timing and side mapping as unverified, and pair_findings independently flags missing Kalshi terms and an unverified outcome check; these support a Material rather than Equivalent assessment. The accepted tie policy does not remove these differences.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes identify different conditions: Kalshi tests whether the first Prime Minister for the 45th Parliament is a People's Party member, while Polymarket tests whether Justin Trudeau is the next Prime Minister and excludes interim/caretaker officeholders. Either venue can therefore resolve YES while the other resolves NO in an ordinary political outcome, so the same-direction YES/NO hedge is not reliably complementary. The pair verification also leaves the event timing and side mapping unverified, and the supplied Kalshi evidence does not provide frozen terms beyond the cited excerpts.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC, Government of Canada is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Justin Trudeau is the next Prime Minister following the election, but the first Prime Minister for the 45th Parliament is not a People's Party member. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The first Prime Minister for the 45th Parliament is a People's Party member, but Justin Trudeau is not the next Prime Minister following the election. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Justin Trudeau is the next Prime Minister following the election, but is not a member of the People's Party. This makes the Polymarket selected YES condition true while the Kalshi selected YES condition is false. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A People's Party member is the first Prime Minister for the 45th Parliament, but Justin Trudeau is not the next Prime Minister following the election. A divergence in the normal course of the event.


## 28. KXCANLIBSEATS-25-210

**Kalshi market:** above 211 or above Liberal Party seats won?

**Your initial decision:** capped.

**Your initial reason:** Polymarket specifies a 50-50 resolution if results are not known by December 31, 2025, while the supplied Kalshi rules provide no equivalent fallback.

### Polymarket 528929 — Will the Liberals win more than 210 seats in the next Canadian Election?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the Kalshi rule specifies above 211 seats, while the supplied Polymarket resolution passages do not state a numeric threshold (despite the market title indicating more than 210). At 211 seats, the title-based thresholds would produce opposite YES outcomes and the same-direction YES/NO hedge would not return exactly $1. Polymarket also has an explicit 50-50 resolution if results remain unknown by its deadline, while the Kalshi rule gives no corresponding payout rule. The pair's outcome verification is not conclusive: operator, strike, and side mapping are unverified, and the independent pair findings flag missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Material.**

The Kalshi rule expressly requires more than 211 seats, while the Polymarket title describes more than 210 seats; at exactly 211 seats the selected YES outcomes can therefore differ. The supplied outcome-verification record also marks the operator, strike, and side mapping as unverified, and the pair findings note missing frozen Kalshi terms and unverified ordinary-outcome checks. These uncertainties make the pair materially unreliable as an exact hedge. No opposite-direction pair was proposed.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **operator_wording (Material):** The extracted operator > disagrees with the quoted wording ['>='].
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_edge (Material):** The Liberal Party wins exactly 211 seats. The Kalshi rule says above 211; the Polymarket market title says more than 210, although the supplied Polymarket resolution passages do not state that threshold. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** Election results are not known by December 31, 2025, 11:59 PM ET, triggering Polymarket's 50-50 resolution; the Kalshi rules give no payout for that contingency. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Liberal Party wins exactly 211 seats. This meets the Polymarket title's more-than-210 condition but not Kalshi's more-than-211 condition. A divergence in the normal course of the event.
- **judge_disagreement (Material):** The two judge runs reached different tiers (Material, Blocking).


## 29. KXCANNDPSEATS-25-12.5

**Kalshi market:** between 10 to 15 New Democratic Party seats won?

**Your initial decision:** capped.

**Your initial reason:** If the NDP wins 10 to 15 seats and the results are known by the Polymarket deadline, YES corresponds on both markets. If results are still unknown by that deadline, Polymarket's stated 50-50 fallback may diverge from Kalshi's stated close-after-all-seats-called procedure.

### Polymarket 529252 — Will NDP win between 10 and 15 seats in the next Canadian Election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The available Kalshi text specifies a 10–15-seat bucket but does not state endpoint inclusivity or a contingency for results that remain unavailable. Polymarket's supplied rule text gives a half-resolution if results are unknown by its explicit deadline, while the supplied passages do not independently establish its selected 10–15-seat range. A plausible late-results scenario can therefore produce a non-$1 combined payout. The independent outcome_verification reports operator, strike, bucket, timing, and side mapping as unverified, and pair_findings independently flags missing terms and unverified ordinary-outcome checks; these limitations support a Material tier. The stated boundary-only tie policy is not used as a divergence.

**Model review 2 — proposed tier: Material.**

Material: the supplied outcome_verification independently marks operator, strike, bucket, timing, and side mapping unverified, with passed set to null; pair_findings independently assigns Material for missing frozen Kalshi terms and unverified ordinary-outcome checks. The visible market titles suggest a similar seat-count bucket, but the Polymarket rule passages do not state its bounds, and its explicit 50-50 unresolved-results fallback has no matching stated Kalshi fallback. The boundary-only tie policy is not itself a divergence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** Election results are still unknown by Polymarket's December 31, 2025, 11:59 PM ET cutoff, so Polymarket resolves 50-50; subsequently CBC reports an NDP seat count outside the Kalshi 10–15-seat bucket. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** The election results are still unknown at Polymarket's December 31, 2025, 11:59 PM ET cutoff, but are later known and show the NDP won 12 seats. Kalshi's market then resolves YES after all seats are called, while Polymarket applies its stated 50-50 fallback. The same-direction hedge's selected YES and NO legs therefore pay 1.00 and 0.50, totaling 1.50. rare_probability is not set (TODO: team decision).


## 30. KXNYCMAYOR2ND-25-ZMAM

**Kalshi market:** Who will get second place in the Mayor?

**Your initial decision:** match.

**Your initial reason:** No written reason saved.

### Polymarket 551980 — Will Zohran Mamdani win second place in the 2025 NYC mayoral election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The outcome-verification record describes the outcome definitions as identical and finds their election timing consistent, but it marks selected-side mapping unverified. The pair findings also flag missing frozen Kalshi terms and unverified ordinary-outcome checks. More importantly, the supplied settlement terms differ: Kalshi lists a hierarchy of sources without specifying whether calls or official results control, while Polymarket expressly permits resolution on unanimous calls by AP, Fox News, and NBC, with official information/certification as a fallback. A unanimous early call that is later contradicted by the certified second-place vote total can therefore produce different YES payouts. This is a low-probability but payout-relevant source-stage divergence, so the same-direction pair is Material rather than Equivalent.

**Model review 2 — proposed tier: Material.**

Material: Polymarket may settle YES once AP, Fox News, and NBC all call Mamdani second, while Kalshi's source hierarchy may resolve against him based on the applicable election result. A call later contradicted by the result can therefore make both selected YES contracts pay differently, so the same-direction YES/NO hedge need not total $1. Independently, the supplied outcome_verification reports relationship “identical” but leaves side mapping unverified and passed as null; pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction tier is proposed because this pair is marked same direction.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Election Commission is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** AP, Fox News, and NBC all call Zohran Mamdani the candidate in second place, so Polymarket resolves on that consensus, but the later official/certified result identifies a different candidate as having the second most votes. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** AP, Fox News, and NBC all call Mamdani the candidate in second place, causing Polymarket to resolve YES; later, the applicable result under Kalshi's hierarchical settlement sources identifies another candidate as second place, so Kalshi resolves NO. rare_probability is not set (TODO: team decision).


## 31. KXNEXTDEF-29-SFEI

**Kalshi market:** Who will be Trump's next Secretary of Defense?

**Your initial decision:** rejected.

**Your initial reason:** None match the Kalshi contract

### Polymarket 513091 — Will Pete Hegseth be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are materially different: Kalshi is about Steve Feinberg being the next new Secretary after issuance before its much later cutoff, while Polymarket is specifically about Pete Hegseth being the first Trump candidate appointed by its June 2025 deadline. The pair's outcome verification independently flags the differing end boundaries and says the proposed ordinary outcomes differ; pair findings also identify missing frozen Kalshi terms. The supplied evidence also leaves the side mapping unverified. These differences permit ordinary scenarios in which the selected YES payouts are both 0 or both 1, so the same-direction YES/NO hedge does not reliably total $1.

**Model review 2 — proposed tier: Blocking.**

The YES outcomes do not describe the same event: Kalshi selects Steve Feinberg as the next new Secretary after issuance through its 2029 cutoff, while Polymarket selects Pete Hegseth as the first Trump candidate appointed by its June 2025 cutoff. Each can resolve YES while the other resolves NO, so a YES/NO hedge is not reliably payout-complementary. The supplied outcome_verification labels the relationship identical, but its timing check fails and side mapping is unverified; pair_findings separately identifies missing frozen Kalshi terms as Material and outcome verification as Blocking. The 60-second tolerance does not cover the distinct deadlines. No tie divergence is included because accepted_policy treats boundary-only ties as Minor.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Pete Hegseth is appointed by the Polymarket deadline and is the first Trump candidate appointed, while he is the next new Secretary after Kalshi issuance and therefore the next new Secretary is not Steve Feinberg. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** No new Secretary is appointed after Kalshi issuance before the Polymarket cutoff; after that cutoff but before January 20, 2029, Steve Feinberg is appointed as the next new Secretary. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Pete Hegseth is appointed Secretary of Defense by the Polymarket deadline, but Steve Feinberg is not the next new Secretary of Defense after issuance before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg is the next new Secretary of Defense after issuance before the Kalshi cutoff, while Hegseth is not appointed by the Polymarket deadline or another Trump candidate is appointed first. A divergence in the normal course of the event.

### Polymarket 513092 — Will Mike Waltz be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people and different timing rules: Kalshi requires Steve Feinberg to be the next new Secretary before Jan 20, 2029, while Polymarket requires Mike Waltz to be appointed by June 30, 2025 and resolves NO if another candidate is appointed first. Thus ordinary appointment scenarios can make the selected YES payouts differ, so YES on Kalshi plus NO on Polymarket does not reliably return exactly $1. The independent supplied checks also mark timing and side mapping unverified, and report Material findings for missing terms and outcome verification.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns Steve Feinberg becoming the next new Secretary of Defense in a period extending to before Jan 20, 2029, while Polymarket concerns Mike Waltz and has a June 30, 2025 cutoff. Either contract can resolve Yes while the other resolves No, so holding YES on one and NO on the other can produce a combined payout of 0 or 2 rather than exactly 1. The supplied outcome_verification independently marks timing and side mapping unverified and passed as null; pair_findings independently rates terms_missing and outcome_verification Material. Those checks reinforce, but do not replace, the mismatch evident in the rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Mike Waltz is appointed as the first Trump candidate to become Secretary of Defense by the Polymarket deadline, and is the next new Secretary after issuance. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg is appointed as the next new Secretary of Defense before Jan 20, 2029, and before Mike Waltz is appointed; this occurs by the Polymarket deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg becomes the next new Secretary after the Polymarket deadline but before Jan 20, 2029, with no Mike Waltz appointment by the Polymarket deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Waltz is not appointed by the Polymarket deadline, and Feinberg is subsequently the next new Secretary of Defense after issuance before Jan 20, 2029 (ET). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Waltz is appointed as the first Trump candidate to become Secretary of Defense by June 30, 2025, and he is not Steve Feinberg. A divergence in the normal course of the event.

### Polymarket 513093 — Will Tom Cotton be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The affirmative outcomes concern different people and materially different time rules: Kalshi is about Feinberg as the next new Secretary through Jan 20, 2029, while Polymarket is about Cotton being the first Trump candidate appointed by June 30, 2025. Either market can therefore resolve Yes while the other resolves No, producing a $0 or $2 total for the proposed YES/NO hedge. The supplied outcome-verification record calls the relationship identical but marks timing and side mapping unverified; the supplied pair findings independently rate missing terms and outcome verification Material. Those checks do not remove the rule differences evident in the market texts.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: one concerns Steve Feinberg becoming the next new Secretary of Defense before Jan 20, 2029, while the other concerns Tom Cotton being appointed by June 30, 2025, with another candidate appointed first immediately producing No. Either candidate-and-timing sequence can therefore leave the YES outcomes different, so a YES/NO hedge does not reliably pay exactly $1. This is consistent with the independent checks: outcome_verification flags the timing as unverified and the pair_findings rate the missing terms and outcome verification Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House, the Associated Press is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Steve Feinberg is the first new Secretary of Defense appointed after Kalshi issuance, and that appointment occurs by Polymarket's June 30, 2025 cutoff. Kalshi YES pays 1; Polymarket YES pays 0 because Feinberg is not Tom Cotton. The hedge legs (Kalshi YES and Polymarket NO) would total $2. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Tom Cotton is the first Trump candidate appointed by June 30, 2025, and is the next new Secretary after Kalshi issuance. Kalshi YES pays 0; Polymarket YES pays 1. The hedge legs (Kalshi YES and Polymarket NO) would total $0. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Tom Cotton is the first candidate appointed by the June 30, 2025 deadline, and later Steve Feinberg becomes the next new Secretary of Defense before Jan 20, 2029. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A candidate other than Tom Cotton is appointed first by June 30, 2025, and Steve Feinberg subsequently becomes the next new Secretary of Defense before Jan 20, 2029. A divergence in the normal course of the event.

### Polymarket 513094 — Will Mike Pompeo be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi concerns Steve Feinberg becoming the next new Secretary of Defense before Jan 20, 2029, while Polymarket concerns Mike Pompeo being the first Trump candidate appointed by June 30, 2025. For the same-direction hedge (Kalshi YES plus Polymarket NO), either a Pompeo appointment by the Polymarket deadline or a later Feinberg appointment can produce a total other than $1. The supplied outcome_verification also leaves timing and side mapping unverified, and pair_findings independently flags material verification issues.

**Model review 2 — proposed tier: Material.**

These YES outcomes are not equivalent: the Kalshi contract concerns Steve Feinberg becoming the next new Secretary after issuance through its 2029 cutoff, while Polymarket concerns Pompeo being appointed first by its June 2025 deadline. Thus ordinary appointment sequences can make the selected YES outcomes differ, so a YES/NO hedge need not total $1. The supplied independent checks also flag timing as unverified and the side mapping as unverified; pair_findings rate both missing terms and outcome verification Material. The verifier's 'identical' relationship label does not resolve those rule differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Mike Pompeo is appointed as Secretary of Defense by June 30, 2025, 11:59 PM ET, as the first Trump candidate appointed to the position. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg becomes the next new Secretary of Defense after June 30, 2025, and before Jan 20, 2029 (ET). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Pompeo is appointed first by June 30, 2025, and is the next new Secretary after issuance; Feinberg is therefore not the next new Secretary. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Feinberg becomes the next new Secretary after issuance before Jan 20, 2029, while Pompeo is not appointed first by the Polymarket deadline. A divergence in the normal course of the event.

### Polymarket 513095 — Will Christopher Miller be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are materially different: Kalshi tests whether Feinberg is the next new Secretary after issuance over a period extending to Jan 20, 2029, while Polymarket tests whether Miller is the first appointee by a June 30, 2025 deadline. The same-direction hedge therefore does not reliably offset payouts. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, and pair_findings independently assigns Material to both terms_missing and outcome_verification; neither check establishes equivalence.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people (Steve Feinberg versus Christopher Miller) and materially different time conditions: Kalshi covers the next new Secretary after Issuance until before January 20, 2029, while Polymarket requires Miller’s appointment by June 30, 2025. Either market can therefore resolve YES while the other resolves NO, so the same-direction YES/NO hedge can pay either $0 or $2 rather than exactly $1. The supplied outcome_verification also reports timing as unverified and side mapping as unverified, and pair_findings flags missing frozen terms and unverified ordinary-outcome checks; those independent checks reinforce a Blocking assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House, the Associated Press is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Christopher Miller is appointed first as Secretary of Defense by the Polymarket deadline, and is the next new Secretary after Kalshi issuance; Feinberg is not the next new Secretary before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A candidate other than Miller is appointed first by the Polymarket deadline, and Feinberg is subsequently the next new Secretary after Kalshi issuance before Jan 20, 2029. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** No Miller appointment occurs by June 30, 2025, and Feinberg becomes the next new Secretary after Kalshi issuance before Jan 20, 2029. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Christopher Miller is appointed as Secretary of Defense by the Polymarket deadline after Issuance, and is the first candidate appointed; he is not Steve Feinberg. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** No candidate is appointed by the Polymarket deadline, and Steve Feinberg becomes the next new Secretary of Defense after Issuance before January 20, 2029. A divergence in the normal course of the event.

### Polymarket 513096 — Will Robert O'Brien be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The same-direction hedge pairs Kalshi YES on Steve Feinberg becoming the next new Secretary of Defense before January 20, 2029 with Polymarket NO on Robert O'Brien being the first Trump appointee by June 30, 2025. These are different candidates and materially different deadlines, so ordinary outcomes can make both selected YES contracts pay the same amount, leaving the YES/NO hedge short of or above a combined $1. The supplied independent checks also flag the timing mismatch and proposed ordinary-outcome difference; the 60-second tolerance does not address this mismatch.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns Steve Feinberg as the next new Secretary of Defense before Jan 20, 2029, while Polymarket concerns Robert O'Brien being appointed by June 30, 2025 and being the first Trump candidate appointed. For the same-direction hedge (Kalshi YES and Polymarket NO), either venue can therefore pay YES in situations where the other does not, so the combined payout need not equal $1. The independent outcome-verification record also flags the different time boundaries and reports that the proposed ordinary outcomes differ; the pair findings mark that outcome difference Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Robert O'Brien is appointed the first Trump Secretary of Defense by June 30, 2025, and Steve Feinberg does not become the next new Secretary of Defense before January 20, 2029. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg becomes the next new Secretary of Defense after issuance in 2026, after the Polymarket deadline has passed without Robert O'Brien being appointed by that deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Robert O'Brien is the first Trump candidate appointed Secretary of Defense by the Polymarket deadline, and Steve Feinberg is not the next new Secretary of Defense before the Kalshi deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg becomes the next new Secretary of Defense after June 30, 2025 and before Jan 20, 2029, while Robert O'Brien was not appointed by the Polymarket deadline. A divergence in the normal course of the event.

### Polymarket 513097 — Will Mike Gallagher be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The proposed same-direction hedge pairs YES on two different people and materially different time conditions: Kalshi asks whether Steve Feinberg is the next new Secretary after issuance and before Jan 20, 2029, while Polymarket asks whether Mike Gallagher is appointed by June 30, 2025, with another candidate appointed first resolving NO. A concrete ordinary-course divergence is Feinberg becoming the next new Secretary after the Polymarket cutoff but before the Kalshi cutoff: Kalshi YES pays 1 and Polymarket YES pays 0, so the proposed YES/NO hedge totals 2 rather than 1. The supplied outcome-verification check independently reports a timing mismatch and unverified side mapping, and pair_findings independently marks outcome verification Blocking; its terms_missing finding is Material. Those checks support a Blocking tier rather than treating the pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

Blocking: the selected YES outcomes are not equivalent. Kalshi concerns Steve Feinberg becoming the next new Secretary of Defense over a period extending to before Jan 20, 2029, while Polymarket concerns Mike Gallagher being appointed first by June 30, 2025. Ordinary outcomes can therefore make the selected YES payouts differ, so a YES/NO hedge need not total $1. The supplied outcome_verification independently reports a timing failure and unverified side mapping, and pair_findings flags the proposed ordinary outcomes as different and the terms as missing for Kalshi.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Steve Feinberg is appointed as the next new Secretary of Defense after issuance, after June 30, 2025 at 11:59 PM ET, and before Jan 20, 2029 ET. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Mike Gallagher is appointed Secretary of Defense first by the Polymarket deadline, and Steve Feinberg is not the next new Secretary of Defense after issuance. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg becomes the next new Secretary of Defense after the Polymarket deadline but before the Kalshi cutoff, while Gallagher was not appointed by the Polymarket deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Trump candidate other than Gallagher is appointed Secretary of Defense first by the Polymarket deadline, and Steve Feinberg later becomes the next new Secretary of Defense within Kalshi's period. A divergence in the normal course of the event.

### Polymarket 513098 — Will Joni Ernst be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The YES outcomes concern different people and materially different time boundaries: Kalshi asks whether Feinberg is the next new Secretary after Issuance and before Jan 20, 2029, while Polymarket asks whether Ernst is appointed by June 30, 2025, and resolves No if another candidate is appointed first. Thus an ordinary sequence in which another candidate is appointed first and Feinberg later becomes the next new Secretary can make Kalshi YES and Polymarket NO, so the same-direction hedge can pay 2 rather than 1. The supplied outcome_verification independently reports a timing failure and unverified side mapping, and pair_findings independently labels outcome verification Blocking; those checks are consistent with this assessment.

**Model review 2 — proposed tier: Blocking.**

The same-direction hedge pairs Kalshi YES on Steve Feinberg with Polymarket NO on Joni Ernst, which are not equivalent outcomes and have materially different cutoffs. For example, Ernst may be appointed first by the Polymarket deadline, paying Polymarket YES while Kalshi YES is false; conversely, Feinberg may become the next new Secretary after the Polymarket deadline, making Kalshi YES and Polymarket NO both pay. The supplied outcome_verification independently flags a timing failure and unverified side mapping, and pair_findings independently labels outcome verification Blocking and missing terms Material. No opposite-direction pair was supplied.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House, the Associated Press is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** A Trump candidate other than Joni Ernst is appointed Secretary of Defense first by the Polymarket deadline; later, Steve Feinberg is the next new Secretary of Defense after Issuance and before the Kalshi deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Joni Ernst is appointed Secretary of Defense by June 30, 2025, 11:59 PM ET, before another candidate is appointed; she is therefore the first appointed candidate, and Steve Feinberg is not the next new Secretary of Defense. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** After June 30, 2025, and before Jan 20, 2029 (ET), Steve Feinberg becomes the next new Secretary of Defense; Joni Ernst was not appointed by the Polymarket deadline. A divergence in the normal course of the event.

### Polymarket 513099 — Will Thomas Massie be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

Blocking: the proposed YES/YES pair concerns different people and materially different deadlines, so ordinary outcomes can make the selected YES contracts diverge. The independent outcome_verification reports a timing failure (2029-01-20T05:00:00Z versus 2025-07-01T03:59:00Z) and an unverified side mapping; pair_findings independently marks the outcome verification Blocking because proposed ordinary outcomes differ and terms_missing Material because Kalshi terms could not be frozen. These checks reinforce, but do not replace, the payout divergences below.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns Steve Feinberg becoming the next new Secretary before January 20, 2029, while Polymarket concerns Thomas Massie being appointed by June 30, 2025, and resolves No if another candidate is appointed first. The verifier's timing check also identifies different end boundaries, and its side-mapping check is unverified. Pair findings independently flag missing Kalshi terms and a Blocking outcome-verification issue. These are substantive outcome differences, not merely a tolerated tie or time-boundary variation.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Thomas Massie is appointed Secretary of Defense by June 30, 2025, before any other Trump candidate is appointed, and the next new Secretary after issuance is therefore Massie rather than Steve Feinberg. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg becomes the next new Secretary of Defense after June 30, 2025 and before January 20, 2029, while Thomas Massie was not appointed by the Polymarket deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Thomas Massie is the first candidate appointed Secretary of Defense by June 30, 2025, and Steve Feinberg is not the next new Secretary of Defense before January 20, 2029. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg becomes the next new Secretary of Defense after June 30, 2025, and before January 20, 2029, while Massie was not appointed Secretary by the Polymarket deadline. A divergence in the normal course of the event.

### Polymarket 513100 — Will Mike Rogers be Trump's Defense Secretary?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Equivalent.**

For two fully resolving binary contracts, a same-direction hedge consisting of Kalshi YES and Polymarket NO pays exactly $1 regardless of whether the selected YES outcomes agree: the two selected-side payouts sum to 1. No non-$1 payout divergence is supported by these clauses. The underlying propositions are nevertheless not equivalent: they concern different people and have materially different time windows. This tier reflects the complementary payout mechanics of the proposed hedge, not equivalence of the markets' event definitions.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 513102 — Will Ron DeSantis be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people and materially different time cutoffs: Kalshi requires Feinberg to be the next new Secretary after issuance before Jan 20, 2029, while Polymarket requires DeSantis to be appointed by June 30, 2025, and resolves No if another Trump candidate is appointed first (ak1, ap1, ap4). Thus ordinary event outcomes can make both selected YES contracts pay or neither pay, so the same-direction YES/NO hedge can total $2 or $0 rather than $1. Kalshi also excludes acting and interim positions (ak2), a condition not stated in the Polymarket rules.

**Model review 2 — proposed tier: Blocking.**

Blocking: the selected YES outcomes concern different people, and Polymarket has a much earlier cutoff. For example, DeSantis being appointed first by Polymarket’s deadline makes Polymarket YES while Kalshi is NO; Feinberg being the next new Secretary after issuance before Kalshi’s cutoff, but only after Polymarket’s deadline, makes Kalshi YES while Polymarket is NO. The supplied outcome_verification independently reports a timing failure and an unverified side mapping, and says the proposed ordinary outcomes differ. The independent pair_findings report missing frozen Kalshi product terms (Material) and differing proposed ordinary outcomes (Blocking). The early-close clause does not make the contract outcomes equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** After issuance, DeSantis is appointed Secretary of Defense by June 30, 2025, and is the first Trump candidate appointed. Kalshi's next new Secretary is therefore not Feinberg. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The next new Secretary after issuance and after June 30, 2025, but before Jan 20, 2029, is Steve Feinberg; DeSantis was not appointed by the Polymarket deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Ron DeSantis is the first Trump candidate appointed Secretary of Defense by June 30, 2025, 11:59 PM ET. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg is the next new Secretary of Defense after issuance before Jan 20, 2029 (ET), and his appointment occurs after June 30, 2025, 11:59 PM ET. A divergence in the normal course of the event.

### Polymarket 513103 — Will Elbridge Colby be Trump's Defense Secretary?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi concerns Steve Feinberg becoming the next new Secretary of Defense at any point before its 2029 cutoff, while Polymarket concerns Elbridge Colby being the first Trump candidate appointed by its June 30, 2025 cutoff. Either contract can resolve YES while the other resolves NO in plausible ordinary appointment sequences. For the same-direction hedge (Kalshi YES plus Polymarket NO), those mismatches produce a total payout of 0 or 2 rather than exactly 1. The verifier's identical label does not overcome the distinct names and cutoffs in the supplied rules.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns Steve Feinberg becoming the next new Secretary of Defense before Jan 20, 2029, while Polymarket concerns Elbridge Colby being appointed by June 30, 2025 and resolves No if another candidate is appointed first. Ordinary outcomes can therefore make one YES pay and the other not, so the same-direction YES/NO hedge can fail to return $1. The supplied outcome_verification independently reports a timing failure and unverified side mapping; pair_findings independently marks outcome verification Blocking and missing Kalshi terms Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post, U.S. Government, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Elbridge Colby is the first Trump candidate appointed Secretary of Defense by June 30, 2025, and is therefore the next new Secretary after Issuance; Feinberg is not the next new Secretary. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Steve Feinberg becomes the next new Secretary of Defense after June 30, 2025, but before Jan 20, 2029, and Colby has not been appointed by the Polymarket deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A Trump candidate other than Elbridge Colby is appointed first by the Polymarket deadline, and Steve Feinberg is subsequently the next new Secretary of Defense before the Kalshi deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Elbridge Colby is appointed by the Polymarket deadline and is the first Trump candidate appointed, but Steve Feinberg is not the next new Secretary of Defense before the Kalshi deadline. A divergence in the normal course of the event.


## 32. KXNEWPOPE-70-PPAR

**Kalshi market:** Who will the next Pope be?

**Your initial decision:** rejected.

**Your initial reason:** Were released at different times and concerned different elections. Because of their different deadlines, they could lead to different outcomes

### Polymarket 524996 — Will Pietro Parolin be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The YES outcomes are not equivalent: Kalshi tests whether Parolin is the first person elected Pope within its stated horizon, while Polymarket's named-person market requires the elected bishop of Rome to accept the Papacy and also states a 2025 no-new-Pope outcome. These terms can make the selected YES payouts differ, so the same-direction YES/NO hedge need not total $1. The independent outcome_verification reports timing and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an ordinary-outcome verification issue, each at Material. Those checks reinforce a Material tier rather than establishing equivalence.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests whether Parolin is the first person elected after Issuance before its 2070 cutoff, while Polymarket includes a 2025 no-new-pope fallback and conditions named-person resolution on election and acceptance. A later Parolin election can therefore pay YES on Kalshi while Polymarket has resolved to a different outcome. Polymarket also has announcement-versus-election wording, and its acceptance condition can affect when the named market resolves. The supplied verification record independently leaves timing unverified and reports missing Kalshi terms; those checks do not establish equivalence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** Parolin is the first person elected Pope after Kalshi issuance and before its cutoff, but declines the position; a different person is later elected and accepts the Papacy. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** No new Pope is announced or elected by Polymarket's December 31, 2025 cutoff; Parolin is subsequently the first person elected Pope after Kalshi issuance and before Kalshi's cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** No new pope is announced or elected by Polymarket's December 31, 2025 cutoff, but Parolin is subsequently the first person elected Pope after Kalshi Issuance and before Jan 1, 2070 (ET). Polymarket resolves to its “No new Pope in 2025” outcome, not YES for Parolin. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** Parolin is elected after Issuance and before Jan 1, 2070, but declines the Papacy; another person is then elected and accepts. Kalshi's election condition is met, while Polymarket's named-person market resolves only after an accepting bishop is elected and Parolin is not the accepted next Pope. rare_probability is not set (TODO: team decision).


## 33. KXNEWPOPE-70-MZUP

**Kalshi market:** Who will the next Pope be?

**Your initial decision:** rejected.

**Your initial reason:** Their different deadlines can lead to different results. They were also released at different times and concerned different elections

### Polymarket 524995 — Will Luis Antonio Tagle be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 524996 — Will Pietro Parolin be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes refer to different people: Matteo Zuppi on Kalshi and Pietro Parolin on Polymarket. The Polymarket rules also impose a 2025 no-election outcome while Kalshi's stated condition extends to before Jan 1, 2070 (ET). Consequently, an election of either named person can make the YES legs diverge and the same-direction YES/NO hedge fail to total $1. The supplied outcome_verification reports an identical relationship, but its timing and side-mapping checks are unverified; pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material. Those checks do not establish that these differently named outcomes are equivalent.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Pietro Parolin on Polymarket. If either is elected within the applicable periods, one selected YES can pay 1 while the other pays 0, so the same-direction YES/NO hedge can total 0 or 2 rather than exactly 1. Polymarket also has a 2025 no-new-pope outcome, while Kalshi's election period extends to 2070. Material is appropriate because these are ordinary, payout-changing differences, not merely a boundary discrepancy. The supplied outcome_verification reports timing and side mapping as unverified, and pair_findings independently flags missing terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Associated Press, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Pietro Parolin is elected and accepts the Papacy by the Polymarket deadline, and he is the next Pope rather than Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi becomes the first person elected Pope in the Kalshi period, and the election occurs by the Polymarket deadline. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new Pope is elected by the Polymarket deadline, and Matteo Zuppi is elected afterward within the Kalshi period. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Matteo Zuppi becomes the first person elected Pope after Kalshi issuance, within Kalshi's stated period; Pietro Parolin is not elected as the next bishop of Rome. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Pietro Parolin is elected as the next bishop of Rome after Pope Francis within Polymarket's applicable period, and Matteo Zuppi is not the first person elected after Kalshi issuance. A divergence in the normal course of the event.

### Polymarket 524997 — Will Peter Turkson be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes identify different people: Matteo Zuppi on Kalshi and Peter Turkson on Polymarket. Thus an ordinary election of either person can make both selected YES contracts pay the same, causing the Kalshi-YES/Polymarket-NO hedge to pay $2 or $0 rather than $1. The Polymarket market also has a 2025 no-new-pope outcome, while Kalshi's stated event period runs until before Jan 1, 2070. The supplied outcome_verification records timing and side mapping as unverified, and pair_findings independently flags missing terms and outcome verification as Material; these checks reinforce, but do not replace, the rules-based mismatch.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes concern different people and have materially different resolution periods: Kalshi asks whether Zuppi is elected before 2070, while Polymarket's named-person market has a 2025 no-new-pope outcome. Thus an ordinary election of either named person can make the selected YES payouts diverge, so the same-direction hedge need not return exactly $1. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side_mapping check is unverified; pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Associated Press, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi becomes the first person elected Pope after Kalshi issuance and before Jan 1, 2070. Assuming he is not Peter Turkson, Kalshi YES wins and Polymarket YES (Turkson) loses. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Peter Turkson is elected as the next bishop of Rome after Pope Francis and accepts the Papacy, within the Polymarket market's applicable period. Assuming Zuppi is not elected first, Kalshi YES loses and Polymarket YES wins. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** A new pope is not announced/elected by the Polymarket 2025 cutoff, so that market resolves to its stated 'No new Pope in 2025' outcome; subsequently, before Kalshi's 2070 cutoff, Zuppi becomes the first person elected Pope after Kalshi issuance. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Turkson is elected by December 31, 2025, 11:59 PM ET. Kalshi's selected Zuppi YES does not occur, but Polymarket's selected Turkson YES does. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** No new pope is elected by the Polymarket deadline in 2025, and Zuppi is then elected before January 1, 2070. Polymarket resolves to its specified 'No new Pope in 2025' outcome while Kalshi's selected event occurs. A divergence in the normal course of the event.

### Polymarket 524998 — Will Angelo Scola be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Angelo Scola on Polymarket. Thus, if Scola is elected, Kalshi YES and Polymarket YES pay 0 and 1 respectively; the same-direction YES/NO hedge totals $0. If Zuppi is elected, they pay 1 and 0, and the hedge totals $2. These are ordinary winner outcomes, not merely boundary or cancellation cases, so the pair is not a reliable hedge. The supplied outcome_verification reports a purported identical relationship but leaves timing and side mapping unverified; its own timing values show Kalshi’s 2070 cutoff and no Polymarket cutoff. The independent pair_findings also flags missing Kalshi terms and unverified ordinary-outcome checks as Material. The rules themselves support a more serious mismatch because they identify different named candidates.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes concern different people: Matteo Zuppi on Kalshi and Angelo Scola on Polymarket. Either can become Pope while the other selected YES remains false, so the same-direction YES/NO hedge can pay more or less than $1 in total. The markets also differ in their stated time horizon and Polymarket's announcement/election/acceptance and 2025 no-new-pope provisions. This is Material rather than Equivalent. As an independent check, the supplied outcome_verification reports timing and side mapping as unverified, and pair_findings independently marks both terms_missing and outcome_verification Material; its reported identical relationship does not resolve those uncertainties.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Angelo Scola is elected and accepts the Papacy as the next person after Pope Francis. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is elected and accepts the Papacy as the first person elected Pope after Issuance and before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is elected Pope after Kalshi issuance and before January 1, 2070 ET, and Angelo Scola is not the next Pope. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Angelo Scola is elected and accepts as the next Pope after Pope Francis, while Matteo Zuppi is not elected Pope before Kalshi's January 1, 2070 ET cutoff. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** Matteo Zuppi is elected first after Kalshi issuance but declines the Papacy, and Angelo Scola is not the next Pope. rare_probability is not set (TODO: team decision).

### Polymarket 524999 — Will Wim Eijk be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected candidates differ, and the periods differ: Kalshi tests Zuppi after Issuance through before Jan 1, 2070, while Polymarket tests Eijk after Pope Francis and has an explicit no-new-pope-in-2025 outcome. A concrete timing scenario can therefore leave Kalshi Yes while Polymarket's named-person Yes is No, so the same-direction hedge need not total $1. Polymarket's announcement/election/acceptance wording also leaves an additional resolution ambiguity. The supplied independent checks reinforce caution: outcome verification is unverified for timing and side mapping, and pair_findings flags missing terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Blocking.**

Blocking: the selected YES outcomes name different people (Matteo Zuppi versus Wim Eijk), and the Polymarket rules also impose a 2025 no-new-pope outcome and an acceptance condition that do not appear in the Kalshi rule. In ordinary outcomes where either named person becomes Pope, the two selected YES contracts can have opposite payouts, so a same-direction YES/NO hedge can pay $0 or $2 rather than exactly $1. The announced-versus-elected wording and the decline/acceptance clauses add further settlement uncertainty.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Information, The New York Times, The Wall Street Journal, The Washington Post, the Associated Press, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** No new pope is elected by December 31, 2025, so the Polymarket market resolves to “No new Pope in 2025”; later, before Jan 1, 2070 and after Kalshi Issuance, Matteo Zuppi becomes the first person elected Pope. Kalshi Yes pays 1, while the Polymarket Yes on Wim Eijk pays 0 under the named-person outcome. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is elected Pope after issuance and before the Kalshi cutoff, while Wim Eijk is not the next Pope. If this occurs after the Polymarket 2025 no-new-pope cutoff, the Polymarket named-person YES has already resolved NO under its stated contingency. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Wim Eijk is elected and accepts the Papacy as the next Pope after Pope Francis, and Matteo Zuppi is not elected Pope in the Kalshi period. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** Wim Eijk is elected to be the next bishop of Rome but declines the position and does not accept the Papacy. A payout in this situation is not determined by the rules.

### Polymarket 525000 — Will Péter Erdő be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The markets select different people: Kalshi YES is Matteo Zuppi, while Polymarket YES is Péter Erdő. They also have materially different time conditions: Kalshi covers after issuance until before January 1, 2070 ET, while Polymarket has a December 31, 2025 fallback and differing announced/elected wording, plus an acceptance condition for a named person's resolution. Thus ordinary outcomes can make the selected YES sides disagree, so the same-direction YES/NO hedge can pay 0 or 2 rather than exactly 1. The supplied outcome_verification independently reports timing and side mapping as unverified, and pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks; these support, but do not substitute for, the rule-based comparison. The accepted 60-second tolerance and tie policy do not remove the candidate and horizon mismatches.

**Model review 2 — proposed tier: Blocking.**

The selected contracts name different people and have materially different temporal rules: Kalshi YES concerns Matteo Zuppi becoming the first person elected Pope after Issuance before Jan 1, 2070 ET, while the Polymarket named-person market concerns Péter Erdő and has a no-new-pope-by-December 31, 2025 ET fallback. For example, either named person could be elected while the other contract's selected YES pays NO; a later Zuppi election can also meet Kalshi's rule after the Polymarket fallback has resolved. The independent pair findings flag referenced Kalshi terms as missing and outcome verification as Material, and the supplied verifier itself reports timing and side mapping as unverified. Those checks do not establish equivalence; the explicit outcome differences make this pair Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is elected Pope after Kalshi issuance and before January 1, 2070 ET, and the election occurs after Polymarket's December 31, 2025 cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Péter Erdő is elected Pope after Polymarket's 2025 cutoff and before Kalshi's January 1, 2070 cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi becomes the first person elected Pope after Issuance before Jan 1, 2070 ET, and this occurs after the Polymarket cutoff for no new pope in 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Péter Erdő is the next person elected bishop of Rome after Pope Francis and accepts the Papacy, before the Polymarket 2025 cutoff. A divergence in the normal course of the event.

### Polymarket 525001 — Will Mario Grech be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525002 — Will Raymond Burke be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525003 — Will Fridolin Ambongo Besungu be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525004 — Will Pierbattista Pizzaballa be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525005 — Will Robert Sarah be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525006 — Will Matteo Zuppi be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525007 — Will no new pope be elected in 2025?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525008 — Will Baldassare Reina be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525009 — Will Jean-Marc Aveline be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525010 — Will Malcolm Ranjith be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525011 — Will Jose Tolentino de Mendonca be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525012 — Will Francis Arinze be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525013 — Will Mark Ouellet be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525014 — Will Charles Maung Bo be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525015 — Will Robert Francis Prevost be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525016 — Will  Anders Arborelius be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525017 — Will Kurt Koch be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525018 — Will Fernando Filoni be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525019 — Will Jean-Claude Hollerich be the next pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).

### Polymarket 525023 — Will another person be the next Pope?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. If either is the next qualifying pope, the same-direction YES/NO hedge can return $2 or $0 rather than $1. The terms also differ in timing: Kalshi specifies the first election after Issuance and a 2070 cutoff, while Polymarket has a 2025 no-new-pope outcome and refers to election/acceptance as well as announcement. The independent checks reinforce the concern: outcome_verification reports timing as unverified and side mapping as unverified; pair_findings separately flags missing frozen Kalshi terms and an unverified ordinary-outcome check, both Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes name different people: Matteo Zuppi on Kalshi and Luis Antonio Tagle on Polymarket. In an ordinary papal succession, either candidate could be elected while the other market's named-person YES loses, so holding Kalshi YES and Polymarket NO can produce a total other than $1. The Polymarket market also has a 2025 no-new-pope alternative outcome that is not present in the Kalshi terms. The supplied outcome_verification calls the relationship identical, but its timing check is unverified and its side mapping is unverified; the named outcomes in the supplied rules themselves are not identical. pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks. These substantive outcome mismatches warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Vatican, The Wall Street Journal, The Washington Post, the Vatican is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET). The Polymarket named-person YES is Luis Antonio Tagle, so it does not resolve Yes for this event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is elected and accepts as the next bishop of Rome after Pope Francis, and is not Matteo Zuppi. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Luis Antonio Tagle is the next person elected bishop of Rome after Pope Francis and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Matteo Zuppi is the first person elected Pope after Issuance and before Jan 1, 2070 (ET), and accepts the Papacy. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No new pope is announced or elected by December 31, 2025, 11:59 PM ET, and Matteo Zuppi is subsequently elected before the Kalshi cutoff. rare_probability is not set (TODO: team decision).


## 34. KXMCPOKEMONLEGENDSZA-64

**Kalshi market:** Pokemon Legends: Z-A Metacritic score?

**Your initial decision:** rejected.

**Your initial reason:** Multiple contracts needed to replicate outcomes

### Polymarket 570092 — "Pokemon Legends: Z-A" Metascore <60

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the supplied Kalshi rule makes YES strictly greater than 64, while the Polymarket market title indicates a <60 outcome but the supplied Polymarket rule passages do not verify that threshold. These distinct outcomes can make the same-direction YES/NO hedge pay 0 or 2 rather than 1. The observation times also differ (10:00 AM ET versus 11:59 PM ET), and Polymarket defines release more specifically. The no-release fallback is explicit for Polymarket but absent from the supplied Kalshi clauses. The included outcome_verification reports the operator, strike, timing, and side mapping as unverified; pair_findings separately flag missing Kalshi terms and material verification gaps.

**Model review 2 — proposed tier: Material.**

The pair is not verified as equivalent. Kalshi states a strict >64 threshold and an observation at 10:00AM ET, while the supplied Polymarket rule passages establish a Metacritic observation at 11:59 PM ET but do not state the selected YES cutoff. The observation times are also substantially more than the accepted 60-second tolerance apart. The Polymarket release contingency names the lowest bracket but does not state its payout in the supplied passages; Kalshi gives no corresponding missing-release fallback. These gaps prevent treating the YES/NO hedge as locked to a $1 total.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metascore is 59 at the relevant observation: Kalshi YES is false because the score is not above 64, while the Polymarket title identifies a <60 YES outcome. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Metascore is 65 at the relevant observation: Kalshi YES is true, while the Polymarket title identifies a <60 YES outcome that is false. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by April 16, 2026. Polymarket resolves to the lowest bracket, while the supplied Kalshi rule specifies a determination time relative to release but gives no no-release resolution in the supplied clauses. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Metascore is 65 at the Kalshi determination instant seven days after release. The supplied Polymarket rule passages do not establish its selected YES cutoff, so the Polymarket selected-side payout cannot be determined from those passages. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game has not been released by April 16, 2026. Polymarket resolves to the lowest bracket, while the supplied Kalshi passages state no missing-release resolution. A payout in this situation is not determined by the rules.

### Polymarket 570093 — "Pokemon Legends: Z-A" Metascore 60–69

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The available rules do not establish equivalence: Kalshi uses a strict >64 threshold at 10:00AM ET, while Polymarket observes the Metascore at 11:59 PM ET and the supplied Polymarket rule passages do not state the selected 90+ threshold. The observation times differ substantially, and Polymarket also has an explicit not-released-by-April-16, 2026 fallback with no corresponding Kalshi rule in the supplied evidence. The outcome-verification record independently marks the operator, strike, timing, and side-mapping checks unverified; its pair findings also identify missing Kalshi terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Blocking.**

The pair is not equivalent: Kalshi explicitly uses a strict >64 threshold and a 10:00AM ET observation, while the Polymarket title identifies a 90+ YES outcome and its rule uses 11:59 PM ET; the provided Polymarket rule passage does not establish the threshold operator, so that part remains unverified. A score in the 65–89 range at both observation times makes the selected YES outcomes differ, so the same-direction YES/NO hedge can pay $2 rather than $1. Polymarket also has an explicit no-release-by-April-16 fallback that Kalshi does not specify. The independent outcome_verification reports operator, strike, units, timing, and side mapping as unverified, and pair_findings marks missing terms and ordinary-outcome verification Material. These unresolved differences warrant Blocking. The accepted 60-second tolerance does not bridge the stated observation times; no divergence here depends only on a tie.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metascore is 70 at both venues' respective observation times. Kalshi's strict >64 condition is met; the Polymarket YES outcome cannot be determined from the supplied rule passages because they do not state its 90+ threshold. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game has not been released by April 16, 2026. Polymarket resolves to the lowest bracket; the supplied Kalshi rules state no corresponding no-release resolution. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The game has a Metascore from 65 through 89 at both seven-days-after-release observations: Kalshi reads it at 10:00AM ET and Polymarket at 11:59 PM ET. Kalshi YES is true (>64), while the supplied Polymarket title’s 90+ YES outcome is false. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by April 16, 2026. Polymarket resolves to its lowest bracket, whereas the supplied Kalshi terms specify a determination time only after release and no no-release fallback. A payout in this situation is not determined by the rules.

### Polymarket 570094 — "Pokemon Legends: Z-A" Metascore 70–79

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The supplied Kalshi rule establishes a strict >64 threshold, while the Polymarket rule passages establish a later observation time and a no-release fallback but do not state the selected bracket shown in the market title. Thus the supplied rule text does not verify identical outcomes: the observation times differ by 1 hour 59 minutes, and the necessary Polymarket bucket rule is missing from the cited passages. The independent outcome_verification reports the operator, strike, bucket, units, timing, and side mapping as unverified, and pair_findings separately flags missing terms and outcome verification as Material. That supports a Material tier rather than treating the verifier's “identical” relationship label as proof of equivalent settlement terms.

**Model review 2 — proposed tier: Material.**

The two selected YES outcomes test different score ranges, and their stated observation times are almost twelve hours apart—well beyond the accepted 60-second tolerance. For example, a score in the 65–69 range makes Kalshi YES while the selected Polymarket 70–79 YES does not. The supplied outcome_verification reports the operator, strike, timing, and side mapping as unverified; pair_findings independently flags missing Kalshi terms and unverified ordinary-outcome checks as Material. The Polymarket no-release fallback is also stated, while the Kalshi rules supplied here do not specify a corresponding fallback.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** At the Kalshi observation moment the Metascore is 65–69. Kalshi's strict >64 condition is met, while the displayed Polymarket YES selection is the 70–79 bracket; this example illustrates the resulting outcome mismatch, though that bracket is not stated in the supplied Polymarket rule passages. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The score at the Kalshi observation is at least 70, but the Polymarket observation at 11:59 PM is 80 or higher. Kalshi YES is met, while the displayed Polymarket 70–79 YES selection is not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Metascore crosses an outcome boundary between seven days after release at 10:00AM ET and seven days after release at 11:59 PM ET, so the two venue observations can record different scores. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Metascore is 65–69 at both venues’ stated observation times: it is above 64 at Kalshi’s seven-days-after-release 10:00 AM ET observation, but outside the selected Polymarket 70–79 bracket at its seven-days-after-release 11:59 PM ET observation. A divergence in the normal course of the event.

### Polymarket 570095 — "Pokemon Legends: Z-A" Metascore 80–89

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The available rules do not establish equivalence: Kalshi uses a strict >64 threshold at 10:00AM ET, while Polymarket observes the Metascore at 11:59 PM ET and the supplied Polymarket rule passages do not state the selected 90+ threshold. The observation times differ substantially, and Polymarket also has an explicit not-released-by-April-16, 2026 fallback with no corresponding Kalshi rule in the supplied evidence. The outcome-verification record independently marks the operator, strike, timing, and side-mapping checks unverified; its pair findings also identify missing Kalshi terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Blocking.**

The pair is not equivalent: Kalshi explicitly uses a strict >64 threshold and a 10:00AM ET observation, while the Polymarket title identifies a 90+ YES outcome and its rule uses 11:59 PM ET; the provided Polymarket rule passage does not establish the threshold operator, so that part remains unverified. A score in the 65–89 range at both observation times makes the selected YES outcomes differ, so the same-direction YES/NO hedge can pay $2 rather than $1. Polymarket also has an explicit no-release-by-April-16 fallback that Kalshi does not specify. The independent outcome_verification reports operator, strike, units, timing, and side mapping as unverified, and pair_findings marks missing terms and ordinary-outcome verification Material. These unresolved differences warrant Blocking. The accepted 60-second tolerance does not bridge the stated observation times; no divergence here depends only on a tie.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metascore is 70 at both venues' respective observation times. Kalshi's strict >64 condition is met; the Polymarket YES outcome cannot be determined from the supplied rule passages because they do not state its 90+ threshold. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game has not been released by April 16, 2026. Polymarket resolves to the lowest bracket; the supplied Kalshi rules state no corresponding no-release resolution. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The game has a Metascore from 65 through 89 at both seven-days-after-release observations: Kalshi reads it at 10:00AM ET and Polymarket at 11:59 PM ET. Kalshi YES is true (>64), while the supplied Polymarket title’s 90+ YES outcome is false. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by April 16, 2026. Polymarket resolves to its lowest bracket, whereas the supplied Kalshi terms specify a determination time only after release and no no-release fallback. A payout in this situation is not determined by the rules.

### Polymarket 570096 — "Pokemon Legends: Z-A" Metascore 90+

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The available rules do not establish equivalence: Kalshi uses a strict >64 threshold at 10:00AM ET, while Polymarket observes the Metascore at 11:59 PM ET and the supplied Polymarket rule passages do not state the selected 90+ threshold. The observation times differ substantially, and Polymarket also has an explicit not-released-by-April-16, 2026 fallback with no corresponding Kalshi rule in the supplied evidence. The outcome-verification record independently marks the operator, strike, timing, and side-mapping checks unverified; its pair findings also identify missing Kalshi terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Blocking.**

The pair is not equivalent: Kalshi explicitly uses a strict >64 threshold and a 10:00AM ET observation, while the Polymarket title identifies a 90+ YES outcome and its rule uses 11:59 PM ET; the provided Polymarket rule passage does not establish the threshold operator, so that part remains unverified. A score in the 65–89 range at both observation times makes the selected YES outcomes differ, so the same-direction YES/NO hedge can pay $2 rather than $1. Polymarket also has an explicit no-release-by-April-16 fallback that Kalshi does not specify. The independent outcome_verification reports operator, strike, units, timing, and side mapping as unverified, and pair_findings marks missing terms and ordinary-outcome verification Material. These unresolved differences warrant Blocking. The accepted 60-second tolerance does not bridge the stated observation times; no divergence here depends only on a tie.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metascore is 70 at both venues' respective observation times. Kalshi's strict >64 condition is met; the Polymarket YES outcome cannot be determined from the supplied rule passages because they do not state its 90+ threshold. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game has not been released by April 16, 2026. Polymarket resolves to the lowest bracket; the supplied Kalshi rules state no corresponding no-release resolution. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The game has a Metascore from 65 through 89 at both seven-days-after-release observations: Kalshi reads it at 10:00AM ET and Polymarket at 11:59 PM ET. Kalshi YES is true (>64), while the supplied Polymarket title’s 90+ YES outcome is false. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by April 16, 2026. Polymarket resolves to its lowest bracket, whereas the supplied Kalshi terms specify a determination time only after release and no no-release fallback. A payout in this situation is not determined by the rules.


## 35. KXMCPOKEMONLEGENDSZA-89

**Kalshi market:** Pokemon Legends: Z-A Metacritic score?

**Your initial decision:** capped.

**Your initial reason:** Different evaluation times could potentially lead to different results. The actual chance of this happening needs to be evaluated

### Polymarket 570096 — "Pokemon Legends: Z-A" Metascore 90+

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The contracts are not established as equivalent: Kalshi states a strict >89 test at 10:00AM ET, while Polymarket reads Metacritic at 11:59 PM ET and the supplied Polymarket rule passages do not state the selected 90+ threshold. That substantial observation-time difference can permit the score to change between readings, and Polymarket also specifies a no-release-by-April-16 fallback absent from the supplied Kalshi terms. The supplied verification record likewise flags the Polymarket operator, strike, units, and timing comparison as unverified, and reports referenced Kalshi product terms could not be frozen.

**Model review 2 — proposed tier: Material.**

The observation times differ by nearly twelve hours: Kalshi uses 10:00AM ET and Polymarket uses 11:59 PM ET, both seven days after release. A Metascore change between those readings can make the selected YES outcomes differ, so holding YES on Kalshi and NO on Polymarket need not return exactly $1. Polymarket also expressly defines a US release and a no-release fallback by April 16, 2026, while the supplied Kalshi rules state neither condition; the Polymarket fallback resolves to the lowest bracket, but the supplied passages do not establish its payout for the selected contract. The supplied Polymarket passages do not state the selected contract's numeric threshold, so that threshold cannot be independently verified from those passages.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metascore is 90 at Kalshi's 10:00AM ET observation, then falls below 90 by Polymarket's 11:59 PM ET observation seven days after release. Kalshi YES pays 1 under its >89 rule; Polymarket's selected 90+ YES pays 0, so the YES/NO hedge does not total $1. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game has not been released by April 16, 2026. Polymarket specifies resolution to the lowest bracket; the supplied Kalshi terms do not state a no-release fallback. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Metascore is 90 at Kalshi's seven-days-after-release 10:00AM ET observation, then is 89 at Polymarket's seven-days-after-release 11:59 PM ET observation. On the selected YES outcomes, Kalshi YES pays 1 and Polymarket YES pays 0; therefore the hedge legs (Kalshi YES and Polymarket NO) pay 2 in total. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by April 16, 2026. Polymarket resolves to the lowest bracket; the supplied passages do not determine that bracket's payout for the selected contract, and the supplied Kalshi rules provide no no-release resolution. A payout in this situation is not determined by the rules.


## 36. KXMCPOKEMONLEGENDSZA-94

**Kalshi market:** Pokemon Legends: Z-A Metacritic score?

**Your initial decision:** capped.

**Your initial reason:** Only work in one direction and the actual time the score is measured is different - need to evaluate how likely it is to change in these 2 hours

### Polymarket 570096 — "Pokemon Legends: Z-A" Metascore 90+

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The Kalshi rule specifies a strict >94 threshold and a 10:00AM ET observation, while the Polymarket rule specifies a later 11:59 PM ET reading and the supplied rule passages do not establish the selected YES threshold. The release definitions also differ: Polymarket expressly uses US public availability, excludes early access and pre-release availability, and has a no-release-by-April-16 fallback; no corresponding Kalshi clauses are supplied. These differences prevent verification that the YES/NO legs are complementary. The independent outcome verification is also unresolved: its operator, strike, timing, and side-mapping checks are unverified. The independent pair finding likewise flags missing Kalshi terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Material.**

The pair is not established as equivalent by the supplied evidence: Kalshi explicitly tests a score strictly above 94 at 10:00AM ET, while Polymarket specifies a later 11:59 PM ET reading and the supplied description does not state its threshold (the market title says “90+,” but no passage ID supports that term). The differing observation times can also expose the contracts to a score update during the intervening period. Polymarket has an explicit no-release contingency resolving to the lowest bracket, while Kalshi’s supplied rules do not state a corresponding fallback. These unresolved outcome and contingency differences make the proposed hedge materially non-equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A Metascore changes between the two stated observation times—for example, it is above 94 at the Kalshi 10:00AM ET reading but is lower by the Polymarket 11:59 PM ET reading. The supplied Polymarket rule passages do not specify the selected YES threshold, so the Polymarket selected-side payout cannot be determined from those passages. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by April 16, 2026. Polymarket specifies a lowest-bracket resolution, while the supplied Kalshi rule text gives no no-release contingency; the selected-side payouts cannot both be established from the supplied rules. A payout in this situation is not determined by the rules.
- **divergence_edge (Material):** The Metascore is exactly 94 at Kalshi’s stated observation and the Polymarket selected YES outcome is treated according to its “90+” market title. rare_probability is not set (TODO: team decision).
- **judge_disagreement (Material):** The two judge runs reached different tiers (Blocking, Material).


## 37. KXINAUG-25-CS

**Kalshi market:** Who will be at Trump's inauguration?

**Your initial decision:** rejected.

**Your initial reason:** None of them mention Chuck Schumer

### Polymarket 510893 — Will Kamala Harris attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The two YES outcomes concern different people, so their attendance outcomes can differ in ordinary circumstances; holding Kalshi YES against Polymarket NO can therefore pay either $0 or $2 rather than exactly $1. The supplied outcome_verification reports timing and side-mapping checks as unverified, and pair_findings independently assigns Material to both missing frozen Kalshi terms and unverified ordinary-outcome checks. These checks support a Material tier, not equivalence.

**Model review 2 — proposed tier: Material.**

Material: the selected YES outcomes concern different people, so in ordinary circumstances one person can attend while the other does not, making a same-direction YES/NO hedge pay 0 or 2 rather than exactly 1. The supplied outcome_verification labels the relationship identical, but its timing check is unverified and its side_mapping check is unverified; the rules themselves show different attendance subjects and different evidence terms. The pair_findings independently assign Material for terms_missing and outcome_verification. The Kalshi early-close clause (ak2) is trading metadata, not a settlement cutoff or payout contingency.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Kamala Harris is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Kamala Harris is physically present during part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Kamala Harris is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Kamala Harris is physically present during part of the inauguration ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 512226 — Will Joe Biden attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes refer to different people, so an ordinary outcome in which Schumer attends and Biden does not makes the same-direction YES/NO hedge pay more than $1 in total. The supplied outcome_verification reports an identical relationship, but its timing check is unverified and its side_mapping check is unverified; the pair_findings independently flag missing Kalshi terms and unverified ordinary-outcome checks, both as Material. Those checks do not establish that the distinct attendance conditions are equivalent. The Kalshi early-close clause is trading metadata, not an observation cutoff.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people, so an ordinary attendance outcome can make both selected YES contracts pay 0, or make both pay 1. With a same-direction hedge of Kalshi YES and Polymarket NO, those cases produce totals of 0 or 2 rather than exactly 1. The rules also use different descriptions of the qualifying event and evidence. Independently, the supplied outcome_verification reports timing and side mapping as unverified, and pair_findings flags missing terms and outcome verification as Material; those checks reinforce that equivalence is not established.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Joe Biden is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Joe Biden attends the inauguration, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Joe Biden does not attend. A divergence in the normal course of the event.

### Polymarket 512227 — Will Barack Obama attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The proposed same-direction hedge is not outcome-equivalent: Kalshi YES concerns Chuck Schumer, while Polymarket YES concerns Barack Obama. In an ordinary outcome where Schumer attends and Obama does not, both selected YES payouts differ and the YES/NO hedge pays $2 rather than $1. The independent outcome_verification record labels the relationship identical, but its timing and side-mapping checks are unverified; pair_findings also rates missing frozen Kalshi terms and outcome verification as Material. The distinct named people in the supplied market rules support a Material tier.

**Model review 2 — proposed tier: Blocking.**

The markets do not define the same outcome: Kalshi concerns Chuck Schumer's presence, while Polymarket concerns Barack Obama's attendance. In an ordinary case where Schumer attends but Obama does not, both selected YES contracts pay, so the same-direction YES/NO hedge pays $2 rather than $1. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified and the quoted market terms directly identify different people; pair_findings separately flags material verification concerns. The mismatch in the actual outcome definitions makes the proposed pairing unsuitable as an equivalent hedge.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Barack Obama is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for inauguration ceremonies, while Barack Obama is not physically present during any part of the ceremony. A divergence in the normal course of the event.

### Polymarket 512228 — Will Bill Clinton attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

Blocking: the selected YES outcomes concern different people—Chuck Schumer on Kalshi and Bill Clinton on Polymarket—so their attendance can differ in ordinary circumstances. The same-direction hedge (Kalshi YES and Polymarket NO) can therefore pay either $0 or $2 rather than exactly $1. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; pair_findings separately identify terms_missing and outcome_verification as Material. Those checks do not resolve the substantive difference in the named attendees.

**Model review 2 — proposed tier: Blocking.**

The selected Yes outcomes concern different people: Chuck Schumer on Kalshi and Bill Clinton on Polymarket. Either person can attend while the other does not in an ordinary course of the event, so holding Kalshi Yes against Polymarket No can pay 2 or 0 in total rather than 1. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; the pair_findings independently flag material terms and verification concerns. The text itself establishes that the outcomes are not identical.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, while Bill Clinton does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Bill Clinton physically attends part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present at the inauguration ceremonies, but Bill Clinton is not physically present during any part of the ceremony. Kalshi Yes pays 1 and Polymarket Yes pays 0, so the held Kalshi Yes plus Polymarket No totals 2. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present at the inauguration ceremonies, while Bill Clinton is physically present during some part of the ceremony. Kalshi Yes pays 0 and Polymarket Yes pays 1, so the held Kalshi Yes plus Polymarket No totals 0. A divergence in the normal course of the event.

### Polymarket 512229 — Will Hillary Clinton attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people, so the pair is not an equivalent hedge: either person can attend without the other, producing a normal-course payout mismatch. The supplied outcome_verification labels the relationship identical, but its timing check is unverified and its side-mapping check is unverified; the rules themselves identify Schumer for Kalshi and Clinton for Polymarket. The independent pair_findings also flag missing Kalshi terms and an unverified outcome check. The accepted time tolerance and boundary-only tie policy do not resolve the different-person outcomes.

**Model review 2 — proposed tier: Blocking.**

These are not equivalent outcomes: Kalshi asks whether Chuck Schumer attends, while Polymarket asks whether Hillary Clinton attends. In an ordinary scenario where Schumer attends and Clinton does not, the selected YES contracts pay 1 and 0 respectively, so the same-direction YES/NO hedge pays 2 in total. The supplied outcome_verification independently reports timing as unverified, side mapping as unverified, and passed as null; pair_findings rates both missing terms and outcome verification Material. The identity mismatch makes the proposed pairing Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Hillary Clinton attends the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Hillary Clinton does not attend. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for inauguration ceremonies, but Hillary Clinton is not physically present during any part of the ceremony. A divergence in the normal course of the event.

### Polymarket 512230 — Will George W. Bush attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The YES outcomes are about different people: Chuck Schumer on Kalshi and George W. Bush on Polymarket. Their attendance can differ in ordinary circumstances, so holding YES on one and NO on the other does not reliably hedge the same event. The supplied outcome_verification record labels the relationship identical, but its timing check is unverified and its side-mapping check is unverified; that label is contradicted by the two outcome definitions. The pair_findings independently flag missing frozen Kalshi terms and an unverified ordinary-outcome check as Material. The underlying definitions still make this proposed hedge Blocking. The accepted boundary-only tie policy does not account for the divergences below.

**Model review 2 — proposed tier: Blocking.**

The markets ask about different people: Kalshi resolves on Chuck Schumer's presence, while Polymarket resolves on George W. Bush's physical attendance. Either person could attend without the other, producing a total payout of 0 or 2 for the same-direction YES/NO hedge. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; pair_findings independently flags outcome verification and missing Kalshi terms as Material. The rules' different attendance definitions make the pair unsuitable as an equivalent hedge, hence Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, but George W. Bush does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** George W. Bush physically attends the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, but George W. Bush does not attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** George W. Bush attends some part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 512231 — Will Nancy Pelosi attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected outcomes concern different people: Schumer on Kalshi and Pelosi on Polymarket. Either can attend without the other, so ordinary outcomes can leave the selected YES payouts different and the same-direction YES/NO hedge can pay 0 or 2 in total rather than 1. The supplied outcome-verification record labels the relationship identical, but its own timing check is unverified and its side-mapping check is unverified; those checks do not establish that the two differently named attendance events are identical. Its pair findings also flag missing Kalshi terms and unverified ordinary-outcome checks. The rule excerpts support a materially non-equivalent pair, warranting Blocking.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Kalshi resolves Chuck Schumer's presence, while Polymarket resolves Nancy Pelosi's attendance. Their attendance can differ in ordinary event outcomes, so YES on one venue does not hedge NO on the other. The supplied outcome_verification reports the pair as identical, but its timing check is unverified and its side_mapping check is unverified; the pair_findings independently flag missing terms and unverified ordinary-outcome checks. Those findings do not override the distinct outcome definitions in the supplied rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, while Nancy Pelosi does not attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Nancy Pelosi attends some part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Nancy Pelosi is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present for the inauguration ceremonies, while Nancy Pelosi is physically present during some part of the ceremony. A divergence in the normal course of the event.

### Polymarket 512235 — Will Jimmy Carter attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Schumer's presence on Kalshi and Carter's attendance on Polymarket. They are not complementary outcomes, so a same-direction YES/NO hedge can return $2 rather than $1 when Schumer attends and Carter does not. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified and passed is null; pair_findings independently flags outcome verification and missing terms as Material. Those checks do not establish equivalence, so the substantive mismatch is Blocking.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Kalshi resolves on Chuck Schumer's presence, while Polymarket resolves on Jimmy Carter's physical attendance. Thus, even in an ordinary inauguration outcome, one selected YES can pay 1 while the other pays 0, so the same-direction YES/NO hedge need not total $1. The verifier's 'identical' relationship is not supported by the quoted outcome definitions; its timing and side-mapping checks are unverified, and pair_findings separately flag missing frozen terms and unverified ordinary-outcome checks at Material. Those independent checks do not cure the substantive mismatch, which makes this pair Blocking. The accepted time tolerance and tie policy do not account for this difference.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Schumer is present at Trump's second-inauguration ceremonies, while Carter does not physically attend any part of the ceremony. This is consistent with the ordinary event outcomes described by the two rules. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present at the inauguration ceremonies, while Jimmy Carter is not physically present during any part of the ceremony. A divergence in the normal course of the event.

### Polymarket 512236 — Will Michelle Obama attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern two different people, so they are not complementary outcomes and can differ in ordinary circumstances. For example, Schumer can attend while Michelle Obama does not, or vice versa. The supplied outcome_verification labels the relationship identical, but its timing check is unverified and its side-mapping check is unverified; the actual quoted outcome definitions do not establish identical outcomes. The independent pair_findings also report missing frozen terms and an unverified ordinary-outcome check. Those findings reinforce that this is not a reliable $1 hedge; the substantive mismatch between the named people is blocking.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people, so either person can attend without the other; the selected sides are not complements and can diverge in ordinary outcomes. In the same-direction hedge, Kalshi YES plus Polymarket NO pays 2 when Schumer attends and Michelle Obama does not, and 0 when Schumer does not attend and Michelle Obama does. The supplied outcome_verification labels the pair identical, but its timing and side-mapping checks are unverified; pair_findings independently flags missing terms and unverified ordinary-outcome checks. Those checks do not overcome the distinct named people in the market rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Michelle Obama is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Michelle Obama is physically present during some part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for Trump's inauguration ceremonies, but Michelle Obama is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present for Trump's inauguration ceremonies, but Michelle Obama is physically present during part of the ceremony. A divergence in the normal course of the event.

### Polymarket 512237 — Will Rudy Giuliani attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

These outcomes concern different people, not the same event condition: Kalshi YES concerns Chuck Schumer's presence, while Polymarket YES concerns Rudy Giuliani's attendance. They can resolve differently in an ordinary inauguration, so holding YES on one and NO on the other does not hedge to a fixed total. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; the market texts themselves establish the mismatch. The pair_findings also flag unverified ordinary-outcome checks and missing frozen Kalshi terms.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Kalshi tests Chuck Schumer's presence, while Polymarket tests Rudy Giuliani's physical attendance. They can resolve differently in ordinary circumstances, so holding Kalshi YES and Polymarket NO does not reliably produce exactly $1. The supplied independent checks also mark timing and side mapping unverified, and the pair findings flag missing terms and unverified ordinary-outcome checks; the verifier's asserted identical relationship does not establish identical outcomes.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** At the inauguration, Chuck Schumer is present for the ceremonies and Rudy Giuliani is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Rudy Giuliani is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present for the inauguration ceremonies, but Rudy Giuliani is physically present during some part of the ceremony. A divergence in the normal course of the event.

### Polymarket 515473 — Will Xi Jinping attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets concern different people, so ordinary attendance outcomes can differ and the same-direction YES/NO hedge is not outcome-equivalent. The outcome_verification check independently reports timing as unverified and side mapping as unverified, despite its overall relationship label of identical. The pair_findings independently rate missing frozen Kalshi terms and unverified ordinary-outcome checks as Material. The reported early-close clause is trading metadata, not a payout fallback or observation cutoff.

**Model review 2 — proposed tier: Material.**

Material: the contracts concern attendance by different people, so in ordinary outcomes they can resolve differently and a YES/NO hedge need not total $1. The supplied outcome_verification reports relationship "identical," but its timing check is unverified and its side-mapping check is unverified; the explicit outcome definitions identify Chuck Schumer on Kalshi and Xi Jinping on Polymarket. The independent pair_findings also assign Material to terms_missing and outcome_verification. The Kalshi early-close clause is trading metadata and does not establish an observation or settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, while Xi Jinping does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Xi Jinping physically attends any part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Xi Jinping physically attends some part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 515489 — Will Mark Zuckerberg attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

Blocking: the contracts concern different people, so their YES outcomes are not equivalent and can diverge in ordinary attendance outcomes. For example, Schumer may attend while Zuckerberg does not, or vice versa. This is not a difference in timing tolerance or a tie rule. Independently, outcome_verification marked timing and side mapping unverified, and pair_findings reported Material issues for missing Kalshi terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Material.**

The two selected YES outcomes concern different people, so they can diverge in an ordinary course of events. If Schumer attends and Zuckerberg does not, Kalshi YES pays while Polymarket YES does not; the same-direction hedge's Kalshi YES and Polymarket NO legs would both pay. The supplied outcome-verification checks leave timing and side mapping unverified, and the pair findings independently flag missing Kalshi terms and unverified ordinary-outcome checks as Material. Those checks reinforce that the pair is not established as equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Mark Zuckerberg is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Mark Zuckerberg is physically present during any part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for inauguration ceremonies, while Mark Zuckerberg is not physically present during any part of the ceremony. A divergence in the normal course of the event.

### Polymarket 515512 — Will Vladimir Putin attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern two different people, so their results can differ in an ordinary course of events. With the same-direction hedge (Kalshi YES and Polymarket NO), differing selected-YES outcomes produce a total payout of either $0 or $2 rather than $1. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; pair_findings independently flags missing Kalshi terms and unverifiable ordinary-outcome checks as Material. The mismatch in the underlying people makes the proposed hedge Blocking. No tie-boundary divergence is added; accepted_policy's boundary-only tie tolerance does not address this ordinary-course mismatch.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes concern different people, so ordinary attendance outcomes can make the same-direction YES/NO hedge pay something other than $1. The supplied outcome_verification labels the relationship identical, but its timing check is unverified, its side mapping is unverified, and passed is null. Independently, pair_findings marks both terms_missing and outcome_verification Material. These checks support a Material tier rather than equivalence; the stated boundary-only tie policy is not implicated.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Vladimir Putin is not physically present during any part of the ceremony. The selected YES outcomes differ. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present for the inauguration ceremonies, but Vladimir Putin is physically present during some part of the ceremony. The selected YES outcomes differ. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, while Vladimir Putin does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Vladimir Putin physically attends some part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 515513 — Will Volodymyr Zelensky attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes refer to different people: Kalshi tests Chuck Schumer's presence, while Polymarket tests Volodymyr Zelensky's physical attendance. Either person can attend without the other, so ordinary outcomes can make the YES results differ and the same-direction YES/NO hedge pay $0 or $2 rather than exactly $1. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; pair_findings independently flags material verification concerns. The contract wording supports a stronger conclusion: the pair is not outcome-equivalent.

**Model review 2 — proposed tier: Material.**

The contracts concern different people, so their Yes outcomes can diverge in ordinary circumstances: one person may attend while the other does not. That makes the same-direction YES/NO hedge capable of paying $0 or $2 rather than exactly $1. The supplied outcome_verification labels the relationship identical, but its timing check is unverified and its side-mapping check is unverified; independently, pair_findings flags missing Kalshi terms and unverified ordinary-outcome checks, each as Material. The early-close clause (ak2) concerns trading close, not a settlement cutoff. No boundary-only tie issue is implicated by the accepted policy.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present at the inauguration, while Volodymyr Zelensky is not physically present during any part of the ceremony. Kalshi YES pays 1 and Polymarket YES pays 0; holding Kalshi YES and Polymarket NO therefore pays 2 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Volodymyr Zelensky is physically present during part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. Kalshi YES pays 0 and Polymarket YES pays 1; holding Kalshi YES and Polymarket NO therefore pays 0 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present during the inauguration ceremonies, but Volodymyr Zelensky is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Volodymyr Zelensky is physically present during part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 515762 — Will Joe Rogan attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The contracts concern different people—Chuck Schumer and Joe Rogan—so their YES outcomes are not equivalent and ordinary attendance outcomes can make a YES/NO hedge pay either $0 or $2 rather than $1. The supplied outcome_verification independently reports an identical relationship, but its timing and side-mapping checks are unverified; its pair_findings also flag missing terms and ordinary-outcome verification as Material. Those checks do not overcome the distinct-person definitions in the supplied rules. The pair is therefore Blocking.

**Model review 2 — proposed tier: Material.**

The markets concern different people: Kalshi tests Chuck Schumer's presence, while Polymarket tests Joe Rogan's attendance. Therefore, their YES outcomes are not equivalent, and a same-direction hedge can pay either more or less than $1 in ordinary outcomes. The accepted time tolerance and boundary-only tie policy do not cover this difference. The supplied outcome_verification reports an identical relationship, but its timing and side-mapping checks are unverified; pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material. Those checks do not resolve the different named attendance conditions in the supplied rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for inauguration ceremonies, while Joe Rogan is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Joe Rogan is physically present during part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, but Joe Rogan does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Joe Rogan physically attends some part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 515763 — Will Elon Musk attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes concern different people: Kalshi resolves on Chuck Schumer's presence, while Polymarket resolves on Elon Musk's physical attendance. Their results can differ in ordinary circumstances, so holding YES on one and NO on the other is not a reliable $1 hedge. The supplied outcome_verification labels the relationship identical, but its own checks mark timing and side mapping unverified; the quoted market terms show the different attendee tests directly. The pair_findings independently flag outcome verification and missing terms as Material, consistent with a Material tier here.

**Model review 2 — proposed tier: Blocking.**

These are markets on different people, not equivalent outcomes: Schumer's presence does not determine whether Musk attends. In ordinary outcomes, either contract can resolve Yes while the other resolves No, producing a combined hedge payout of either $2 or $0 rather than $1. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; pair_findings independently flags missing terms and outcome verification as Material. Those checks do not overcome the direct mismatch in the outcome definitions.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present for the inauguration ceremonies, while Elon Musk physically attends part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Elon Musk does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Elon Musk is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present for the inauguration ceremonies, but Elon Musk is physically present during some part of the ceremony. A divergence in the normal course of the event.

### Polymarket 515764 — Will Javier Milei attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the selected YES outcomes concern different people, so ordinary outcomes can make both selected sides win or both lose, breaking the same-direction YES/NO hedge. The supplied rules directly identify Schumer for Kalshi and Milei for Polymarket, despite outcome_verification labeling the pair identical; its timing and side-mapping checks are unverified, and pair_findings independently flags outcome verification as Material. The early-close clause is trading metadata and does not alter the payout test.

**Model review 2 — proposed tier: Material.**

The two Yes outcomes are about different people, so ordinary attendance outcomes can make both selected sides win or both lose; the same-direction YES/NO hedge then pays $2 or $0 rather than $1. This is not a boundary-only issue or an accepted-policy difference. The supplied outcome_verification labels the relationship identical, but its timing check is unverified and its side-mapping check is unverified; the source outcome definitions themselves do not support identity. The pair_findings independently flag missing frozen Kalshi terms and an unverified ordinary-outcome check, both at Material tier.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Schumer is present for the inauguration ceremonies, while Milei does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Schumer is not present for the inauguration ceremonies, while Milei physically attends some part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present at the inauguration ceremonies, while Javier Milei is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present at the inauguration ceremonies, while Javier Milei is physically present during at least part of the ceremony. A divergence in the normal course of the event.

### Polymarket 516951 — Will Caitlyn Jenner attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The two YES outcomes concern different people, so they can resolve differently in ordinary circumstances; holding Kalshi YES and Polymarket NO does not reliably offset the selected-side payouts. The supplied outcome_verification also reports timing as unverified and selected-side mapping as unverified, and pair_findings independently flags missing terms and an unverified outcome. These checks reinforce that the proposed pair is not established as equivalent. The early-close clause is trading metadata, not a settlement cutoff.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people, so they can disagree in ordinary circumstances; the paired YES/NO positions therefore do not reliably return exactly $1. This merits Blocking. The supplied outcome_verification is an independent check: it labels the relationship identical, but its timing check is unverified and its side_mapping check is unverified. The independent pair_findings also report Material for missing Kalshi terms and Material for unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Caitlyn Jenner is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Caitlyn Jenner is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Caitlyn Jenner is physically present during part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 516952 — Will Stephen Baldwin attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The markets do not define the same event: Kalshi's Yes concerns Chuck Schumer, while Polymarket's Yes concerns Stephen Baldwin. In an ordinary outcome where Schumer attends and Baldwin does not, the selected-side payouts differ, so a same-direction YES/NO hedge does not lock in $1. This is a fundamental mismatch, warranting Blocking. Independently, the supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; the pair_findings separately flag missing Kalshi terms and outcome verification as Material. The trading-close clause is not a payout contingency.

**Model review 2 — proposed tier: Blocking.**

These are not equivalent outcomes: Kalshi Yes concerns Chuck Schumer's presence, while Polymarket Yes concerns Stephen Baldwin's physical attendance. For the same-direction hedge (Kalshi Yes plus Polymarket No), either person can attend while the other does not, producing a total payout of 0 or 2 rather than 1. The supplied outcome_verification labels the pair identical, but its timing and side-mapping checks are unverified; pair_findings independently flag missing Kalshi terms and unverified outcome checks as Material. Those checks do not establish that the two attendance outcomes are equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Stephen Baldwin is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, but Stephen Baldwin is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present for the inauguration ceremonies, but Stephen Baldwin is physically present during some part of the ceremony. A divergence in the normal course of the event.

### Polymarket 516953 — Will Chris Christie attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

This is not a hedge of the same event: Kalshi's YES concerns Chuck Schumer, while Polymarket's YES concerns Chris Christie. In an ordinary outcome where Schumer attends and Christie does not, the selected YES contracts pay 1 and 0, so YES on one venue and NO on the other do not total $1. The outcome_verification record labels the relationship identical but leaves timing and side mapping unverified; pair_findings independently flags missing terms and unverified ordinary-outcome checks as Material. Those checks do not overcome the different named people in the supplied market rules.

**Model review 2 — proposed tier: Blocking.**

The selected contracts concern different people: Kalshi resolves on Chuck Schumer's presence, while Polymarket resolves on Chris Christie's attendance. Their results can differ in ordinary outcomes, so YES on one and NO on the other is not a reliable $1 hedge. The supplied outcome-verification record labels the relationship identical, but its quoted rules identify different people and do not support that conclusion; its timing and side-mapping checks are also unverified. The supplied pair findings flag missing frozen terms and unverified outcome checks as Material, independently consistent with rejecting the pair.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Chris Christie does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, but Chris Christie does not attend. The selected Kalshi YES pays 1 and the selected Polymarket YES pays 0; the proposed hedge legs (Kalshi YES and Polymarket NO) therefore pay 2 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer does not attend the inauguration ceremonies, but Chris Christie does attend. The selected Kalshi YES pays 0 and the selected Polymarket YES pays 1; the proposed hedge legs (Kalshi YES and Polymarket NO) therefore pay 0 in total. A divergence in the normal course of the event.

### Polymarket 517036 — Will Benjamin Netanyahu attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the markets resolve on attendance by different people, so their YES outcomes are not complements or duplicates. In an ordinary scenario where Schumer attends and Netanyahu does not, the YES/NO hedge pays $2 total; if Netanyahu attends and Schumer does not, it pays $0. The markets also specify different evidence standards. Independent checks: outcome_verification reports relationship "identical," but its timing check is unverified and its side-mapping check is unverified; pair_findings independently assigns Material to terms_missing and outcome_verification.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes concern different people, so their attendance can differ in an ordinary course of events. With the same-direction hedge (Kalshi YES and Polymarket NO), either mismatch makes the combined payout 0 or 2 rather than 1. The Polymarket rule defines physical attendance and names video/photo evidence with credible reporting as a secondary source; the Kalshi rule names only Chuck Schumer's presence and the New York Times as its settlement source. The terms supplied do not establish identical outcomes.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Schumer is present for the inauguration ceremonies, while Netanyahu is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Netanyahu is physically present during some part of the ceremony, while Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Benjamin Netanyahu is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Benjamin Netanyahu is physically present during part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 517694 — Will Alexandria Ocasio-Cortez attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Kalshi tests whether Chuck Schumer is present, while Polymarket tests whether Alexandria Ocasio-Cortez attends. Their outcomes can differ in ordinary circumstances, so holding YES on one venue and NO on the other can pay either $0 or $2 rather than exactly $1. The supplied outcome_verification reports timing as unverified and side mapping as unverified, and pair_findings independently marks missing terms and outcome verification Material; neither check establishes equivalence. The pair is Blocking because the underlying events are not the same.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes concern different people, so they can diverge in ordinary event outcomes: Schumer may attend without Ocasio-Cortez, or vice versa. Under the same-direction mapping, either case makes the combined payout differ from $1. The supplied outcome_verification labels the outcomes identical, but its timing and side-mapping checks are unverified; independently, the quoted definitions identify distinct people and attendance tests. The pair_findings separately flags missing frozen Kalshi terms and unverified ordinary-outcome checks, both at Material tier.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Alexandria Ocasio-Cortez is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Alexandria Ocasio-Cortez is physically present during the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Alexandria Ocasio-Cortez is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Alexandria Ocasio-Cortez is physically present during part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 518371 — Will Jair Bolsonaro attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes are about different people: Kalshi resolves on Chuck Schumer's presence, while Polymarket resolves on Jair Bolsonaro's physical attendance. Either person can attend without the other, so the same-direction YES/NO hedge is not a reliable offset in ordinary outcomes. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified; the quoted market rules instead establish distinct event subjects. The pair_findings' terms_missing and outcome_verification concerns are consistent with treating the pair as non-equivalent.

**Model review 2 — proposed tier: Blocking.**

The markets do not describe the same event: Kalshi concerns Chuck Schumer's presence, while Polymarket concerns Jair Bolsonaro's attendance. For example, Schumer can be present while Bolsonaro is absent, producing different YES outcomes and a two-dollar combined payout for the same-direction hedge. This is a substantive ordinary-outcome mismatch, not a timing-tolerance or tie-boundary issue, so the pair is Blocking. As independent checks, the supplied outcome_verification labels the relationship identical but leaves timing and side mapping unverified; the pair_findings separately flags missing terms and unverified ordinary-outcome checks as Material. The quoted market definitions contradict the identical relationship claim.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for Trump's second-inauguration ceremonies, while Jair Bolsonaro does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Jair Bolsonaro physically attends any part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Jair Bolsonaro is not physically present during any part of the ceremony. A divergence in the normal course of the event.

### Polymarket 518939 — Will Eric Adams attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Kalshi asks whether Chuck Schumer is present, while Polymarket asks whether Eric Adams attends. They are not complementary outcomes of the same event, so the same-direction YES/NO hedge can pay $0 or $2 in an ordinary scenario. The supplied outcome-verification record labels the relationship identical, but its own timing and side-mapping checks are unverified; the quoted market rules show the people differ. The pair findings also flag missing Kalshi terms and unverified ordinary-outcome checks, consistent with treating this pair as blocking rather than equivalent.

**Model review 2 — proposed tier: Blocking.**

The markets concern different people: Kalshi YES is Chuck Schumer attending, while Polymarket YES is Eric Adams attending. Their selected YES outcomes are not identical or linked, so ordinary attendance outcomes can make the same-direction YES/NO hedge pay either $0 or $2 rather than $1. The supplied outcome_verification labels the relationship identical but leaves timing and side mapping unverified; the pair_findings separately flag missing Kalshi terms and unverified ordinary-outcome checks as Material. These checks do not resolve the mismatch in the quoted outcome definitions.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for Donald Trump's second-inauguration ceremonies, while Eric Adams does not physically attend any part of the ceremony. Kalshi YES pays 1; Polymarket YES pays 0 because its terms say otherwise resolves No. The same-direction hedge (Kalshi YES plus Polymarket NO) therefore pays 2 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, while Eric Adams is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Eric Adams is physically present during part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 518940 — Will Tom Brady attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people, so their attendance can differ during the same event. For example, Schumer can attend while Brady does not, or Brady can attend while Schumer does not; either situation makes the YES/NO hedge pay a total other than $1. The outcome_verification check reports timing as unverified and side mapping as unverified, and pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material. These checks support treating the pair as unsuitable despite the distinct, directly evident outcome definitions.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Chuck Schumer on Kalshi and Tom Brady on Polymarket. Their attendance can vary independently, so holding YES on one venue and NO on the other does not create a reliable offset and can produce a total payout other than $1 in ordinary outcomes. The supplied outcome_verification labels the relationship identical, but its own timing and side-mapping checks are unverified, and the quoted market terms show the distinct subjects.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is physically present for the inauguration ceremonies, but Tom Brady is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Tom Brady is physically present during any part of the inauguration ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present at the inauguration ceremonies, but Tom Brady is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Tom Brady is physically present during any part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The inauguration does not occur as scheduled, and the markets' terms do not establish a shared treatment for that contingency. A payout in this situation is not determined by the rules.

### Polymarket 518947 — Will Brad Garlinghouse attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: these YES outcomes concern different people, so an ordinary outcome in which Chuck Schumer attends and Brad Garlinghouse does not makes Kalshi YES pay 1 and Polymarket YES pay 0; the same-direction hedge then pays 2 rather than 1. The supplied outcome-verification record labels the relationship identical, but its timing and side-mapping checks are unverified, and the pair findings separately flag missing frozen terms and unverified ordinary-outcome checks. The terms themselves establish the attendee mismatch. Kalshi's early-close clause concerns trading close, not settlement.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Chuck Schumer on Kalshi and Brad Garlinghouse on Polymarket. In ordinary circumstances one can attend while the other does not, so the proposed YES/NO hedge can pay either $2 or $0 rather than exactly $1. Although the supplied outcome_verification labels the relationship identical, its timing and side-mapping checks are unverified; pair_findings also flags missing Kalshi terms and an unverified ordinary-outcome comparison. Those independent checks do not resolve the substantive mismatch in the quoted outcome definitions.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for inauguration ceremonies at Donald Trump's second inauguration, while Brad Garlinghouse is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, but Brad Garlinghouse does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Brad Garlinghouse physically attends part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 518948 — Will  Giorgia Meloni attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes concern different people, so they can differ in an ordinary course of the same inauguration; the hedge is therefore not payout-equivalent. The supplied outcome_verification also leaves timing and side mapping unverified, and pair_findings identifies missing Kalshi terms and unverified ordinary-outcome checks as Material. The Kalshi early-close clause is trading metadata, not a settlement cutoff.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are about different people: Chuck Schumer on Kalshi and Giorgia Meloni on Polymarket. Their attendance can differ in ordinary circumstances, so holding Kalshi YES and Polymarket NO does not reliably produce a $1 total. The supplied outcome_verification calls the relationship identical, but its timing and side-mapping checks are unverified; pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material. Those independent checks reinforce that equivalence has not been established, while the explicit difference in named attendees makes the hedge Blocking. The early-close clause (ak2) concerns trading and does not supply an outcome or settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Giorgia Meloni is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is not present for the inauguration ceremonies, but Giorgia Meloni is physically present during some part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, while Giorgia Meloni does not physically attend any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Giorgia Meloni physically attends part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 518949 — Will Sam Altman attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The pair is not outcome-equivalent: Kalshi asks whether Chuck Schumer is present, while Polymarket asks whether Sam Altman is physically present. Either person can attend without the other, so a same-direction YES/NO hedge can pay 0 or 2 in ordinary outcomes. The supplied outcome_verification labels the relationship identical, but its timing check is unverified and its side mapping is unverified; pair_findings independently flags missing terms and unverified ordinary-outcome checks as Material. Those checks do not overcome the different named attendance subjects stated in the rules. No opposite-direction pair is supplied.

**Model review 2 — proposed tier: Blocking.**

The markets resolve on the attendance of different people, so they do not describe the same event. In ordinary outcomes, either person can attend while the other does not, causing the same-direction YES/NO hedge to pay something other than $1 in total. The supplied pair findings also flag unverified ordinary-outcome checks and missing frozen Kalshi terms; those verification checks do not make the distinct outcome definitions equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, but Sam Altman is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Sam Altman is physically present during part of the inauguration ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present at the inauguration ceremonies, while Sam Altman is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Sam Altman is physically present during part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 518950 — Will Nayib Bukele attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Kalshi tests Chuck Schumer's presence, while Polymarket tests Nayib Bukele's. Either person can attend without the other, so the same-direction YES/NO hedge can pay $0 or $2 rather than exactly $1 in ordinary event outcomes. The supplied outcome_verification says the relationship is identical, but its own timing and side-mapping checks are unverified; the quoted outcome rules do not support identity. The supplied pair_findings also flag missing Kalshi terms and unverified ordinary-outcome checks. No opposite-direction pair was supplied.

**Model review 2 — proposed tier: Blocking.**

These YES outcomes concern different people: Chuck Schumer on Kalshi and Nayib Bukele on Polymarket. Their attendance can vary independently in ordinary circumstances, so the paired YES/NO positions can pay 0 or 2 rather than reliably totaling 1. The independent outcome_verification reports timing as unverified and side mapping as unverified; pair_findings also flags missing Kalshi terms and material verification uncertainty. Those checks do not establish equivalence, and the substantive outcome definitions show the mismatch.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, but Nayib Bukele is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Nayib Bukele is physically present during some part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, but Nayib Bukele is not physically present during any part of the ceremony. A divergence in the normal course of the event.

### Polymarket 518951 — Will Viktor Orban attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The contracts concern different people, so their Yes outcomes are not complements and can diverge in ordinary circumstances. Kalshi identifies Chuck Schumer, while Polymarket identifies Viktor Orban; a same-direction hedge can therefore pay either $0 or $2 rather than exactly $1. The supplied outcome_verification labels the relationship identical, but its timing check is unverified and its side mapping is unverified; pair_findings also flags outcome verification as Material. The underlying outcome definitions themselves show the substantive mismatch, which makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes concern different people, so their truth values can diverge during ordinary event outcomes: the same-direction YES/NO hedge can pay either $0 or $2 rather than $1. The supplied outcome_verification independently labels the relationship identical, but its timing and side-mapping checks are unverified; the quoted definitions show distinct people and distinct attendance tests. The supplied pair_findings independently flags missing terms and unverified ordinary-outcome checks as Material. Those findings reinforce unresolved verification concerns, but do not make these different propositions equivalent; the practical mismatch warrants Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer attends the inauguration ceremonies, while Viktor Orban does not physically attend any part of the ceremony. The held legs are Kalshi Yes and Polymarket No. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Viktor Orban physically attends some part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. The held legs are Kalshi Yes and Polymarket No. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Viktor Orban is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Viktor Orban is physically present during part of the ceremony, while Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.

### Polymarket 519009 — Will Shou Chew attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different people: Kalshi resolves on Chuck Schumer's presence, while Polymarket resolves on Shou Chew's physical attendance. Either person can attend without the other, so the paired Kalshi YES and Polymarket NO positions can pay $2 or $0 rather than exactly $1 in ordinary circumstances. The verifier's claimed identical relationship is not supported by the quoted definitions: its timing and side-mapping checks are unverified, and its findings identify material missing terms and unverified ordinary-outcome checks. Those independent checks reinforce the blocking assessment. The accepted time tolerance and boundary-only tie policy do not account for these divergences.

**Model review 2 — proposed tier: Blocking.**

These are contracts about different people: Chuck Schumer on Kalshi and Shou Chew on Polymarket, so their YES outcomes are not complements and cannot form a reliable hedge. For example, Schumer can attend while Chew does not, producing a total payout of $2 for the same-direction YES/NO position. The supplied outcome_verification independently reports timing and side mapping as unverified, and pair_findings flags missing Kalshi terms and unverified ordinary-outcome checks as Material. Those checks reinforce that equivalence is not established; the distinct outcome subjects are independently sufficient for a Blocking tier. No opposite-direction pair was supplied.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for inauguration ceremonies, but Shou Chew is not physically present during any part of the ceremony. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Shou Chew is physically present during some part of the ceremony, but Chuck Schumer is not present for the inauguration ceremonies. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chuck Schumer is present for the inauguration ceremonies, while Shou Chew is not physically present during any part of the ceremony. A divergence in the normal course of the event.


## 38. KXINAUG-25-EM

**Kalshi market:** Who will be at Trump's inauguration?

**Your initial decision:** match.

**Your initial reason:** No written reason saved.

### Polymarket 515763 — Will Elon Musk attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The supplied outcome-verification record calls the relationship identical, but its timing and side-mapping checks are unverified, and its pair findings flag both missing Kalshi terms and unverified ordinary-outcome checks as Material. The definitions are not fully aligned: Kalshi refers to presence for inauguration ceremonies and names The New York Times as its settlement source, while Polymarket expressly requires physical attendance during any part of the presidential inauguration ceremony and uses video/photo evidence or a consensus of credible reporting. That leaves a plausible difference in both event scope and evidence used to settle. The early-close clause is trading metadata and does not create a payout divergence. The accepted time tolerance and boundary-tie policy do not account for the identified scope/evidence difference.

**Model review 2 — proposed tier: Material.**

The core event is substantially aligned, but the Kalshi text does not define what counts as being “present for inauguration ceremonies,” while Polymarket expressly requires physical attendance during some part of the ceremony and ties the event to the date currently scheduled for January 20, 2025 ET. The supplied outcome-verification record leaves timing and side mapping unverified, and its pair findings flag missing terms and unverified ordinary-outcome checks. Those unresolved scope and verification differences make the proposed hedge materially uncertain; the supplied text does not establish a separate opposite-direction pair.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Musk attends an inauguration-related ceremony covered by Kalshi's plural 'inauguration ceremonies' but is not physically present during any part of the presidential inauguration ceremony specified by Polymarket; Kalshi's settlement source reports him present at the former, while Polymarket's stated definition is not met. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Musk is physically present during the presidential inauguration ceremony, with video or photographic evidence establishing attendance, but The New York Times settlement reporting used for Kalshi says he was not present or does not establish his presence. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Musk is present for an inauguration-related ceremony or ceremony event, but is not physically present during any part of the presidential inauguration ceremony itself. This could satisfy Kalshi's broader, undefined “inauguration ceremonies” wording while failing Polymarket's express physical-attendance test. A divergence in the normal course of the event.


## 39. KXINAUG-25-MO

**Kalshi market:** Who will be at Trump's inauguration?

**Your initial decision:** match.

**Your initial reason:** No written reason saved.

### Polymarket 512236 — Will Michelle Obama attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The underlying attendance question is broadly aligned, but Polymarket expressly anchors the event to the inauguration scheduled for January 20, 2025 ET, whereas Kalshi refers to the second inauguration without that date limitation. A postponement followed by attendance could therefore produce different outcomes. The settlement evidence also differs: Kalshi names The New York Times, while Polymarket specifies video and photographic evidence as primary and a consensus of credible reporting as additional evidence. The supplied independent checks do not establish equivalence: outcome_verification labels the relationship identical but leaves timing unverified and side mapping unverified; pair_findings separately flags missing Kalshi terms and an outcome-verification issue as Material.

**Model review 2 — proposed tier: Material.**

The core event appears closely aligned, and the verifier labels the relationship identical, but that label is not conclusive: its timing check is unverified and its side-mapping check is unverified. The pair findings also flag missing frozen Kalshi terms and an unverified ordinary-outcome check. The texts differ in scope: Kalshi refers to being present for inauguration ceremonies, while Polymarket requires physical attendance during any part of the presidential inauguration ceremony. For example, presence at a separate inaugural ceremony without attendance at the presidential ceremony could plausibly separate the outcomes. The accepted 60-second tolerance and boundary-only tie policy do not address this scope difference.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** The inauguration is postponed from January 20, 2025, and Michelle Obama attends the later ceremony. Kalshi's rule covers presence at the second inauguration; Polymarket's Yes condition is tied to the inauguration currently scheduled for January 20, 2025, with otherwise resolving No. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Michelle Obama attends the January 20 ceremony, video or photographs establish her physical attendance, but The New York Times reports that she was not present. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Michelle Obama is present at a separate ceremony that qualifies as one of the inauguration ceremonies at Donald Trump's second inauguration, but is not physically present during any part of the presidential inauguration ceremony. A divergence in the normal course of the event.


## 40. KXINAUG-25-XJ

**Kalshi market:** Who will be at Trump's inauguration?

**Your initial decision:** match.

**Your initial reason:** No written reason saved.

### Polymarket 515473 — Will Xi Jinping attend presidential inauguration?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The explicit Yes definitions are close but not fully aligned: Kalshi refers to being present for the inauguration ceremonies, while Polymarket defines attendance as physical presence during any part of the ceremony. A peripheral inauguration-related ceremony could therefore create a boundary divergence. The supplied outcome_verification reports timing as unverified, and pair_findings independently flags missing Kalshi product terms and unverified ordinary-outcome checks as Material; those checks reinforce that equivalence is not established, but do not themselves establish a payout divergence.

**Model review 2 — proposed tier: Material.**

The wording is close but not demonstrably identical: Kalshi resolves on Xi being present for inauguration ceremonies, while Polymarket specifically requires physical attendance during any part of the presidential inauguration ceremony. Their settlement evidence also differs: Kalshi names The New York Times, while Polymarket specifies video and photographic evidence with credible reporting as an additional basis. The supplied outcome_verification reports timing as unverified and side mapping as unverified, and pair_findings independently flags missing Kalshi terms and an unverified ordinary outcome. These limitations support a Material tier rather than treating the hedge as equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether The New York Times, Video and photographic evidence is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_edge (Material):** Xi Jinping is present at an inauguration-related ceremony associated with Donald Trump's second inauguration, but is not physically present during any part of the presidential inauguration ceremony itself. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Xi is present at a separate inauguration ceremony or inauguration-related ceremony, but is not physically present during any part of the presidential inauguration ceremony itself. This could satisfy Kalshi's broader stated condition while failing Polymarket's explicit attendance definition. A divergence in the normal course of the event.
- **judge_disagreement (Material):** The two judge runs reached different tiers (Material, Blocking).


## 41. KXCRITICSFOREIGN-25-EP

**Kalshi market:** Will Emilia Pérez win Best Foreign Language Film at the Critics Choice Awards?

**Your initial decision:** capped.

**Your initial reason:** If there is a tie or no winner, Polymarket uses alphabetical order. Probably unlikely

### Polymarket 521864 — Will 'Emilia Pérez' win Best Foreign Language Film in the 2025 Critics' Choice Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The outcome_verification check independently fails on timing: Kalshi's rules associate the 30th awards with January 12, 2025, while Polymarket describes the awards as presented February 7, 2025, honoring 2024 achievements; the verifier characterizes the reference periods as 2025 versus 2024. The pair_findings independently flags the ordinary outcomes as different and rates that check Blocking, as well as noting missing frozen Kalshi terms at Material. This is a material identity mismatch in the event being resolved, not merely a timing tolerance or tie-boundary issue, so the same-direction proposal is Blocking.

**Model review 2 — proposed tier: Blocking.**

Blocking: the supplied terms do not establish the same award period or event. Kalshi identifies the 30th Critics Choice Awards as expected on January 12, 2025, while Polymarket describes the awards as presented February 7, 2025, honoring achievements in 2024. The independent outcome_verification check also fails timing, and pair_findings separately reports a Blocking outcome-verification issue and Material missing Kalshi terms. Polymarket additionally has an alphabetical fallback for a missing winner or tie that Kalshi does not state.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Critics Choice Association, Critics Choice Awards is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Emilia Pérez wins Best Foreign Language Film at the event associated with the January 12, 2025 date in Kalshi's rules, but does not win the award described by Polymarket as the 30th Critics' Choice Awards presented February 7, 2025, honoring 2024 achievements. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Emilia Pérez wins the Best Foreign Language Film award at the event identified by Kalshi, but does not win the award identified by Polymarket. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No winner is declared by Polymarket's cutoff, and Emilia Pérez is the nominated film whose title's first word comes first alphabetically; Kalshi's award has no winner, so Emilia Pérez has not won it. rare_probability is not set (TODO: team decision).


## 42. KXCRITICSFOREIGN-25-F

**Kalshi market:** Will Flow win Best Foreign Language Film at the Critics Choice Awards?

**Your initial decision:** capped.

**Your initial reason:** Might diverge in case there is no winner or a tie

### Polymarket 521865 — Will 'Flow' win Best Foreign Language Film in the 2025 Critics' Choice Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The supplied outcome-verification result independently flags a timing mismatch: it identifies Kalshi's reference period as 2025 and Polymarket's as 2024, and reports that the proposed ordinary outcomes differ. The cited rules describe both as the 30th award, but do not resolve that period discrepancy. The verifier also leaves side mapping unverified, and the pair findings identify missing Kalshi product terms as Material and the outcome verification as Blocking. The stated Polymarket tie/no-winner fallback has no corresponding Kalshi term in the supplied evidence, which adds settlement uncertainty. These issues prevent treating the same-direction YES/NO position as an equivalent $1 hedge.

**Model review 2 — proposed tier: Blocking.**

Blocking for the same-direction hedge: the supplied outcome-verification check independently marks timing as failed and says the named events concern different periods (Kalshi 2025 versus Polymarket 2024); its side mapping is unverified. A concrete split between those award results makes YES on one venue and NO on the other fail to pay exactly $1. The supplied pair findings also flag outcome verification as Blocking and referenced Kalshi product terms as missing (Material). The Polymarket tie/no-winner fallback is separately captured in its fields; it is not treated as a divergence based only on a tie, consistent with the accepted policy.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Critics Choice Association, Critics Choice Awards is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Under the verifier-identified period distinction, Flow wins the Kalshi-referenced 2025 award, but another film wins the Polymarket-referenced award for 2024 achievements. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Flow wins the Best Foreign Language Film award for the 2024 achievements recognized at the Critics' Choice Awards presented on February 7, 2025, but does not win the Best Foreign Language Film award at the 30th Critics Choice Awards Kalshi identifies as expected on January 12, 2025. A divergence in the normal course of the event.


## 43. KXCRITICSFOREIGN-25-GT

**Kalshi market:** Will Grand Tour win Best Foreign Language Film at the Critics Choice Awards?

**Your initial decision:** rejected.

**Your initial reason:** No matching contract

### Polymarket 521863 — Will 'All We Imagine as Light' win Best Foreign Language Film in the 2025 Critics' Choice Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The proposed same-direction hedge pairs YES on Grand Tour with NO on All We Imagine as Light, two different named films, and the documents describe different award reference periods: Kalshi identifies the 30th awards expected in January 2025, while Polymarket describes the 2025 presentation as honoring 2024 achievements. Thus ordinary outcomes can make both selected YES contracts pay or neither pay, so their YES/NO hedge legs need not total $1. The independent outcome-verification check also fails on timing (2025 versus 2024), and the pair findings separately flag missing frozen Kalshi terms and a blocking outcome mismatch. Polymarket's explicit tie/no-winner alphabetical fallback is not matched by a stated Kalshi fallback.

**Model review 2 — proposed tier: Blocking.**

Blocking: the supplied outcome verification identifies a mismatch in the reference periods (2025 for Kalshi versus 2024 for Polymarket), and the selected films are different. A YES/NO hedge therefore does not reliably cover complementary outcomes; ordinary award results can produce a payout other than $1 in total. Polymarket also supplies a no-winner/tie alphabetical fallback that is not stated in the Kalshi evidence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Critics Choice Association, Critics Choice Awards is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Grand Tour wins Best Foreign Language Film at the Kalshi-described 30th Critics Choice Awards, while All We Imagine as Light does not win the Polymarket-described award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** All We Imagine as Light wins the Polymarket-described award, while Grand Tour does not win the Kalshi-described award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** All We Imagine as Light wins the 2024 achievement-period award described by Polymarket, while Grand Tour does not win Best Foreign Language Film at the Kalshi-referenced 30th Critics Choice Awards. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Grand Tour wins the Kalshi-referenced award, while All We Imagine as Light does not win the award described by Polymarket. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No winner is declared by Polymarket's deadline, and All We Imagine as Light is the nominated film whose title's first word comes first alphabetically; Grand Tour has not won the Kalshi-referenced award. rare_probability is not set (TODO: team decision).

### Polymarket 521864 — Will 'Emilia Pérez' win Best Foreign Language Film in the 2025 Critics' Choice Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

Blocking for the same-direction hedge: the selected YES outcomes concern different films, and the supplied outcome-verification check independently identifies a difference in reference periods (2025 versus 2024). In an ordinary award result, one selected film can win while the other does not; then Kalshi YES and Polymarket NO do not combine to a fixed $1. The Polymarket fallback for a tie or no declared winner adds another distinct settlement rule. The stated accepted policy does not cure these ordinary outcome differences.

**Model review 2 — proposed tier: Blocking.**

Blocking: these are not equivalent award outcomes. Kalshi asks whether Grand Tour won at the 30th Critics Choice Awards, while Polymarket asks whether Emilia Pérez won and describes the awards as honoring filmmaking achievements in 2024. The supplied outcome verification independently flags the periods as different (2025 versus 2024), and the pair findings say the proposed ordinary outcomes differ. The Polymarket alphabetical fallback for a tie is stated in its terms; the tie-only case is not treated as a divergence under the accepted boundary-only-tie policy. Kalshi's early-close clause is trading metadata, not a payout rule.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Critics Choice Association, Critics Choice Awards is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Emilia Pérez wins the Polymarket award, while Grand Tour does not win the Kalshi award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Grand Tour wins the Kalshi award, while Emilia Pérez does not win the Polymarket award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Grand Tour wins Best Foreign Language Film at the 30th Critics Choice Awards, while Emilia Pérez does not win the Polymarket award. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No winner is declared by June 30, 2025, 11:59 PM ET, and Emilia Pérez is the nominated film whose title's first word comes first alphabetically; Grand Tour has not won the Kalshi award. rare_probability is not set (TODO: team decision).

### Polymarket 521865 — Will 'Flow' win Best Foreign Language Film in the 2025 Critics' Choice Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different films: Grand Tour on Kalshi and Flow on Polymarket, so their YES/NO hedge is not complementary and can pay 0 or 2 rather than exactly 1. The supplied outcome_verification independently fails its timing check, identifying a 2025-versus-2024 reference-period difference, and the pair_findings separately flag the proposed ordinary outcomes as different (Blocking) and Kalshi terms as not frozen (Material). The different-film outcome mismatch alone warrants Blocking. The Polymarket tie/no-winner alphabetical fallback is stated in its terms; Kalshi provides no corresponding tie rule.

**Model review 2 — proposed tier: Blocking.**

The pair does not test the same outcome: Kalshi asks whether Grand Tour wins at the 30th Critics Choice Awards, while Polymarket asks whether Flow wins an award described as honoring achievements in 2024. Consequently, ordinary outcomes can make the two selected YES contracts disagree, causing the same-direction hedge (Kalshi YES plus Polymarket NO) to pay either $0 or $2 rather than $1. Polymarket also has an explicit alphabetical fallback for a tie or no declared winner, while Kalshi's supplied rules do not state a corresponding fallback. The outcome-verification evidence independently flags the different periods, and the pair findings flag the proposed ordinary outcomes as different.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Critics Choice Association, Critics Choice Awards is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Grand Tour wins Best Foreign Language Film at the 30th Critics Choice Awards, while Flow does not win the Polymarket award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Flow wins the Critics' Choice Movie Award for Best Foreign Language Film, while Grand Tour does not win the Kalshi award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Grand Tour wins Best Foreign Language Film at the Kalshi 30th Critics Choice Awards, but Flow does not win the Polymarket award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Flow wins the Polymarket award, but Grand Tour does not win Best Foreign Language Film at the Kalshi 30th Critics Choice Awards. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The Polymarket award is tied, and Flow is the nominated film whose title's first word comes first alphabetically; Grand Tour does not win the Kalshi award. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** No Polymarket award winner is declared by the cutoff, and Flow is the nominated film whose title's first word comes first alphabetically; Grand Tour does not win the Kalshi award. rare_probability is not set (TODO: team decision).

### Polymarket 521866 — Will 'I’m Still Here' win Best Foreign Language Film in the 2025 Critics' Choice Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes ask whether two different films win, so ordinary award results can make the YES payouts differ and the proposed same-direction YES/NO hedge need not return exactly $1. The outcome_verification check independently fails on timing (2025 versus 2024 reference periods) and leaves side mapping unverified; pair_findings independently flags missing frozen Kalshi terms and a Blocking outcome-verification issue. The Polymarket no-winner/tie fallback is also not stated for Kalshi. These uncertainties prevent treating the pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

The ordinary outcomes do not refer to clearly equivalent eligibility periods: the Kalshi wording covers the award at the 30th Critics Choice Awards, while Polymarket explicitly describes the 2025 ceremony as honoring 2024 achievements. A concrete split is possible if Grand Tour wins the Kalshi award while I’m Still Here does not win the Polymarket award: the selected YES contracts then pay 1 and 0, so the YES-Kalshi/NO-Polymarket hedge pays 2. The supplied independent outcome_verification also fails its timing check, identifying 2025 versus 2024 reference periods; pair_findings independently labels outcome verification Blocking and terms_missing Material. Kalshi’s early-close clause is trading metadata, not a settlement cutoff. Polymarket’s tie and no-winner-by-deadline alphabetical fallback is captured above; the supplied Kalshi rules state no corresponding tie or no-winner fallback.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Critics Choice Association, Critics Choice Awards is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The award is presented and Grand Tour wins Best Foreign Language Film, while I’m Still Here does not win. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The award is presented and I’m Still Here wins Best Foreign Language Film, while Grand Tour does not win. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Grand Tour wins Best Foreign Language Film at the 30th Critics Choice Awards, but I’m Still Here does not win the Polymarket-defined award for the 2024 achievements. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No award winner is declared by the Polymarket deadline, and Grand Tour is nominated and is alphabetically first among the nominated film titles. The judge reported a divergence whose stated payouts do not differ.

### Polymarket 521867 — Will 'Kneecap' win Best Foreign Language Film in the 2025 Critics' Choice Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi concerns Grand Tour winning at the 30th Critics Choice Awards, while the Polymarket description identifies the 30th awards as honoring achievements in 2024 and asks whether Kneecap wins. The supplied outcome verification independently flags the periods as different (Kalshi 2025 versus Polymarket 2024) and reports that the proposed ordinary outcomes differ. Thus ordinary winner outcomes can make the same-direction YES/NO hedge pay other than $1. Polymarket also specifies a no-winner/tie alphabetical fallback that Kalshi's supplied rules do not state; that does not cure the primary mismatch.

**Model review 2 — proposed tier: Blocking.**

Blocking: the selected YES outcomes concern different films, and the supplied rules also describe different reference periods: Kalshi says the awards are expected January 12, 2025, while Polymarket says the event honors 2024 achievements and is presented February 7, 2025. Thus ordinary outcomes can make the selected YES payouts differ, so the YES/NO hedge need not pay exactly $1. The supplied outcome_verification independently flags a timing mismatch, and pair_findings independently labels outcome verification Blocking because the proposed ordinary outcomes differ; it also notes Kalshi terms could not be frozen. The accepted boundary-only tie policy does not address these mismatches.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Critics Choice Association, Critics Choice Awards is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Grand Tour wins Best Foreign Language Film at the Kalshi 30th Critics Choice Awards, while Kneecap does not win Best Foreign Language Film in the Polymarket event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Kneecap wins Best Foreign Language Film in the Polymarket event, while Grand Tour does not win Best Foreign Language Film at the Kalshi event. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Grand Tour wins the Kalshi-referenced award, while Kneecap does not win the Polymarket-referenced award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Kneecap wins the Polymarket-referenced award, while Grand Tour does not win the Kalshi-referenced award. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No winner is declared by the Polymarket cutoff, and Kneecap is the nominated film whose title's first word comes first alphabetically; Grand Tour is not a winner. rare_probability is not set (TODO: team decision).
- **divergence_edge (Material):** There is a tie, and the Polymarket alphabetical tie-break selects Kneecap while Grand Tour is not a winner under the Kalshi rule. rare_probability is not set (TODO: team decision).

### Polymarket 521868 — Will 'The Seed of the Sacred Fig' win Best Foreign Language Film in the 2025 Critics' Choice Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The proposed same-direction hedge pairs YES on Grand Tour with NO on All We Imagine as Light, two different named films, and the documents describe different award reference periods: Kalshi identifies the 30th awards expected in January 2025, while Polymarket describes the 2025 presentation as honoring 2024 achievements. Thus ordinary outcomes can make both selected YES contracts pay or neither pay, so their YES/NO hedge legs need not total $1. The independent outcome-verification check also fails on timing (2025 versus 2024), and the pair findings separately flag missing frozen Kalshi terms and a blocking outcome mismatch. Polymarket's explicit tie/no-winner alphabetical fallback is not matched by a stated Kalshi fallback.

**Model review 2 — proposed tier: Blocking.**

Blocking: the supplied outcome verification identifies a mismatch in the reference periods (2025 for Kalshi versus 2024 for Polymarket), and the selected films are different. A YES/NO hedge therefore does not reliably cover complementary outcomes; ordinary award results can produce a payout other than $1 in total. Polymarket also supplies a no-winner/tie alphabetical fallback that is not stated in the Kalshi evidence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Critics Choice Association, Critics Choice Awards is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Grand Tour wins Best Foreign Language Film at the Kalshi-described 30th Critics Choice Awards, while All We Imagine as Light does not win the Polymarket-described award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** All We Imagine as Light wins the Polymarket-described award, while Grand Tour does not win the Kalshi-described award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** All We Imagine as Light wins the 2024 achievement-period award described by Polymarket, while Grand Tour does not win Best Foreign Language Film at the Kalshi-referenced 30th Critics Choice Awards. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Grand Tour wins the Kalshi-referenced award, while All We Imagine as Light does not win the award described by Polymarket. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No winner is declared by Polymarket's deadline, and All We Imagine as Light is the nominated film whose title's first word comes first alphabetically; Grand Tour has not won the Kalshi-referenced award. rare_probability is not set (TODO: team decision).


## 44. KXEOCOUNTDAY1B-25JAN20-32.0

**Kalshi market:** Will Trump issue between 30 to 34 executive orders on day one?

**Your initial decision:** rejected.

**Your initial reason:** Not equivalent

### Polymarket 519254 — Will Trump issue less than 100 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The outcomes are not equivalent: Kalshi tests a 30–34 count on January 20 beginning at 12:00 PM ET, while Polymarket counts orders issued and signed across January 20–27. Thus the day-one bucket can disagree with the week-long result in ordinary outcomes. The supplied outcome_verification independently reports the operator, strike, bucket, timing, and side-mapping checks as unverified; pair_findings independently flags missing terms and outcome verification as Material. The supplied verification label of “identical” does not resolve those unsupported or materially different terms.

**Model review 2 — proposed tier: Material.**

The markets cover materially different periods and outcomes: Kalshi asks about a 30–34 order bucket beginning at noon ET on January 20, while the Polymarket title asks whether the first-week total is below 100. Their YES outcomes can therefore coincide, making a same-direction YES/NO hedge pay other than $1. The supplied outcome_verification independently flags the operator, bucket, timing, and side mapping as unverified, and pair_findings separately rates missing terms and outcome verification Material. The supplied excerpts do not specify any cancellation, postponement, abandonment, forfeit, revision, tie, or void treatment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Between 30 and 34 Executive Orders are issued on January 20 starting at 12:00 PM ET, but the total for January 20–27 is not less than 100. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Fewer than 100 Executive Orders are issued and signed during January 20–27, while the January 20 count starting at 12:00 PM ET is outside the 30–34 bucket. A divergence in the normal course of the event.
- **divergence_normal_course (Material):** Suppose 32 Executive Orders are issued on January 20 after the stated start time, and the total for January 20–27 is 99. Kalshi YES and Polymarket YES both win, so the Kalshi YES plus Polymarket NO hedge pays $0. The Polymarket threshold is stated in its supplied market title; its cited rule excerpts establish the counted period and measure. The judge reported a divergence whose stated payouts do not differ.
- **divergence_normal_course (Material):** Suppose 35 Executive Orders are issued on January 20 after the stated start time, and the January 20–27 total is 100. Kalshi YES and Polymarket YES both lose, so the Kalshi YES plus Polymarket NO hedge pays $0. The judge reported a divergence whose stated payouts do not differ.
- **judge_disagreement (Material):** The two judge runs reached different tiers (Blocking, Material).

### Polymarket 519255 — Will Trump issue 100-149 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the stated measurement windows differ, and the Kalshi rule specifies a January 20 count beginning at noon ET while Polymarket counts qualifying issuance dates over January 20–27 inclusive. More importantly, the supplied Polymarket rule text does not state the selected YES bucket or payout condition, so an exact hedge payoff cannot be verified from those rules. Independent outcome_verification check: the supplied verifier marks the bucket, operator, timing, and side mapping unverified and reports passed=null. Independent pair_findings check: it flags terms_missing and outcome_verification as Material. These checks reinforce that equivalence is not established; the verifier's “identical” relationship label does not resolve the missing rule support.

**Model review 2 — proposed tier: Material.**

The stated windows and outcome definitions are not equivalent: Kalshi tests a January 20 count beginning at 12:00 PM ET, while Polymarket counts executive orders issued and signed over January 20–27 inclusive. Thus ordinary weekly totals can make the selected YES outcomes differ. The supplied pair verification itself reports the relationship as identical, but its operator, strike, bucket, timing, and side-mapping checks are unverified; the pair findings also flag missing terms and outcome verification as Material. The Polymarket excerpts do not state the 100–149 bucket shown in its market title, so the payout example uses that title only for the illustrative YES payout and the terms remain insufficiently verified.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** A concrete count pattern could be 30–34 qualifying Executive Orders issued on January 20 after 12:00 PM ET, while the total over January 20–27 is below the Polymarket YES range suggested by the market title. The Kalshi rule determines its YES payout in this situation, but the supplied Polymarket rule text does not state that YES range or the payout mapping, so the Polymarket selected-side payout is indeterminate from the cited rules. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Suppose 20 countable Executive Orders are issued in Kalshi's January 20 window, while 120 are issued and signed during Polymarket's January 20–27 inclusive window. This is an ordinary mismatch between a day-one count and a weekly count; the Polymarket market title states a 100–149 range. A divergence in the normal course of the event.

### Polymarket 519256 — Will Trump issue 150-199 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the Kalshi YES outcome concerns a day-one count in the 30–34 bucket, while the Polymarket YES outcome concerns the first-week count and its stated market title gives a 150–199 bucket. The measurement windows differ, and the supplied Polymarket rules passages do not themselves state the winning bucket. Thus outcomes can diverge in ordinary scenarios, and the supplied outcome_verification checks are unverified for operator, strike, bucket, timing, and side mapping. The pair_findings independently flag missing terms and unverified ordinary-outcome checks as Material. These checks support the risk assessment but do not establish equivalence.

**Model review 2 — proposed tier: Material.**

The pair is not equivalent: Kalshi tests a 30–34 count over a window beginning at noon ET on January 20, while Polymarket counts orders issued and signed across January 20–27 inclusive. These different windows can produce different YES outcomes in ordinary circumstances. Polymarket’s supplied rule passages do not state the title’s 150–199 bucket, and the outcome-verification checks also leave its bucket and timing unverified. The unverified terms and the potential for a non-$1 combined payout support a Material tier; there is no opposite-direction pair to assess.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The January 20 count is 32, while the total count over January 20–27 is below 150. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The January 20 count is outside 30–34, while the total count over January 20–27 is between 150 and 199. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The January 20 count in Kalshi’s specified window is 29, while the January 20–27 total falls within Polymarket’s YES range of 150–199. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The January 20 count in Kalshi’s specified window is 32, while the January 20–27 total is 100 and therefore outside Polymarket’s YES range of 150–199. A divergence in the normal course of the event.

### Polymarket 519257 — Will Trump issue 200 or more executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets do not describe equivalent outcomes: Kalshi tests a 30–34 count beginning at noon ET on January 20, while Polymarket uses the January 20–27 inclusive issuance-date window and its stated market title describes a 200-or-more threshold. The supplied Polymarket rule passages do not independently state that threshold, and the outcome-verification checks are unverified for operator, strike, timing, and side mapping; pair findings also flag missing frozen terms and unverified ordinary-outcome checks. The differing windows and count criteria can produce substantial divergence in an ordinary course of events. The accepted boundary-only tie policy does not explain or eliminate these differences.

**Model review 2 — proposed tier: Material.**

The definitions are materially different: Kalshi tests a 30–34 count for a window beginning at 12:00 PM ET on January 20, while the Polymarket title describes a 200-or-more count over the first week; the Polymarket rule passages supplied here do not substantiate that threshold. Thus the outcome-verification record’s “identical” relationship is not supported by its checks, which leave operator, strike, timing, and side mapping unverified. The pair findings independently flag missing frozen Kalshi terms and unverified ordinary-outcome checks as Material. There is no supplied opposite-direction pair to assess.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Between 30 and 34 executive orders are issued in Kalshi's stated January 20 period, while the total counted for Polymarket's January 20–27 inclusive period is below 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The January 20 count falls outside Kalshi's 30–34 range, but the total counted for Polymarket's January 20–27 inclusive period reaches 200 or more. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Between 30 and 34 qualifying Executive Orders are issued on January 20 starting at 12:00 PM ET, and fewer than 200 qualifying Executive Orders are issued during January 20–27. This illustrates the different time windows and thresholds; the Polymarket 200-or-more threshold is stated in its market title, not in the supplied rule passages. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** At least 200 qualifying Executive Orders are issued during January 20–27, but the January 20 count from 12:00 PM ET is outside Kalshi’s 30–34 range. This illustrates how the Polymarket week-long condition could be met while Kalshi’s day-one range is not; the Polymarket 200-or-more threshold is stated in its market title, not in the supplied rule passages. A divergence in the normal course of the event.


## 45. KXEOCOUNTDAY1B-25JAN20-37.0

**Kalshi market:** Will Trump issue between 35 to 39 executive orders on day one?

**Your initial decision:** rejected.

**Your initial reason:** None match

### Polymarket 519254 — Will Trump issue less than 100 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The Kalshi rule specifies a 35–39 count for a period beginning at noon ET on January 20, while Polymarket counts orders issued and signed across January 20–27 inclusive. Those different periods and the missing Polymarket cutoff in the supplied resolution passages prevent a reliable equivalence finding and can create ordinary payout divergence. The independent outcome-verification record labels the relationship identical, but its operator, bucket, timing, and side-mapping checks are unverified; pair findings also flag missing frozen terms and an unverified outcome comparison. No opposite-direction pair was supplied.

**Model review 2 — proposed tier: Material.**

The contracts measure different periods: Kalshi concerns January 20 from 12:00 PM ET onward and pays YES for a count of 35–39; Polymarket counts Executive Orders issued January 20–27 inclusive. In ordinary scenarios, one market can resolve YES while the other resolves NO, so the proposed YES/NO hedge need not return exactly $1. The Polymarket description passages supplied do not state the less-than-100 strike shown in its market title, so that term is not independently verified from the resolution text; the pair's outcome-verification record also reports the operator and strike as unverified. The Kalshi-only classification rules for memoranda, proclamations, notices, and repeals add further scope uncertainty.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** For example, the January 20 count in Kalshi's stated period is outside 35–39, while the January 20–27 total is below 100 as described in the Polymarket market title. The supplied Polymarket resolution passages do not state the 100 cutoff, so its payout is not determined by those passages alone. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** There are fewer than 35 Executive Orders issued on January 20 from 12:00 PM ET onward, while the January 20–27 total is below 100 (the Polymarket YES threshold as stated in its market title). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** There are 35–39 Executive Orders issued on January 20 from 12:00 PM ET onward, but the January 20–27 total reaches 100 or more (the Polymarket YES threshold as stated in its market title). A divergence in the normal course of the event.

### Polymarket 519255 — Will Trump issue 100-149 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets do not have equivalent observation periods: Kalshi counts orders issued on January 20 beginning at 12:00 PM ET, while Polymarket counts orders with issuance dates from January 20 through January 27 inclusive. Kalshi also specifies a 35–39 bucket, while the supplied Polymarket rule passages do not state its selected YES bucket, so the Polymarket outcome cannot be fully verified from those passages. The supplied outcome_verification independently reports the pair as identical, but its checks are unverified for the Polymarket operator, strike, bucket, timing, and side mapping; pair_findings separately flags missing terms and outcome verification as Material.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests a 35–39 count over a period beginning at noon ET on January 20, while Polymarket concerns orders issued and signed across January 20–27 inclusive. Their different count ranges and observation windows permit ordinary outcomes in which one YES pays and the other does not. The Polymarket description passages establish the week-long count and sources, but do not themselves state the selected 100–149 band; that band appears in the supplied market title. The independent outcome_verification is unverified for operator, strike, bucket, timing, and side mapping, and pair_findings separately flags missing terms and outcome verification as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The January 20 count from 12:00 PM ET is 35–39, but the January 20–27 inclusive count is below the Polymarket YES range of 100–149. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The January 20–27 inclusive count is in the Polymarket YES range of 100–149, while the January 20 count from 12:00 PM ET is not 35–39. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** There are 37 qualifying Executive Orders in Kalshi's January 20 period, but 99 qualifying orders across Polymarket's January 20–27 inclusive period, outside the market title's 100–149 YES range. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** There are 34 qualifying Executive Orders in Kalshi's January 20 period, but 110 qualifying orders across Polymarket's January 20–27 inclusive period. A divergence in the normal course of the event.

### Polymarket 519256 — Will Trump issue 150-199 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The supplied rules define materially different observation periods: Kalshi counts orders on January 20 beginning at 12:00 PM ET, while Polymarket counts orders with issuance dates January 20–27 inclusive. The selected Kalshi bucket is 35–39, while the Polymarket market title states 150–199; that Polymarket range is not stated in its supplied rule passages, so its exact settlement criterion is not fully evidenced here. The outcome_verification label of “identical” is contradicted by the supplied market terms and its own unverified checks; the pair_findings independently flag material missing terms and verification issues. The terms are related, but they do not establish an exact hedge.

**Model review 2 — proposed tier: Blocking.**

The same-direction hedge is not outcome-equivalent: Kalshi concerns a day-one count in the 35–39 bucket, while Polymarket concerns the first-week count and its supplied market title specifies 150–199. Ordinary count paths can therefore make the selected YES outcomes differ, so the YES/NO hedge does not reliably total $1. The source passages do not state the Polymarket bucket, so its bucket field is left null despite the market title. The independent outcome_verification reports relationship=identical but passed=null; operator, strike, bucket, timing, and side_mapping are unverified, while units pass. pair_findings separately flag terms_missing and outcome_verification, both Material. The combined scope and verification uncertainty warrant Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Suppose 37 qualifying orders are issued after noon ET on January 20, while the total number issued with dates January 20–27 is 140. Kalshi's stated 35–39 condition is met; the Polymarket title's 150–199 range is not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Suppose 10 qualifying orders are issued after noon ET on January 20, while 160 orders are issued with dates January 20–27. Kalshi's 35–39 condition is not met; the Polymarket title's 150–199 range is met. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** There are 36 Executive Orders on January 20 starting at 12:00 PM ET, and fewer than 150 Executive Orders with issuance dates from January 20 through January 27. Kalshi YES pays 1 while Polymarket YES pays 0; the same-direction hedge's Kalshi YES plus Polymarket NO would pay 2. A divergence in the normal course of the event.

### Polymarket 519257 — Will Trump issue 200 or more executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: these are not equivalent outcomes. Kalshi YES is a 35–39-order bucket for a period beginning at noon ET on January 20, whereas the Polymarket market concerns a first-week count and its title sets a 200-or-more condition. Thus a YES result on one can coexist with a NO result on the other in an ordinary scenario, so the YES/NO hedge is not reliably a $1 payout. Independently, the supplied outcome_verification reports relationship “identical,” but its operator, strike, bucket, timing, and side-mapping checks are unverified and passed is null; pair_findings independently rates both missing terms and outcome verification Material.

**Model review 2 — proposed tier: Material.**

The YES outcomes are not equivalent: Kalshi tests a 35–39 count in a period beginning at noon ET on January 20, while Polymarket tests whether the January 20–27 count reaches 200. Either venue can resolve YES while the other resolves NO in ordinary outcomes, so the same-direction YES/NO hedge can pay either $2 or $0 rather than exactly $1. The supplied outcome_verification is unverified on operator, strike, bucket, timing, and side mapping, and pair_findings independently flags missing terms and unverified ordinary-outcome checks; those checks reinforce the material mismatch. No opposite-direction pair was supplied.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Suppose 35–39 Executive Orders are issued in the Kalshi period on January 20, while fewer than 200 qualifying Executive Orders are issued during the Polymarket January 20–27 period. Kalshi YES pays 1 and Polymarket YES pays 0; the held Kalshi YES plus Polymarket NO legs therefore pay 2 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A hypothetical ordinary outcome has 37 qualifying Executive Orders issued in Kalshi's January 20 period beginning at noon ET, while the total for January 20–27 is below 200 (for example, 80). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A hypothetical ordinary outcome has 40 qualifying Executive Orders issued in Kalshi's January 20 period beginning at noon ET, and at least 200 Executive Orders counted over January 20–27. A divergence in the normal course of the event.


## 46. KXEOCOUNTDAY1B-25JAN20-47.0

**Kalshi market:** Will Trump issue between 45 to 49 executive orders on day one?

**Your initial decision:** rejected.

**Your initial reason:** None match

### Polymarket 519254 — Will Trump issue less than 100 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The YES predicates differ materially in both time period and outcome test: Kalshi covers a 45–49 bucket on January 20 beginning at noon ET, while Polymarket tests whether the total over January 20–27 inclusive is below 100. Thus ordinary outcomes can make the selected YES sides disagree, so the YES/NO hedge can pay either $0 or $2 rather than exactly $1. The independent outcome_verification reports unverified operator, bucket, timing, and side-mapping checks; pair_findings separately assigns Material to missing terms and outcome verification. These verification findings reinforce, but are independent of, the rule-based payout divergence.

**Model review 2 — proposed tier: Material.**

The markets are not equivalent: Kalshi’s selected YES is a January 20, 2025 count bucket (45–49, beginning at noon ET), while Polymarket’s selected YES is titled as a less-than-100 count over January 20–27 inclusive. Those different thresholds and windows permit ordinary outcomes in which the selected YES payouts differ, so the same-direction YES/NO hedge can pay other than $1 in total. The independent outcome_verification check reports the relationship as identical but leaves operator, strike, bucket, timing, and side mapping unverified; pair_findings independently flags missing Kalshi terms and unverified ordinary-outcome checks as Material. The supplied accepted policy does not account for these threshold/window differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Exactly 50 qualifying Executive Orders are issued on January 20 after 12:00 PM ET, and the total number of qualifying orders issued and signed from January 20 through January 27 is 50, which is below 100. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Trump issues 44 Executive Orders starting at noon ET on January 20 and 60 Executive Orders in total with issuance dates January 20–27. Kalshi’s 45–49 bucket is not met, while the Polymarket market title’s less-than-100 condition is met. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Trump issues 47 Executive Orders starting at noon ET on January 20, then issues enough additional Executive Orders for the January 20–27 total to reach 100. A divergence in the normal course of the event.

### Polymarket 519255 — Will Trump issue 100-149 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected sides do not describe the same outcome: Kalshi tests a 45–49 count for a partial first-day window, while the Polymarket title identifies a 100–149 count over the first week. Those different periods and count conditions can make the selected YES payouts differ, so the opposite-side hedge need not total $1. The supplied Polymarket rule passages do not state its 100–149 bucket, and the outcome-verification checks mark operator, strike, bucket, timing, and side mapping unverified; the pair findings independently flag missing terms and outcome verification as Material. The evidence therefore does not support treating this pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

These are materially different outcomes: Kalshi tests a 45–49 count on January 20 starting at noon ET, while Polymarket concerns a first-week count and its supplied rules do not state the selected YES bucket. Thus the venues can disagree in ordinary outcomes, so a same-direction YES/NO position cannot be relied on to return exactly $1. The independent outcome_verification reports the relationship as identical but leaves operator, strike, bucket, timing, and side mapping unverified; pair_findings separately flags missing terms and unverified ordinary-outcome checks as Material. The supplied accepted_policy does not account for the period or count-definition differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Suppose 46 qualifying Executive Orders are issued during Kalshi's stated day-one window, and the total for the Polymarket first-week period is 60. Kalshi's selected YES condition is met, while the Polymarket market title's 100–149 condition is not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Suppose 40 qualifying Executive Orders are issued during Kalshi's stated day-one window, but the total for the Polymarket first-week period is 110. Kalshi's selected YES condition is not met, while the Polymarket market title's 100–149 condition is met. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** There are 45 counted Executive Orders issued on January 20 from noon ET onward, and 99 counted Executive Orders with issuance dates January 20–27 inclusive. Kalshi YES is in its stated 45–49 range; the Polymarket title's stated 100–149 range is not met. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** There are 44 counted Executive Orders issued on January 20 from noon ET onward, while the count for January 20–27 inclusive is 100. Kalshi YES is not in its stated 45–49 range; the Polymarket title's stated 100–149 range is met. A divergence in the normal course of the event.

### Polymarket 519256 — Will Trump issue 150-199 executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the Kalshi rule covers a count beginning at noon ET on January 20, while Polymarket counts issuance dates across January 20–27 inclusive. Those windows can produce different YES outcomes in ordinary circumstances. The Polymarket excerpts supplied here do not state its YES count range, although its market title states 150–199, so the exact payout comparison relies on that title. The independent outcome_verification reports the relationship as identical, but its operator, strike, bucket, timing, and side-mapping checks are unverified; pair_findings separately classifies the missing terms and verification as Material.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes do not describe equivalent events: Kalshi specifies a 45–49 count for January 20 beginning at 12:00 PM ET, while Polymarket describes a count over January 20–27. The Polymarket supplied rules do not state its 150–199 YES bucket, so that strike is not verified by its rule passages. The pair's outcome_verification labels the relationship identical, but its operator, strike, bucket, timing, and side-mapping checks are unverified and passed is null. Independently, pair_findings flags both missing terms and outcome verification as Material. These checks support a Material tier, not an Equivalent one.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** There are 47 qualifying Executive Orders issued on January 20 from 12:00 PM ET onward, and 201 Executive Orders issued in total over January 20–27. Under the Polymarket market title's 150–199 range, Kalshi YES wins while Polymarket YES loses. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** There are 44 qualifying Executive Orders issued on January 20 from 12:00 PM ET onward, and 160 Executive Orders issued in total over January 20–27. Under the Polymarket market title's 150–199 range, Kalshi YES loses while Polymarket YES wins. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** For example, 44 qualifying Executive Orders are issued on January 20 from 12:00 PM ET onward, and the total over January 20–27 is 160. Kalshi's bucket is not met; the Polymarket title describes 150–199 as YES, although that bucket is not stated in the supplied Polymarket rule passages. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** For example, 47 qualifying Executive Orders are issued on January 20 from 12:00 PM ET onward, and the total over January 20–27 is 200. Kalshi's bucket is met; the Polymarket title describes 150–199 as YES, although that bucket is not stated in the supplied Polymarket rule passages. A divergence in the normal course of the event.

### Polymarket 519257 — Will Trump issue 200 or more executive orders in first week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

These are not equivalent outcomes: Kalshi tests a 45–49 count for one day beginning at 12:00 PM ET, while Polymarket concerns a first-week count and its supplied resolution text does not state the selected-side threshold. The outcome_verification reports the operator, strike, timing, and side mapping as unverified, and pair_findings independently flags missing terms and unverified ordinary-outcome checks as Material. The contracts therefore cannot support a reliable $1 hedge; the different measurement windows and the unverified Polymarket outcome condition make the pair Blocking.

**Model review 2 — proposed tier: Blocking.**

These are not equivalent outcomes: Kalshi tests a 45–49 count over a period beginning at noon ET on January 20, while Polymarket counts signed Executive Orders with issuance dates across January 20–27. The supplied Polymarket rule passages do not state its YES threshold, so that threshold cannot be verified from those passages. The supplied outcome-verification record itself marks operator, strike, bucket, timing, and side mapping unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks; its 'identical' relationship label does not resolve those evidentiary gaps.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Office of the Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Between 45 and 49 qualifying Executive Orders are issued on January 20 from 12:00 PM ET onward, while the total for January 20–27 is below 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Suppose 47 qualifying Executive Orders are issued during Kalshi's January 20 period beginning at noon ET, while the total number of signed Executive Orders with issuance dates January 20–27 is below 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Suppose fewer than 45 qualifying Executive Orders are issued during Kalshi's January 20 period beginning at noon ET, while the signed Executive Order total for January 20–27 is at least 200. A divergence in the normal course of the event.


## 47. KXEOCOUNTDAY2-25JAN21-3.0

**Kalshi market:** Will Trump issue between 1 to 5 executive orders on day one?

**Your initial decision:** rejected.

**Your initial reason:** Multiple contracts needed to find match

### Polymarket 519391 — Will Trump sign 0 executive orders on January 21?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not complements: Kalshi YES covers 1–5 orders, while the Polymarket title selects 0 orders. If zero orders are issued, both selected YES contracts lose, so the same-direction YES/NO hedge does not return $1. That is a possible ordinary outcome, though not the expected one for this event. The supplied outcome_verification independently leaves the operator, strike, timing, and side mapping unverified, and pair_findings independently assigns Material to both missing frozen terms and outcome verification. The texts do not state cancellation, postponement, abandonment, forfeit, revision, void, or tie contingencies.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not complements: Kalshi YES covers 1–5 Executive Orders, while the Polymarket title selects zero. Thus, in ordinary outcomes with zero orders, both held hedge legs (Kalshi YES and Polymarket NO) lose; with 1–5 orders, both win. Counts above five are the ordinary region in which the hedge pays one dollar. This is a fundamental outcome mismatch, so the same-direction pairing is Blocking. Independently, the supplied outcome_verification reports the operator, bucket, timing, and side mapping as unverified, and pair_findings flags missing terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Register, US federal government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Zero executive orders are issued by Donald Trump on January 21, 2025. Kalshi's selected YES outcome is not met, while the selected Polymarket YES outcome, identified by the market title as 0 executive orders, is met. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Zero Executive Orders are issued on January 21, 2025. Kalshi YES requires 1–5; the selected Polymarket YES outcome is zero. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Between 1 and 5 Executive Orders are issued on January 21, 2025. Kalshi YES resolves in the bucket; the selected Polymarket YES outcome is zero. A divergence in the normal course of the event.

### Polymarket 519392 — Will Trump sign between 1 and 3 executive orders on January 21?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: the selected YES outcomes are not equivalent. Kalshi's stated bucket is 1–5, whereas the Polymarket title specifies 1–3; thus a count of 4 or 5 can make Kalshi YES and Polymarket YES differ. The Polymarket rule passages supplied here establish that resolution uses the count and issuance date but do not themselves state the 1–3 range, so the pair's operator/bucket comparison remains insufficiently verified. The supplied independent checks also flag outcome verification and frozen Kalshi terms as Material. No opposite-direction pair was supplied.

**Model review 2 — proposed tier: Material.**

The market titles specify different selected-YES ranges: Kalshi 1–5 versus Polymarket 1–3. Thus an ordinary count of 4 or 5 would make the selected YES payouts differ, so the same-direction YES/NO hedge would not return exactly $1. The supplied Polymarket evidence passages establish the count and issuance-date basis but do not themselves state the 1–3 range, and the independent outcome_verification reports the operator, strike, bucket, timing, and side mapping as unverified (with passed=null). The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. These uncertainties preclude treating the pair as equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Register, US federal government, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Four or five Executive Orders are issued on January 21, 2025, and the count is treated as the relevant count on both venues. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Four Executive Orders are issued on January 21, 2025. The market titles specify that this is within Kalshi's 1–5 range but outside Polymarket's 1–3 range. A divergence in the normal course of the event.

### Polymarket 519393 — Will Trump sign between 4 and 6 executive orders on January 21?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The advertised YES ranges differ: Kalshi resolves YES for 1–5 orders, while the Polymarket title specifies 4–6. Thus ordinary counts of 1–3 produce a non-$1 hedge result. The provided Polymarket rule passages establish that the contract resolves on the count but do not verify its strike; the outcome-verification checks are unverified, and pair findings flag missing terms and unverified ordinary-outcome checks. The Kalshi repeal rule and exclusions are also not mirrored explicitly in the Polymarket terms. These gaps make the pair materially non-equivalent; the unverified strike is a limitation on confidence in the comparison, not evidence that the ranges match.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes have materially different stated ranges: Kalshi resolves YES for 1–5 orders, while the Polymarket market title specifies 4–6. Thus, for ordinary counts such as 2 or 6, the same-direction YES/NO hedge does not return exactly $1. The Polymarket description supplied here does not independently state its title’s range, and the outcome-verification checks are unverified; those evidence gaps reinforce that the pair is not equivalent. Separately, the pair findings flag missing frozen terms and unverified ordinary-outcome checks. The boundary-only tie policy is not implicated by this count comparison.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Register, US federal government, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The count is 1, 2, or 3 Executive Orders on January 21, 2025. Kalshi YES pays 1 under its 1–5 rule; the Polymarket YES outcome is outside the advertised 4–6 range and pays 0. The same-direction hedge (Kalshi YES plus Polymarket NO) therefore pays 2 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 2 qualifying Executive Orders are issued on January 21, 2025. The Kalshi YES condition is met; the Polymarket YES condition is not met under its supplied market title, which specifies 4–6 orders. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 6 qualifying Executive Orders are issued on January 21, 2025. The Kalshi YES condition is not met; the Polymarket YES condition is met under its supplied market title, which specifies 4–6 orders. A divergence in the normal course of the event.

### Polymarket 519394 — Will Trump sign between 7 and 9 executive orders on January 21?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes describe materially different count ranges: Kalshi resolves YES for 1–5 orders, while the Polymarket title identifies 7–9. Thus ordinary counts in either range make both legs of the proposed YES/NO hedge pay the same direction rather than sum to exactly $1. The supplied outcome_verification independently reports the operator, bucket, timing, and side mapping as unverified, and pair_findings independently flags missing terms and ordinary-outcome verification as Material. The federal-government source language and the different treatment of excluded or qualifying actions also leave room for count-definition divergence.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi's cited rule covers 1–5 orders, while the supplied Polymarket market title specifies 7–9, so counts in either range can make the same-direction YES/NO hedge pay 2 or 0 rather than 1. The Polymarket rule passages establish the count, date, and source, but do not themselves document its 7–9 bucket; the embedded outcome-verification check is unverified and the pair finding flags missing terms and ordinary-outcome verification. Those independent checks reinforce that equivalence is not established.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether US federal government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Exactly 3 qualifying executive orders are issued on January 21, 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 8 qualifying executive orders are issued on January 21, 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The official count of qualifying executive orders issued on January 21, 2025 is between 1 and 5 inclusive. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The official count of qualifying executive orders issued on January 21, 2025 is between 7 and 9 inclusive. A divergence in the normal course of the event.

### Polymarket 519395 — Will Trump sign 10 or more executive orders on January 21?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi YES covers a count of 1–5, while the Polymarket title selects 10 or more, leaving counts between the ranges where both selected YES contracts lose and counts in either YES range where both selected YES contracts win. These produce hedge totals other than $1 for the same-direction YES/NO pairing. The Kalshi rules also explicitly count certain repeals, while the Polymarket text does not specify that treatment. Independently, outcome_verification reports the operator, bucket, timing, and side mapping as unverified, and pair_findings flags missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the Material assessment rather than establish equivalence.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes describe materially different ranges: Kalshi YES applies to 1–5 orders, while the Polymarket title specifies 10 or more. Thus ordinary counts in either range make the same-direction YES/NO hedge pay something other than $1 in total. The evidence does not fully verify the Polymarket threshold in its cited resolution text, and the independent outcome-verification checks are unverified; the supplied pair findings also flag material missing terms and verification issues. There is no opposite-direction pair in this example.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Register, US federal government, White House is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Between 1 and 5 executive orders are issued on January 21, 2025. This satisfies Kalshi's stated YES bucket but not the Polymarket title's 10-or-more condition. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Ten or more executive orders are issued on January 21, 2025. This satisfies the Polymarket title's 10-or-more condition but is outside Kalshi's 1–5 bucket. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 1 to 5 executive orders are issued on January 21, 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** 10 or more executive orders are issued on January 21, 2025. A divergence in the normal course of the event.


## 48. KXEOCOUNTDAY3-25JAN22-4.0

**Kalshi market:** Will Trump issue between 4 to 4 executive orders on day one?

**Your initial decision:** rejected.

**Your initial reason:** Multiple contracts needed

### Polymarket 519413 — Will Trump sign 0 executive orders on January 22?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes are different count outcomes: Kalshi YES is exactly 4, while Polymarket’s title selects 0. In the same-direction hedge, ordinary counts of 0 or 4 therefore produce totals other than $1. The independent outcome-verification record reports the relationship as identical, but its operator, strike, timing, and side-mapping checks are unverified, including no verified Polymarket strike; pair_findings also flags missing frozen Kalshi terms and an ordinary-outcome verification issue. Those checks do not cure the mismatch apparent from the supplied market terms.

**Model review 2 — proposed tier: Material.**

The selected outcomes are different: Kalshi YES requires exactly 4 orders, while the Polymarket YES selection is for 0 orders. In ordinary scenarios with either count, the YES/NO hedge can return $0 or $2 rather than exactly $1. This is a material mismatch. Independently, the supplied pair findings flag missing Kalshi terms and material outcome-verification gaps; the verifier also leaves the Polymarket strike, timing, and side mapping unverified.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Register, US federal government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Exactly 0 Executive Orders are issued on January 22, 2025. The Polymarket YES outcome is 0 by the market title; Kalshi YES requires exactly 4. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 4 Executive Orders are issued on January 22, 2025. Kalshi YES resolves on exactly 4, while the Polymarket YES outcome is 0. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 0 executive orders are issued on January 22, 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 4 executive orders are issued on January 22, 2025. A divergence in the normal course of the event.

### Polymarket 519414 — Will Trump sign between 1 and 3 executive orders on January 22?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets' selected YES outcomes are not equivalent: Kalshi resolves YES at exactly 4, while the Polymarket title selects the 1-to-3 range. Thus, under a shared count, counts of 1–3 make both selected YES contracts pay 0 and a count of 4 makes both pay 1; with the same-direction hedge (Kalshi YES plus Polymarket NO), those cases produce totals of $0 and $2, respectively. The Polymarket rule passages supplied establish the count and date but do not spell out the selected range, so its operator and strike are not verified by those passages. This is consistent with the pair's supplied Material findings for missing terms and unverified outcome checks.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes do not describe the same event threshold: Kalshi YES requires exactly 4 orders, while the Polymarket title describes YES as between 1 and 3 orders. Thus ordinary counts in either selected range produce a combined payout of either 0 or 2 for the same-direction YES/NO hedge, rather than reliably $1. The supplied Polymarket rules confirm the count and date but do not themselves state the selected 1–3 bucket, and outcome_verification reports its operator, strike, timing, and side mapping as unverified; pair_findings independently flags missing terms and outcome verification as Material. Kalshi’s exclusions and repeal rule also differ in specificity from Polymarket’s rule that executive actions do not count. These unresolved and materially mismatched terms make this unsuitable as an equivalent hedge.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether US federal government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Donald Trump issues 1, 2, or 3 Executive Orders on January 22, 2025, counted consistently by both venues. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Donald Trump issues exactly 4 Executive Orders on January 22, 2025, counted consistently by both venues. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 4 qualifying Executive Orders are issued on Jan 22, 2025. Kalshi YES resolves YES; the Polymarket selected YES outcome is the 1–3 range described in its title and resolves NO. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** 1, 2, or 3 qualifying Executive Orders are issued on Jan 22, 2025. Kalshi YES resolves NO; the Polymarket selected YES outcome is the 1–3 range described in its title and resolves YES. A divergence in the normal course of the event.

### Polymarket 519415 — Will Trump sign between 4 and 6 executive orders on January 22?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The Kalshi rule specifies exactly 4, while the Polymarket title describes a 4-to-6 range; counts of 5 or 6 therefore create a concrete ordinary-course mismatch for the selected YES sides. The supplied Polymarket rule passages confirm the counted metric and date but do not state the selected range’s bounds, so that range is not populated as a sourced field. The outcome-verification checks also leave Polymarket’s operator and strike unverified, and the pair findings flag missing terms and verification. Kalshi’s exclusion and repeal clauses are recorded above; the Polymarket passages expressly exclude executive actions but do not specify a separate repeal rule.

**Model review 2 — proposed tier: Material.**

The same-direction hedge is not reliably payout-equivalent: Kalshi resolves YES only at exactly 4, while the Polymarket title describes a 4-to-6 range. A count of 5 therefore produces different selected-side payouts and a non-$1 total for YES on Kalshi plus NO on Polymarket. The Polymarket passages establish the count and date but do not themselves state the range, so the pair's outcome verification is not fully supported by the supplied rule excerpts; the supplied independent pair findings also mark outcome verification and missing terms as Material. The date and count basis otherwise align, and the stated exclusions are partly overlapping.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether US federal government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Exactly 5 or 6 qualifying Executive Orders are issued on Jan 22, 2025. Kalshi's exact-4 condition is false, while the Polymarket title's 4-to-6 range includes these counts. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 5 executive orders are issued by Trump on January 22, 2025, and that count falls within the Polymarket title's stated 4-to-6 range. A divergence in the normal course of the event.

### Polymarket 519416 — Will Trump sign between 7 and 9 executive orders on January 22?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not complements: Kalshi resolves YES for exactly 4, while the Polymarket title describes YES for 7–9. Thus counts of exactly 4 or 7–9 make the same-direction YES/NO hedge pay other than $1 in total. Polymarket’s supplied resolution description confirms the count and date but does not itself state the 7–9 bounds, so those bounds rely on the supplied market title rather than a cited rule passage. This is Material, also consistent with the independent checks: outcome_verification is unverified for operator, strike, timing, and side mapping, and pair_findings flags missing terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi’s documented YES condition is exactly four orders, while Polymarket’s market title specifies a different count range (7 to 9). For example, at a count of four Kalshi YES pays while Polymarket YES does not, so the proposed YES/NO hedge can fail in an ordinary outcome. The supplied Polymarket rule passages establish that it resolves on the count and date, but do not themselves state the title’s range; that limits verification of the exact Polymarket bucket. The stated counting rules also differ in their treatment of executive actions and certain related documents.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Register, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Exactly 4 executive orders are issued on Jan 22, 2025: Kalshi YES is triggered, while the Polymarket title's 7–9 range is not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Between 7 and 9 executive orders, inclusive, are issued on Jan 22, 2025: Polymarket YES is triggered, while Kalshi's exactly-4 condition is not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly four qualifying executive orders are issued on January 22, 2025. Kalshi’s YES condition is met; four is outside the 7-to-9 range in the Polymarket market title. A divergence in the normal course of the event.

### Polymarket 519417 — Will Trump sign 10 or more executive orders on January 22?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi resolves YES at exactly 4, while the Polymarket market title specifies 10 or more, although the supplied Polymarket rule passages do not state that threshold. A count of 4 therefore gives different YES outcomes and the same-direction YES/NO hedge pays $2 total rather than $1. This is a material mismatch. Independently, the supplied outcome-verification check marks operator, strike, timing, and side mapping as unverified, and pair_findings rates both missing terms and outcome verification Material.

**Model review 2 — proposed tier: Material.**

The markets are not equivalent: Kalshi YES is explicitly tied to exactly 4 Executive Orders, while the Polymarket title specifies 10 or more, though that threshold is not present in its quoted rule passages. Thus ordinary counts can produce opposite YES outcomes and the same-direction YES/NO hedge can pay more or less than $1. Independently, outcome_verification is unverified on operator, strike, timing, and side mapping, and pair_findings separately flags missing Kalshi terms and ordinary-outcome verification as Material; these checks support a Material tier rather than resolving the rule mismatch.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Federal Register, US federal government, White House is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Exactly 4 qualifying executive orders are issued on January 22, 2025. Kalshi's explicit exact-count rule resolves YES; the Polymarket market title specifies 10 or more, so its selected YES resolves NO at this count. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Exactly 4 Executive Orders are issued on January 22, 2025. Kalshi's exact-count condition is met, while the Polymarket title's 10-or-more condition is not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** 10 or more Executive Orders are issued on January 22, 2025. The Polymarket YES condition is met, while Kalshi's exactly-4 condition is not. A divergence in the normal course of the event.


## 49. KXESPYTENNIS-25-TIE

**Kalshi market:** Best Tennis Player winner at the ESPYS?

**Your initial decision:** rejected.

**Your initial reason:** No matching contract

### Polymarket 563866 — Will Carlos Alcaraz win the 2025 ESPYS award for Best Tennis Player?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes name different potential winners: Kalshi's YES is Tie winning, while Polymarket's YES is Carlos Alcaraz winning. In ordinary award outcomes, those selections can diverge, so holding YES on one venue and NO on the other does not reliably produce exactly $1. Polymarket also has an explicit Other outcome for cancellation or postponement past August 16, 2025, while the supplied Kalshi terms state no corresponding fallback. The independent checks report an identical relationship but leave side mapping unverified; pair_findings also flags missing terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Blocking.**

The markets name different athletes: Kalshi YES is Tie winning, while Polymarket YES is Carlos Alcaraz winning. In ordinary outcomes where either named athlete wins, the same-direction YES/NO hedge totals $0 or $2, not $1. Polymarket also specifies an Other outcome if the awards are cancelled or postponed past August 16, 2025, while the supplied Kalshi text does not state how that contingency settles. The verifier's timing check passes, but its side-mapping check is unverified; pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks. The accepted boundary-only tie policy does not account for the different named winners.

**Checks and policy findings:**

- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Tie wins the 2025 ESPY Awards Best Tennis Player award. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Carlos Alcaraz wins the 2025 ESPYS Best Tennis Player award, and Tie does not win. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Carlos Alcaraz wins the 2025 ESPYS award for Best Tennis Player. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Tie wins the 2025 ESPYS award for Best Tennis Player. A divergence in the normal course of the event.

### Polymarket 563867 — Will Coco Gauff win the 2025 ESPYS award for Best Tennis Player?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes concern different named players: Kalshi resolves YES if Tie wins, while Polymarket resolves YES if Coco Gauff wins. Thus, if either wins and the other does not, the selected YES payouts differ and the same-direction hedge does not total $1. The supplied outcome_verification labels the relationship identical but marks side mapping unverified; the supplied pair_findings also flags missing Kalshi terms and an outcome-verification issue. The award-winner clauses in the rules support treating the selected outcomes as distinct. [ak1] [ap2] [ap3]

**Model review 2 — proposed tier: Blocking.**

The ordinary outcome rules are not equivalent: if Tie wins, Kalshi YES pays 1 while Coco Gauff YES pays 0, so the same-direction hedge (Kalshi YES plus Polymarket NO) pays 2 rather than 1. The Polymarket cancellation/postponement-to-Other clause is a separate contingency; the supplied Kalshi text does not establish its payout in that situation. The independent outcome_verification reports timing as passing but side_mapping as unverified and passed as null. pair_findings independently flags terms_missing and outcome_verification as Material. The ordinary winner mismatch makes the proposed hedge unsuitable regardless of those verification findings.

**Checks and policy findings:**

- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Tie wins the 2025 ESPY Award for Best Tennis Player, and Coco Gauff does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Coco Gauff wins the 2025 ESPYS award for Best Tennis Player, and Tie does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Tie wins Best Tennis Player at the 2025 ESPY Awards; Coco Gauff therefore does not win the award. A divergence in the normal course of the event.

### Polymarket 563868 — Will Aryna Sabalenka win the 2025 ESPYS award for Best Tennis Player?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes refer to different named athletes: Kalshi settles YES if Tie wins, while Polymarket settles YES if Aryna Sabalenka wins. Thus, in an ordinary result where either named athlete wins, the same-direction YES/NO hedge does not total $1: if Tie wins it totals $2, and if Sabalenka wins it totals $0. Polymarket also has an explicit cancellation/postponement Other outcome for which Kalshi's supplied terms provide no corresponding rule. The supplied outcome_verification says the relationship is identical, but its side mapping is unverified; the actual outcome text names different athletes. The supplied pair_findings independently flags missing Kalshi terms and an outcome-verification issue, both Material.

**Model review 2 — proposed tier: Material.**

The selected outcomes identify different athletes, so ordinary award results can make the two YES contracts disagree: the same-direction YES/NO hedge can pay either $0 or $2 rather than exactly $1. The Polymarket cancellation/postponement clause also introduces an Other outcome not stated in the Kalshi excerpt. The independent outcome_verification reports identical event timing but leaves side mapping unverified and passed null; pair_findings separately flags missing Kalshi terms and an outcome-verification issue as Material. These checks support a Material rating rather than establishing equivalence.

**Checks and policy findings:**

- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Tie wins the 2025 ESPY Award for Best Tennis Player. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Aryna Sabalenka wins the 2025 ESPY Award for Best Tennis Player. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Tie wins the 2025 ESPY Award for Best Tennis Player, while Aryna Sabalenka does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Aryna Sabalenka wins the 2025 ESPY Award for Best Tennis Player, while Tie does not. A divergence in the normal course of the event.

### Polymarket 563869 — Will Jannik Sinner win the 2025 ESPYS award for Best Tennis Player?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes concern different named athletes, so the markets are not equivalent: in an ordinary award result, one can win while the other does not, producing a combined hedge payout of either $2 or $0 rather than $1. The Polymarket cancellation/postponement-to-Other clause is an additional outcome difference; the supplied Kalshi text does not state how that contingency settles, so its payout cannot be established from these rules. The independent outcome_verification check labels the relationship identical, but its side_mapping is unverified and passed is null; its timing check passes. The independent pair_findings report Material for both terms_missing and outcome_verification. The verifier's identical label does not resolve the textual mismatch between Tie and Jannik Sinner.

**Model review 2 — proposed tier: Material.**

The named YES outcomes are different: Kalshi YES is Tie winning, while Polymarket YES is Jannik Sinner winning. In ordinary outcomes where one of those named players wins, the same-direction YES/NO hedge pays either $2 total (Tie wins) or $0 total (Sinner wins). Polymarket also explicitly resolves to Other if the ESPYS are cancelled or postponed past August 16, while the supplied Kalshi rules give no corresponding payout term. The outcome verifier reports timing as matching but side mapping as unverified; pair_findings separately flag missing Kalshi terms and an unverified ordinary-outcome check as Material. These uncertainties, alongside the concrete ordinary-course mismatch, support Material rather than Equivalent.

**Checks and policy findings:**

- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Tie wins the 2025 ESPY Best Tennis Player award and Jannik Sinner does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Jannik Sinner wins the 2025 ESPY Best Tennis Player award and Tie does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Tie wins Best Tennis Player at the 2025 ESPY Awards. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Jannik Sinner wins the 2025 ESPYS award for Best Tennis Player. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The 2025 ESPYS are cancelled or postponed past August 16, 2025. A payout in this situation is not determined by the rules.


## 50. KXESPYSOCCER-25-LAM

**Kalshi market:** Best Soccer Player winner at the ESPYS?

**Your initial decision:** capped.

**Your initial reason:** Kalshi does not specify what happens if it is cancelled or postponed

### Polymarket 563859 — Will Lamine Yamal win the 2025 ESPYS award for Best Soccer Player?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The award and selected YES outcomes appear to match, but the supplied verifier reports side_mapping as unverified and the pair_findings flag missing frozen Kalshi terms and an unverified ordinary-outcome check as Material. Polymarket explicitly sends cancellation or postponement past August 16 to Other, while Kalshi supplies no corresponding contingency clause. A rare disagreement between ESPN and credible reporting could also leave the venues resolving differently because Kalshi names ESPN and Polymarket allows a consensus of credible reporting. The verifier's overall relationship label is “identical,” but that does not resolve those evidence and contingency gaps.

**Model review 2 — proposed tier: Material.**

The ordinary award outcome appears aligned, but Polymarket explicitly resolves to Other if the ESPYS are cancelled or postponed past August 16, 2025, while the supplied Kalshi rules state no corresponding contingency payout. That creates a documented basis for non-equivalent settlement, although Kalshi’s payout in that contingency cannot be determined from these rules. The independent checks also flag Kalshi terms as missing and outcome verification as Material; the outcome verifier reports the timing check as passing but side mapping as unverified, so its identical relationship label does not resolve those issues.

**Checks and policy findings:**

- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** ESPN reports that another athlete won, while a consensus of credible reporting says Lamine Yamal won, and Polymarket uses that consensus for resolution. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** The 2025 ESPYS are cancelled or postponed past August 16, 2025. Polymarket resolves to Other; the supplied Kalshi rule does not state a cancellation or postponement payout. A payout in this situation is not determined by the rules.


## 51. KXEUROVISION-25-AZE

**Kalshi market:** Eurovision Winner 2025

**Your initial decision:** capped.

**Your initial reason:** Kalshi does not specify what happens if the announcement is delayed

### Polymarket 521572 — Will Azerbaijan win Eurovision 2025?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The ordinary winner outcome aligns: both YES sides depend on Azerbaijan winning, so a YES/NO hedge pays $1. However, Polymarket explicitly resolves to Other if no winner is announced by its July 31, 2025 cutoff, while the supplied Kalshi rule gives no corresponding cutoff. If Azerbaijan is announced as the winner only after that cutoff, Kalshi YES can pay $1 and Polymarket YES pays $0, making the same-direction hedge pay $2. This is an exceptional but explicit payout divergence. The tie-rule difference is not listed as a divergence because boundary-only ties are covered by accepted_policy. The supplied outcome_verification and pair_findings independently flag unresolved verification and missing Kalshi terms.

**Model review 2 — proposed tier: Material.**

The ordinary winner condition is aligned, and no payout divergence is established by the supplied terms for the same-direction YES/NO hedge. The tie-rule difference is a boundary-only tie, which the accepted policy says not to report as a divergence. However, the Kalshi material gives no tie or missing-winner treatment, and its settlement terms could not be frozen: the supplied independent checks mark timing and side mapping unverified and identify missing Kalshi terms as Material. The supplied pair findings also classify outcome verification as Material. These unresolved terms prevent an Equivalent rating.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** No winner is announced by July 31, 2025, 11:59 PM ET, so Polymarket resolves to Other; Azerbaijan is subsequently announced as the winner. The hedge legs (Kalshi YES and Polymarket NO) then pay $1 and $1, respectively. rare_probability is not set (TODO: team decision).


## 52. KXEUROVISION-25-FRA

**Kalshi market:** Eurovision Winner 2025

**Your initial decision:** capped.

**Your initial reason:** Kalshi rules do not specify what happens in case of a tie and in case the winner announcement is delayed

### Polymarket 521580 — Will France win Eurovision 2025?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The selected outcomes are broadly aligned on an ordinary, timely, unambiguous winner, but the terms are not equivalent. Polymarket expressly resolves to Other if no winner is announced by its stated cutoff, while Kalshi provides no corresponding deadline or fallback. Polymarket also accepts a consensus of credible reporting, whereas Kalshi names BBC and The New York Times without specifying whether a preliminary call or later official result controls. The supplied outcome_verification independently reports timing and side mapping as unverified; pair_findings independently flag missing Kalshi terms and unverified ordinary-outcome checks as Material. The tie-only difference is not separately counted as a divergence under the accepted boundary-only tie policy.

**Model review 2 — proposed tier: Material.**

The ordinary winning condition is aligned, and an early Polymarket No after elimination would ordinarily match Kalshi's eventual No for France. However, Polymarket has an explicit cutoff that can settle to the distinct Other outcome, while the Kalshi text supplies no corresponding deadline or contingency rule. If the contest is delayed past that cutoff and France later wins, Polymarket YES pays 0 while Kalshi YES can pay 1, so the same-direction YES/NO hedge totals $2 rather than $1. The supplied outcome_verification independently reports timing and side mapping as unverified and passed as null; pair_findings independently marks missing Kalshi terms and outcome verification Material. The tie discrepancy is not counted as a divergence because the accepted policy excludes tie-only differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** No winner is announced by Polymarket's July 31, 2025, 11:59 PM ET cutoff, but France is subsequently announced as the winner. Polymarket resolves to Other at its cutoff, while Kalshi's France-win condition is eventually met. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** A consensus of credible reporting identifies France as the winner and is used to resolve Polymarket YES, but the later official Eurovision result identifies another country. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** No Eurovision 2025 winner has been announced by Polymarket's July 31, 2025, 11:59 PM ET cutoff, so Polymarket resolves to Other; the contest is subsequently held and France wins. rare_probability is not set (TODO: team decision).


## 53. KXEUROVISION-25-GRE

**Kalshi market:** Eurovision Winner 2025

**Your initial decision:** capped.

**Your initial reason:** Kalshi rules do not specify what happens in case of a tie and in case the winner announcement is delayed

### Polymarket 521583 — Will Greece win Eurovision 2025?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

There is a concrete, though very unlikely, cutoff divergence: if Greece eventually wins but no winner has been announced by Polymarket's stated deadline, Polymarket resolves the Greece market to Other while Kalshi's supplied rule still resolves YES based on Greece winning. The stated early close on Kalshi does not provide a different settlement rule. A Material tier is appropriate because this contingency can make the same-direction YES/NO hedge pay more than $1 in total. Independently, the provided outcome_verification marks timing and side mapping unverified and has passed=null; pair_findings separately assigns Material to missing Kalshi terms and the unverified outcome checks.

**Model review 2 — proposed tier: Material.**

The supplied outcome clauses appear aligned for an ordinary Greece win or loss, and the Polymarket elimination and no-winner provisions do not, on their own, establish a payout mismatch for the selected Greece YES side. No concrete divergence with determined payouts is supported by these excerpts. Nevertheless, this is not verified as equivalent: the independent outcome_verification reports timing and side mapping as unverified, while pair_findings flags missing Kalshi terms and an unverified ordinary-outcome check as Material. The Polymarket tie and Other provisions are expressly captured above; the excerpts do not establish how Kalshi handles a tie or a missing winner.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** Greece eventually wins Eurovision 2025, but no winner is announced by July 31, 2025, 11:59 PM ET. Kalshi's supplied rule pays YES for a Greece win; Polymarket resolves to Other at its stated cutoff. rare_probability is not set (TODO: team decision).


## 54. KXEUROVISION-25-MAL

**Kalshi market:** Eurovision Winner 2025

**Your initial decision:** capped.

**Your initial reason:** Kalshi rules do not specify what happens in case of a tie and in case the winner announcement is delayed

### Polymarket 521591 — Will Malta win Eurovision 2025?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The ordinary winner condition appears aligned: Malta winning makes both selected YES contracts pay, while another country winning leaves both YES contracts unpaid. However, Polymarket explicitly resolves to Other if no winner is announced by its cutoff, while the Kalshi excerpt supplies no corresponding deadline or contingency rule. A delayed announcement followed by Malta being declared the winner can therefore make the two YES payouts differ. The provided outcome_verification also leaves timing and side mapping unverified, and pair_findings flags missing Kalshi terms and ordinary-outcome verification as Material. The exact-tie difference is not listed as a divergence because accepted_policy treats boundary-only ties as Minor; the tie terms are recorded above.

**Model review 2 — proposed tier: Material.**

The stated winner condition is aligned for the ordinary case, and the supplied evidence does not establish a concrete non-tie situation in which the selected YES payouts differ. The exact-tie distinction is excluded under accepted_policy. However, the pair is not suitable for an Equivalent rating: Kalshi's settlement sources are listed without source hierarchy or a specified controlling measure, while Polymarket has a named official source, a credible-reporting alternative, an early-elimination resolution clause, and an Other outcome after a deadline. The independent verification evidence also leaves timing and side mapping unverified, and the pair findings flag missing Kalshi terms. These unresolved terms support a Material rating.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** No Eurovision winner has been announced by Polymarket’s July 31, 2025, 11:59 PM ET cutoff, so Polymarket resolves the market to Other; a winner is subsequently announced and Malta is declared the winner. The Kalshi excerpt has no matching cutoff or no-winner rule. rare_probability is not set (TODO: team decision).


## 55. KXEUROVISION-25-NOR

**Kalshi market:** Eurovision Winner 2025

**Your initial decision:** capped.

**Your initial reason:** Kalshi rules do not specify what happens in case of a tie and in case the winner announcement is delayed

### Polymarket 521594 — Will Norway win Eurovision 2025?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The ordinary winner condition appears aligned, but the evidence does not establish equivalent settlement terms: Kalshi lists BBC and The New York Times without a hierarchy or stated handling for ties and missing winners, while Polymarket specifies an alphabetical tie-break and an Other outcome if no winner is announced by a deadline. The supplied independent checks also leave timing and side mapping unverified and flag missing Kalshi terms. The tie-only payout difference is not listed as a divergence because accepted_policy excludes divergences arising only from that boundary case.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.


## 56. KXEUROVISION-25-SLO

**Kalshi market:** Eurovision Winner 2025

**Your initial decision:** capped.

**Your initial reason:** Kalshi rules do not specify what happens in case of a tie and in case the winner announcement is delayed

### Polymarket 521599 — Will Slovenia win Eurovision 2025?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The ordinary winner condition appears aligned, but the Polymarket rules specify an alphabetical tie-break while Kalshi's supplied rule does not specify a tie rule. That can produce opposite selected-side payouts in a tied result. Polymarket also has an explicit Other-outcome deadline fallback and an early-elimination resolution term absent from the supplied Kalshi rules. These differences prevent treating the pair as equivalent. The independent outcome-verification record reports timing as unverified and side mapping as unverified, and its pair findings mark missing Kalshi terms and outcome verification as Material.

**Model review 2 — proposed tier: Material.**

The pair’s ordinary winner condition appears aligned, and the supplied terms do not establish a concrete payout mismatch for an ordinary winner or a no-winner contingency. However, Kalshi’s supplied terms give only the Yes condition and named settlement sources, while the independent checks report Kalshi terms missing and both timing and side mapping unverified. Polymarket additionally has an explicit Other outcome if no winner is announced by its deadline and an alphabetical tie rule; Kalshi’s supplied terms do not specify corresponding treatment. These unresolved terms prevent treating the hedge as equivalent. No mismatch is asserted where the supplied rules do not determine both payouts.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_edge (Material):** Two or more countries tie, the EBU's official rules declare Slovenia the winner, but another tied country comes first alphabetically. Kalshi's stated winner condition pays YES for Slovenia; Polymarket's explicit alphabetical tie-break selects the other country. rare_probability is not set (TODO: team decision).


## 57. KXEUROVISION-25-SWE

**Kalshi market:** Eurovision Winner 2025

**Your initial decision:** capped.

**Your initial reason:** Kalshi rules do not specify what happens in case of a tie and in case the winner announcement is delayed

### Polymarket 521601 — Will Sweden win Eurovision 2025?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The ordinary winner outcome is aligned for Sweden, and the possible difference in tie handling is excluded under the accepted boundary-only-tie policy. However, Kalshi gives no stated settlement rule for a contest that has no announced winner, while Polymarket explicitly resolves to Other at its cutoff. That leaves the hedge's total payout in that contingency undetermined. This is also consistent with the pair's independent checks: outcome verification is unverified, and pair findings flag missing Kalshi terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Material.**

The markets agree on the ordinary Sweden-wins outcome, but Polymarket explicitly resolves to Other if no winner is announced by its stated deadline, while the Kalshi evidence supplies no corresponding cutoff or contingency. A delayed announcement followed by a later Sweden win can therefore produce different selected-YES payouts. The tie-rule difference is not counted as a divergence because the accepted policy excludes boundary-only ties. Independently, outcome_verification reports timing and side mapping as unverified, and pair_findings flags missing Kalshi terms and an unverified ordinary-outcome check; these checks support a Material tier.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** No Eurovision 2025 winner is announced by July 31, 2025, 11:59 PM ET. Polymarket resolves to Other, but the supplied Kalshi terms state no corresponding fallback or settlement outcome. A payout in this situation is not determined by the rules.
- **divergence_exceptional (Material):** No Eurovision winner is announced by July 31, 2025, 11:59 PM ET, so Polymarket resolves to Other; a winner is announced later and Sweden ultimately wins. rare_probability is not set (TODO: team decision).


## 58. KXEUROVISIONJURY-25-ICE

**Kalshi market:** Who will win the Jury Vote in Eurovision 2025?

**Your initial decision:** rejected.

**Your initial reason:** No matching contract

### Polymarket 537586 — Will Sweden be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537587 — Will Austria be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not the same: Kalshi YES is Iceland winning, while Polymarket YES is Austria winning. Under the same-direction hedge (Kalshi YES plus Polymarket NO), an Iceland win pays 2 in total and an Austria win pays 0, rather than 1. This is a material outcome mismatch, not an accepted-policy boundary difference. The supplied outcome_verification reports identical outcomes, but its own side_mapping check is unverified and the quoted market definitions name different countries. pair_findings independently assigns Material to both terms_missing and outcome_verification.

**Model review 2 — proposed tier: Blocking.**

The selected Yes outcomes concern different countries: Kalshi Yes is Iceland, while Polymarket Yes is Austria. In ordinary outcomes, one country can win while the other does not, so the same-direction hedge can pay $0 or $2 rather than exactly $1. The supplied outcome_verification checks timing but marks side_mapping unverified; pair_findings independently flags missing frozen Kalshi terms and ordinary-outcome verification as Material. Those checks reinforce, but do not remove, the direct mismatch between the named outcomes. The explicit Polymarket tie rule is captured above; the accepted boundary-only tie policy is not treated as a divergence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote and Austria does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Austria wins the Eurovision 2025 Grand Final jury vote and Iceland does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Jury Vote and Austria does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Austria receives the highest number of professional-jury points and Iceland does not win the Jury Vote. A divergence in the normal course of the event.

### Polymarket 537588 — Will France be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes concern different countries: Iceland on Kalshi and France on Polymarket. In ordinary outcomes, either country winning makes the same-direction YES/NO hedge pay 0 or 2 dollars rather than exactly 1 dollar. The Polymarket terms also provide a no-winner-by-deadline resolution, while the supplied Kalshi rule gives no corresponding deadline or fallback. Independently, the supplied outcome_verification flags timing as unverified and the side mapping as unverified, and pair_findings rates both missing Kalshi terms and outcome verification as Material.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes identify different countries: Iceland on Kalshi and France on Polymarket. In ordinary outcomes where either of those countries wins the Jury Vote, the same-direction YES/NO hedge pays either 0 or 2 dollars rather than exactly 1 dollar. The supplied outcome-verification record labels the relationship identical, but its timing check is unverified because the event classifications differ, and its side-mapping check is also unverified. The pair findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. The supplied accepted policy does not excuse these differences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote, and France does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** France wins the Eurovision 2025 Jury Vote, and Iceland does not. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** No winner is announced by the Polymarket deadline of July 31, 2025, 11:59 PM ET. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** France wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537589 — Will Israel be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The rules do not define the same selected outcome: Kalshi YES is Iceland, while Polymarket YES is Israel. If Iceland wins the jury vote, the Kalshi selected side pays YES while the Polymarket selected side pays NO, so the same-direction hedge pays 2 rather than 1. Kalshi also names settlement sources without stating their hierarchy or a tie/fallback rule, unlike Polymarket's stated EBU tie-break and no-winner deadline fallback. The supplied outcome_verification reports an identical relationship, but its side_mapping check is unverified; pair_findings independently flags missing Kalshi terms and an unverified ordinary-outcome check as Material.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes name different countries: Kalshi YES is Iceland winning the Jury Vote, while Polymarket YES is Israel receiving the most professional-jury points. In an ordinary completed contest, either country winning can make the same-direction YES/NO hedge pay 0 or 2 dollars rather than 1. The supplied outcome-verification check finds the event timing compatible but leaves side mapping unverified; the independent pair finding also flags missing frozen Kalshi terms, both at Material severity. Kalshi names BBC, The New York Times, and AP as settlement sources without specifying their hierarchy or a tie/fallback rule. Polymarket separately specifies EBU tie-breaking and a No result if no winner is announced by its stated deadline.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote, and therefore Israel is not the country receiving the highest number of professional-jury points. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote, and Israel does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Israel receives the highest number of professional-jury points, and Iceland does not win the Jury Vote. A divergence in the normal course of the event.

### Polymarket 537590 — Will Netherlands be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes name different countries: Iceland on Kalshi and the Netherlands on Polymarket. In an ordinary result where the Netherlands wins the jury vote, Kalshi YES pays 0 and Polymarket YES pays 1, so the same-direction hedge (Kalshi YES plus Polymarket NO) pays 0 rather than $1. The outcome_verification record calls the relationship identical, but its side_mapping check is unverified; the supplied rules themselves show the different countries. pair_findings separately marks terms_missing and outcome_verification as Material. Together with the ordinary-course zero-payout case, these checks support Blocking.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes refer to different countries: Kalshi YES is Iceland winning the jury vote, while Polymarket YES is the Netherlands being the jury winner. In an ordinary result where Iceland wins, the hedge legs (Kalshi YES and Polymarket NO) can both pay, for a total of $2; where the Netherlands wins, neither hedge leg pays, for a total of $0. The supplied outcome-verification check labels the relationship identical, but its side-mapping check is unverified, and the pair findings flag ordinary-outcome verification as Material. The country mismatch in the supplied market definitions is decisive regardless of that automated label.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Netherlands receives the highest number of professional jury points in the Eurovision 2025 Grand Final and wins the jury vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote, while the Netherlands does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Netherlands receives the highest number of professional-jury points, while Iceland does not win the Jury Vote. A divergence in the normal course of the event.

### Polymarket 537591 — Will Finland be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are for different countries: Kalshi specifies Iceland, while Polymarket specifies Finland. Thus, if Iceland wins, the held Kalshi YES and Polymarket NO legs pay 2 in total; if Finland wins, they pay 0. This is a substantive outcome mismatch, not a boundary-only tie difference. The supplied outcome_verification reports an identical relationship but leaves side mapping unverified; the separate pair_findings flag missing Kalshi terms and rates outcome verification Material. Those checks do not establish that the country-specific outcomes are equivalent.

**Model review 2 — proposed tier: Blocking.**

The selected Yes outcomes identify different countries: Kalshi Yes is Iceland, while Polymarket Yes is Finland. In ordinary outcomes where either country wins, the two selected Yes contracts can diverge, so holding Kalshi Yes and Polymarket No does not reliably produce exactly $1. This is a Blocking mismatch, not a timing or threshold difference. The supplied outcome_verification labels the relationship identical, but its side_mapping check is unverified; the market titles and Kalshi rule identify different selected countries. The independent pair_findings also identify missing Kalshi terms and a Material outcome-verification concern.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote, while Finland does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Finland receives the highest number of professional-jury points in the Grand Final, while Iceland does not win the Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Finland wins the professional-jury vote in the Eurovision 2025 Grand Final. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the professional-jury vote in the Eurovision 2025 Grand Final. A divergence in the normal course of the event.

### Polymarket 537592 — Will Estonia be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537593 — Will Ukraine be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537594 — Will Albania be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537595 — Will Czechia be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537596 — Will Italy be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537597 — Will Switzerland be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537598 — Will Belgium be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537599 — Will Malta be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.

### Polymarket 537600 — Will another country be the Jury Winner in the Eurovision 2025 Grand Final?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The submitted same-direction pair selects different countries: Kalshi Yes is Iceland winning, while Polymarket Yes is Sweden winning. Thus ordinary outcomes in which either country wins produce a total payout of 0 or 2 for the proposed YES/NO hedge, rather than 1. The supplied outcome_verification reports timing as unverified and side mapping as unverified; its relationship label does not resolve the different selected countries. The supplied pair_findings independently rate missing Kalshi terms and unverified ordinary-outcome checks as Material. No opposite-direction pair was submitted.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are for different countries: Iceland on Kalshi and Sweden on Polymarket. If either country wins the jury vote, the same-direction YES/NO hedge does not total $1: it totals $2 if Iceland wins and $0 if Sweden wins. A third country winning would make both selected YES contracts pay $0 and the hedge total $1. This is a material underlying-outcome mismatch, not a small settlement variation. The supplied outcome_verification independently reports timing as unverified and side mapping as unverified, while pair_findings independently assigns Material to missing frozen Kalshi terms and unverified ordinary-outcome checks; those checks reinforce the material assessment.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether BBC, Eurovision, The New York Times is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sweden wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Iceland wins the Eurovision 2025 Jury Vote. A divergence in the normal course of the event.


## 59. KXCANNDPSEATS-25-23.0

**Kalshi market:** between 21 to 25 New Democratic Party seats won?

**Your initial decision:** capped.

**Your initial reason:** The rules may diverge if results are not known by Polymarket's deadline. Polymarket then splits 50-50

### Polymarket 529254 — Will NDP win between 21 and 25 seats in the next Canadian Election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The stated election and seat-count measure are aligned, but the Polymarket passages supplied here do not specify the 21–25-seat bucket, so its equivalence to Kalshi’s bucket cannot be verified from the cited rules. Polymarket also explicitly pays 50-50 if results are not known by its deadline, while no corresponding Kalshi fallback is stated. The settlement evidence differs as well: Kalshi names CBC, whereas Polymarket uses a consensus of credible reporting and Elections Canada in cases of ambiguity. These unresolved terms make the pair materially non-equivalent rather than reliably hedged.

**Model review 2 — proposed tier: Material.**

The markets refer to the same election and the same party's House of Commons seats, and the Kalshi rule explicitly gives a 21–25 seat band. However, the supplied Polymarket resolution text does not state that band, so the key outcome equivalence cannot be verified from its cited rules. Polymarket also explicitly pays 50-50 if results are not known by its cutoff, while the supplied Kalshi rules give no corresponding payout or settlement deadline. The unsupported band and unresolved contingency make this more than a minor documentation difference; the supplied evidence supports a Material tier for the same-direction pairing. No opposite-direction pair was supplied.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** Election results remain unknown at Polymarket's stated deadline, but are later determined; for this concrete case, the eventual CBC result is 23 NDP seats. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** Credible reporting settles on an NDP seat count within the titled 21–25 range, such as 23, while CBC reports a count outside the range, such as 20, and Polymarket does not treat the reporting as ambiguous. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** The election results are still not known at December 31, 2025, 11:59 PM ET. Polymarket's stated fallback applies; the supplied Kalshi rules do not specify a fallback payout for this situation. A payout in this situation is not determined by the rules.


## 60. KXCANNDPSEATS-25-28.0

**Kalshi market:** between 26 to 30 New Democratic Party seats won?

**Your initial decision:** capped.

**Your initial reason:** The rules may diverge if results are not known by Polymarket's deadline. Polymarket resolves 50-50 then

### Polymarket 529255 — Will NDP win between 26 and 30 seats in the next Canadian Election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The stated seat-count question and election period appear aligned, but equivalence is not established. The supplied outcome_verification reports the operator, bucket, units, and side mapping as unverified, and pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks at Material. The rules also differ in their stated resolution sources: Kalshi names CBC, while Polymarket uses a consensus of credible reporting and specifies Elections Canada if there is ambiguity. Polymarket expressly pays 50-50 if results remain unknown by its deadline; the supplied Kalshi rules state no corresponding fallback. A source disagreement could therefore make the same-direction YES/NO hedge fail to total $1.

**Model review 2 — proposed tier: Material.**

The stated seat-count outcome appears aligned, but the supplied Polymarket passages do not state the 26–30 bucket or its inclusivity, while the Kalshi passage does not specify a fallback or resolution deadline. Polymarket expressly pays 50-50 if results are still unknown at its deadline, creating a concrete potential mismatch. The independent pair findings also identify missing Kalshi terms and unverified ordinary-outcome checks as Material; the outcome-verification checks are themselves unverified.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether CBC is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** A concrete reporting disagreement: CBC reports that the NDP won 25 seats, while credible reporting has an unambiguous consensus that it won 26 seats. The selected Kalshi YES side is outside its stated 26-to-30 range, while the selected Polymarket YES side is inside its stated range. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** Election results are not known by Polymarket's December 31, 2025, 11:59 PM ET deadline, but are later determined to be 25 NDP seats. rare_probability is not set (TODO: team decision).


## 61. KXCHOPSTICKS-25

**Kalshi market:** Will SpaceX successfully use the chopsticks to catch the next Starship SuperHeavy launch?

**Your initial decision:** capped.

**Your initial reason:** The rocket could not lift off and delay the lunch past the Dec 31st polymarket deadline

### Polymarket 513191 — Will the chopsticks catch SpaceX's Super Heavy?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The stated event is similar, but the Kalshi rule refers to the next Starship SuperHeavy launch while Polymarket specifies the sixth launch, and only Polymarket provides an explicit no-launch deadline and catch criteria. A concrete mismatch is possible if the sixth launch has not occurred by Polymarket's deadline and later occurs successfully: Polymarket is already No while Kalshi can resolve Yes on the later next launch. This is a material settlement difference, not merely a timing tolerance or boundary-only tie issue. As independent checks, the supplied outcome_verification reports timing and side mapping as unverified, and pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Material.**

The outcomes are not established as equivalent: Kalshi refers to the next Starship SuperHeavy launch without identifying it as the sixth launch or specifying a cutoff, while Polymarket is limited to the sixth launch and resolves No if that launch has not occurred by its stated deadline. Polymarket also defines a successful catch more specifically. The referenced Kalshi terms are not fully frozen, and the supplied outcome-verification record reports timing and side mapping as unverified; its pair findings independently flag missing terms and an unverified ordinary-outcome check. These differences can leave a hedge paying something other than $1.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether SpaceX is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** The sixth launch has not occurred by Polymarket's stated deadline, so Polymarket resolves No; later, that sixth launch occurs as the next Starship SuperHeavy launch and is successfully caught by the chopsticks. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** The sixth launch has not occurred by Polymarket's stated deadline, but a later next Starship SuperHeavy launch is successfully caught by the chopsticks. Kalshi resolves on that later next launch; Polymarket has already resolved No for failure to meet its deadline. rare_probability is not set (TODO: team decision).


## 62. KXNEWROLEX-26JAN-JDOR

**Kalshi market:** Who will be the next CEO of X?

**Your initial decision:** capped.

**Your initial reason:** An announcement is enough for the market to resolve for Polymarket which could lead to a situation where the person is announced but then not actually takes the job

### Polymarket 561593 — Will Jack Dorsey be the next CEO of X?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The rules do not define the same qualifying outcome: Kalshi requires Jack Dorsey to be confirmed as CEO before its cutoff, while Polymarket resolves on the first officially announced permanent successor and treats the announcement as sufficient even if that person never becomes CEO. Polymarket also expressly excludes interim CEOs. The supplied outcome_verification independently flags timing and side mapping as unverified, and pair_findings identifies missing Kalshi terms and unverified ordinary-outcome checks; those checks do not establish equivalence. The date-only cutoffs have no stated time zone, so an exact UTC deadline cannot be established from these rules.

**Model review 2 — proposed tier: Material.**

The outcomes are not identical despite the verifier's reported relationship label: Kalshi requires Jack Dorsey to be confirmed as CEO before Jan 1, 2026, while Polymarket pays on the qualifying announcement by Dec 31, 2025, even if he never becomes CEO. The announcement criterion and the confirmation criterion can produce different YES/NO results, and Polymarket expressly excludes interim CEOs. The supplied verification record also marks timing and side mapping unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks. These unresolved and substantive differences support a Material tier.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, TechCrunch, The Athletic, The Information, The New York Times, The Wall Street Journal, The Washington Post, Wired, X Corp., company/organization, the Associated Press is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Jack Dorsey is officially announced as the first permanent successor by December 31, 2025, but never becomes CEO and is not confirmed as CEO before January 1, 2026. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A person other than Jack Dorsey is first officially announced as the permanent successor by December 31, 2025, and Jack is subsequently confirmed as CEO before January 1, 2026. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Jack Dorsey is confirmed as an interim CEO before January 1, 2026, but no permanent successor is announced by December 31, 2025. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** X Corp. officially announces Jack Dorsey as its next permanent CEO successor by December 31, 2025, but he is not confirmed as CEO before Jan 1, 2026 (for example, he is confirmed on Jan 1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Jack Dorsey is confirmed as an interim CEO before Jan 1, 2026, but no qualifying announcement naming him as the next permanent successor occurs by December 31, 2025. A divergence in the normal course of the event.


## 63. KXNEWROLEX-26JAN-NBIE

**Kalshi market:** Who will be the next CEO of X?

**Your initial decision:** capped.

**Your initial reason:** Kalshi requires confirmation as CEO, while Polymarket resolves YES on an official announcement as permanent successor even if the announced person never becomes CEO.

### Polymarket 561602 — Will Nikita Bier be the next CEO of X?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The pair has materially different outcome definitions: Kalshi requires Nikita Bier to be confirmed as CEO before its cutoff, while Polymarket resolves on the first officially announced permanent successor and explicitly says the announcement suffices even if that person never becomes CEO. Therefore, the same-direction YES/NO hedge can fail to return exactly $1 in ordinary scenarios. The supplied outcome_verification independently marks timing unverified and side mapping unverified, and pair_findings independently flags missing frozen Kalshi terms and unverified ordinary-outcome checks; these reinforce a Material tier. No opposite-direction tier is proposed because this pair is mapped same direction.

**Model review 2 — proposed tier: Material.**

Material: the Kalshi YES condition requires Bier to be confirmed as CEO, while Polymarket YES can be triggered by an announcement even if that person never becomes CEO, and Polymarket excludes interim CEOs. Thus the two selected YES outcomes are not equivalent. The supplied outcome_verification also leaves timing and side mapping unverified, and pair_findings independently flags missing frozen Kalshi terms and ordinary-outcome verification as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, Company/organization, MSNBC, Politico, Reuters, Semafor, TechCrunch, The Athletic, The Information, The New York Times, The Wall Street Journal, The Washington Post, Wired, X Corp, the Associated Press is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Nikita Bier is officially announced as the next permanent successor by the Polymarket deadline, but never becomes or is confirmed as CEO for X before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A different person is first officially announced as the next permanent successor, and Bier later becomes confirmed as CEO before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** X Corp officially announces Nikita Bier as its next permanent successor by the deadline, but he does not actually become CEO and is not confirmed as CEO for X before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** Bier is confirmed as an interim CEO before the Kalshi cutoff, but is not officially announced as the next permanent successor by the Polymarket deadline. rare_probability is not set (TODO: team decision).


## 64. KXNEWROLEX-26JAN-SSAN

**Kalshi market:** Who will be the next CEO of X?

**Your initial decision:** capped.

**Your initial reason:** Kalshi requires confirmation as CEO, while Polymarket resolves YES on an official announcement as permanent successor even if the announced person never becomes CEO.

### Polymarket 561598 — Will Sheryl Sandberg be the next CEO of X?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The definitions are not equivalent: Kalshi asks whether Sandberg is confirmed as CEO by its cutoff, while Polymarket resolves on the first qualifying official announcement and expressly says that the announced person need not become CEO. Thus ordinary announcement and succession sequences can make the two YES outcomes differ, leaving the same-direction YES/NO hedge with a total payout other than $1. The supplied outcome-verification record labels the relationship identical, but its timing and side-mapping checks are unverified and passed is null; its pair findings separately flag missing frozen Kalshi terms and unverified ordinary-outcome checks as Material. Those independent checks do not remove the rule-text divergence.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi requires Sheryl Sandberg to be confirmed as CEO, while Polymarket resolves YES based on her being the first officially announced permanent successor, even if she never becomes CEO. The reverse mismatch is also possible if another person is announced first but Sheryl is later confirmed as CEO before Kalshi's cutoff. These are meaningful outcome-definition differences, so the same-direction hedge is Material. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified, and the pair_findings separately flag missing terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, Bloomberg News, CBS, CNN, MSNBC, Politico, Reuters, Semafor, TechCrunch, The Athletic, The Information, The New York Times, The Wall Street Journal, The Washington Post, Wired, X Corp, company/organization, the Associated Press is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Sandberg is officially announced as the next permanent successor by the Polymarket deadline, but does not become CEO or is not confirmed as CEO for X before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** A different individual is first officially announced as the permanent successor to Yaccarino, and Sandberg is subsequently confirmed as CEO for X before the Kalshi cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Sheryl Sandberg is officially announced as the permanent successor by Polymarket's deadline, but does not become CEO and is never confirmed as CEO for X before Kalshi's deadline. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Another individual is officially announced first as the permanent successor by Polymarket's deadline, then Sheryl Sandberg is confirmed as CEO for X before Kalshi's deadline. A divergence in the normal course of the event.


## 65. KXSUPERBOWLHEADLINE-26-CHA

**Kalshi market:** Who will headline the Pro Football Championship halftime show?

**Your initial decision:** rejected.

**Your initial reason:** Kalshi requires the person to headline the event while Polymarket only needs them to perform

### Polymarket 555782 — Will Chappell Roan perform during the Super Bowl LX halftime show?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests whether she headlines a pro football championship halftime show before the end-of-2026 cutoff, while Polymarket tests whether she performs live and in person during the specifically identified Super Bowl LX show. The verifier independently flags timing as a failure, and the pair findings also identify missing frozen Kalshi terms. A YES/NO hedge can therefore pay 0 or 2 rather than exactly 1. The cancellation/delay clause adds a further exceptional mismatch when the show is delayed beyond Polymarket's cutoff but takes place with Roan headlining before Kalshi's cutoff.

**Model review 2 — proposed tier: Material.**

The contracts are not equivalent despite overlapping subject matter: Kalshi asks whether Roan headlines a pro football championship halftime show by the end of 2026, while Polymarket asks whether she performs live and in person during the specifically scheduled Super Bowl LX halftime show. A guest performance can satisfy Polymarket without being the headliner, and the Polymarket cancellation/delay cutoff can resolve No even if a later show meets Kalshi's broader deadline. The supplied outcome verification independently flags the timing mismatch, and the pair findings flag the proposed ordinary outcomes as different. These differences can produce a non-$1 combined payout, so the same-direction hedge is Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, CBS, CNN, Footage of the Super Bowl LX halftime show, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found deadline_utc stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Chappell Roan performs live and in person as a guest during the Super Bowl LX halftime show but is not its headliner. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Chappell Roan headlines the Super Bowl LX halftime show but does not perform live and in person during it. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The Super Bowl LX show is delayed beyond March 31, 2026, 11:59 PM ET, then takes place before the Kalshi deadline with Chappell Roan headlining. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Roan performs live and in person as a guest during the Super Bowl LX halftime show, but another performer headlines the show. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The scheduled show is cancelled or delayed beyond March 31, 2026, 11:59 PM ET; a replacement or rescheduled pro football championship halftime show occurs before December 31, 2026, and Roan headlines it. rare_probability is not set (TODO: team decision).


## 66. KXSUPERBOWLHEADLINE-26-HAR

**Kalshi market:** Who will headline the Pro Football Championship halftime show?

**Your initial decision:** rejected.

**Your initial reason:** Kalshi requires the person to headline the event while Polymarket only needs them to perform

### Polymarket 555807 — Will Harry Styles perform during the Super Bowl LX halftime show?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The contracts are not equivalent despite the verification record's identical label. Kalshi tests whether Harry Styles headlines a pro football championship halftime show before Dec 31, 2026, while Polymarket tests whether he performs live and in person at the specifically identified Super Bowl LX show. A performer who is not the headliner can make Polymarket Yes while Kalshi is No; a headline at another qualifying championship event can make Kalshi Yes while Polymarket is No. Polymarket also expressly resolves No if the show is cancelled or delayed past its cutoff. These are payout-relevant differences in ordinary outcomes and contingencies, so the hedge is Material.

**Model review 2 — proposed tier: Material.**

The rules differ on the qualifying condition: Kalshi requires Harry Styles to headline a pro football championship halftime show before Dec 31, 2026, while Polymarket requires him to perform live and in person during the specifically named Super Bowl LX halftime show. A guest performance could satisfy Polymarket but not Kalshi, so the same-direction hedge can fail to offset. Polymarket also explicitly resolves No if the event is cancelled or delayed beyond its stated deadline; that contingency is captured in its fallback field. The supplied outcome_verification labels the relationship identical, but its timing and side-mapping checks are unverified, and pair_findings independently flags missing Kalshi terms and an unverified ordinary-outcome check as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC, Axios, CBS, CNN, Footage of the Super Bowl LX halftime show, MSNBC, Politico, Reuters, Semafor, The Associated Press, The Information, The New York Times, The Wall Street Journal, The Washington Post is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Harry Styles performs live and in person during the Super Bowl LX halftime show but is not the headliner. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Harry Styles headlines a qualifying pro football championship halftime show before Dec 31, 2026, but does not perform during the Super Bowl LX halftime show. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The Super Bowl LX show is cancelled or delayed beyond the Polymarket cutoff, while Harry Styles headlines a qualifying pro football championship halftime show before Dec 31, 2026. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Harry Styles performs live and in person during the Super Bowl LX halftime show as a guest, but does not headline the show. A divergence in the normal course of the event.


## 67. KXTOPALBUMRECORDTLOASG-TLOASG-1

**Kalshi market:** How many straight weeks will The Life of a Showgirl be #1?

**Your initial decision:** rejected.

**Your initial reason:** Requires multiple contracts to match outcome

### Polymarket 575507 — Will 'The Life of a Showgirl' be #1 for 0 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575508 — Will 'The Life of a Showgirl' be #1 for 1 straight week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575509 — Will 'The Life of a Showgirl' be #1 for 2 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The central streak condition appears aligned, but Polymarket has an explicit cutoff fallback to the lowest bracket if the album does not debut at #1 or is not released by the deadline, while the supplied Kalshi rules give no corresponding fallback or settlement deadline. Thus a later qualifying streak can leave the selected YES contracts with different payouts. The supplied outcome-verification check is unverified for operator, strike, timing, and side mapping; pair findings also flag missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Model review 2 — proposed tier: Material.**

The rules differ on which streak counts: Kalshi explicitly settles on the first streak, while Polymarket describes resolution by the number of consecutive weeks without a corresponding first-streak restriction in the supplied rules. A first streak of one week followed by a later two-week streak can therefore make the selected YES sides settle differently. Polymarket also has an explicit no-debut/not-released deadline fallback to the lowest bracket, while Kalshi's supplied rules state no equivalent deadline fallback. The pair's outcome_verification is unverified for operator, strike, timing, and side mapping, and pair_findings separately flags missing frozen Kalshi terms and unverified ordinary-outcome checks; these checks reinforce that equivalence is not established.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album does not debut at #1, but later achieves a consecutive run of more than one week at #1. Kalshi's first streak qualifies; Polymarket resolves to its lowest bracket under its non-#1-debut fallback. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET, but is released later and subsequently achieves a consecutive run of more than one week at #1. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album's first #1 streak is exactly one week, ends, and a later streak reaches at least two consecutive weeks. A divergence in the normal course of the event.

### Polymarket 575510 — Will 'The Life of a Showgirl' be #1 for 3 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The Kalshi rule specifies YES for more than one consecutive week and explicitly limits the market to the first streak. The Polymarket description establishes that consecutive weeks are counted from official weekly Billboard 200 publications, but the supplied rules do not independently state the selected YES threshold, leaving an important term unverified. A two-week streak is a concrete ordinary outcome where the apparent contract thresholds diverge: Kalshi YES pays while the three-week Polymarket YES does not, so the same-direction YES/NO hedge pays $2 rather than $1. The independent pair findings also identify missing frozen terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Material.**

The Kalshi rule explicitly wins at more than one consecutive week, while the Polymarket title asks for three straight weeks; a two-week streak can therefore make both YES contracts pay the same, producing a non-$1 total for a same-direction YES/NO hedge. Polymarket’s text also specifies a lowest-bracket fallback if the album fails to debut at #1 or is not released by its cutoff, while Kalshi states no corresponding fallback. The supplied outcome_verification leaves the operator, strike, timing, and side mapping unverified, and pair_findings independently flags missing terms and ordinary-outcome verification as Material. The stated boundary-only tie policy does not remove the ordinary two-week divergence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album's first Billboard 200 #1 streak lasts exactly two consecutive weekly chart publications. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album’s first Billboard 200 #1 streak lasts exactly two consecutive weeks. A divergence in the normal course of the event.

### Polymarket 575511 — Will 'The Life of a Showgirl' be #1 for 4 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575512 — Will 'The Life of a Showgirl' be #1 for 5 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The Kalshi rule explicitly sets YES at more than one consecutive week, while the Polymarket market title specifies five straight weeks and its supplied rules describe counting consecutive official weekly chart publications. Thus, in the ordinary case of a two-to-four-week streak, the selected YES outcomes differ and the same-direction hedge does not net to $1. The Polymarket rules supplied here do not include the bracket schedule or explicitly define the selected YES bracket, and the independent outcome-verification check likewise reports the operator and strike as unverified; that missing term prevents treating the pair as equivalent. The Polymarket lowest-bracket fallback for a non-debut at #1 or no release by its stated cutoff is recorded above; it does not itself create a hedge divergence because both selected YES sides would lose in that case.

**Model review 2 — proposed tier: Material.**

The rules do not establish equivalence: Kalshi explicitly settles YES for more than one consecutive week and specifies the first streak, while the supplied Polymarket rule passages do not state the selected YES threshold or bracket boundaries. Polymarket also has an explicit no-debut/no-release deadline and lowest-bracket fallback that Kalshi’s supplied rules do not have. The independent verification data likewise reports the operator and strike as unverified for Polymarket, so the selected YES outcomes cannot be confirmed as matching.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album debuts at #1 and holds the Billboard 200 #1 spot for, for example, three consecutive weekly chart publications, then loses the top spot before reaching five straight weeks. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album does not debut as #1, or is not released, by December 31, 2025 at 11:59 PM ET, but is released later and its first Billboard 200 #1 streak subsequently lasts more than one consecutive week. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album’s first #1 streak lasts exactly two consecutive weeks and then ends. A divergence in the normal course of the event.

### Polymarket 575513 — Will 'The Life of a Showgirl' be #1 for 6 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575514 — Will 'The Life of a Showgirl' be #1 for 7 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575515 — Will 'The Life of a Showgirl' be #1 for 8 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575516 — Will 'The Life of a Showgirl' be #1 for 9 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575517 — Will 'The Life of a Showgirl' be #1 for 10 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575518 — Will 'The Life of a Showgirl' be #1 for 11 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575519 — Will 'The Life of a Showgirl' be #1 for 12 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575520 — Will 'The Life of a Showgirl' be #1 for 13 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575521 — Will 'The Life of a Showgirl' be #1 for 14 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575522 — Will 'The Life of a Showgirl' be #1 for 15 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575523 — Will 'The Life of a Showgirl' be #1 for 16 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575524 — Will 'The Life of a Showgirl' be #1 for 17 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575525 — Will 'The Life of a Showgirl' be #1 for 18 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575526 — Will 'The Life of a Showgirl' be #1 for 19 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.

### Polymarket 575527 — Will 'The Life of a Showgirl' be #1 for 20 or more straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The declared same-direction mapping does not make these selected YES outcomes complements: Kalshi YES requires more than one consecutive week on the first streak, while Polymarket YES is the 0-week outcome. In ordinary cases of 0 weeks, both selected YES contracts pay 0; for more than one week, both pay 1. Thus the proposed YES/NO hedge can total 0 or 2 rather than exactly 1. The embedded outcome_verification independently labels the relationship “identical” but reports operator, strike, timing, and side-mapping as unverified, with passed=null; it does not establish equivalence. The independent pair_findings also identify missing frozen terms and unverified ordinary-outcome checks as Material. Those checks reinforce the concern, but the payout mismatch itself makes the proposed hedge Blocking.

**Model review 2 — proposed tier: Material.**

The selected outcomes are not complements: Kalshi YES requires more than one consecutive week, while Polymarket YES corresponds to the 0-week lowest bracket. If the album has zero #1 weeks, both hedge legs (Kalshi YES and Polymarket NO) lose; if it has more than one, both pay. The one-week outcome would pay exactly $1 in total, but the two ordinary-course divergences make this a material mismatch. The supplied outcome-verification checks are unverified, including the Polymarket threshold and side mapping, so the proposed mapping should be confirmed against the full market terms before trading.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has 0 consecutive weeks at #1 (including the ordinary case where it does not debut at #1). A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 1 consecutive week. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album records zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than 1 consecutive week in its first streak. A divergence in the normal course of the event.


## 68. KXTOPALBUMRECORDTLOASG-TLOASG-4

**Kalshi market:** How many straight weeks will The Life of a Showgirl be #1?

**Your initial decision:** rejected.

**Your initial reason:** Requires multiple contracts to match outcome

### Polymarket 575507 — Will 'The Life of a Showgirl' be #1 for 0 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The same-direction hedge pairs Kalshi YES (more than four consecutive weeks) with Polymarket NO (not zero weeks). If the album does not debut at #1—or is not released by Polymarket’s stated cutoff—Kalshi’s stated YES condition is not met while Polymarket resolves to its 0-week outcome, so the hedge can pay $0 rather than $1. The supplied outcome-verification record also leaves the Polymarket operator and strike unverified, and the pair findings flag missing terms and an unverified outcome comparison; these are material uncertainty, not proof of equivalence.

**Model review 2 — proposed tier: Material.**

The predicates are not complements: Kalshi YES requires more than four consecutive weeks, while Polymarket resolves according to the count and explicitly assigns the lowest bracket (0) if the album does not debut at #1 or is not released by its cutoff. For ordinary counts from one through four, both selected YES contracts lose; at five or more, both selected YES contracts win. Either case makes the YES/NO hedge total differ from $1. The supplied outcome_verification independently reports the operator, strike, timing, and side mapping as unverified, and pair_findings flags missing Kalshi terms and unverified ordinary-outcome checks as Material.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **extraction_disagreement (Material):** The two readings give different timing.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album does not debut at #1 by December 31, 2025, 11:59 PM ET (including if it is not released by then). A divergence in the normal course of the event.
- **divergence_normal_course (Material):** The album holds the #1 spot for one through four consecutive weeks. The judge reported a divergence whose stated payouts do not differ.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for more than four consecutive weeks. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album does not debut as #1 or is not released by December 31, 2025, 11:59 PM ET. rare_probability is not set (TODO: team decision).

### Polymarket 575508 — Will 'The Life of a Showgirl' be #1 for 1 straight week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The apparent YES conditions differ materially: Kalshi requires more than four consecutive weeks and specifies the first streak, while the Polymarket title asks about one straight week. Thus a run of one to four weeks can make the selected YES contracts diverge, leaving the same-direction YES/NO hedge short of a dollar. Polymarket also states a no-debut/no-release-by-deadline fallback that Kalshi does not state, although that trigger alone makes both selected YES contracts lose and does not create a hedge divergence. The supplied outcome_verification marks the operator, strike, timing, and side mapping unverified, and pair_findings independently flags missing terms and ordinary-outcome verification as Material. The exact Polymarket payout interpretation for counts above one is not fully specified in the supplied rule text, so the one-week interpretation follows the market title and should be verified before treating the pair as hedge-equivalent.

**Model review 2 — proposed tier: Material.**

The Kalshi YES condition is explicitly more than four consecutive weeks, while the Polymarket rules describe a count of consecutive weeks but do not state the selected YES bracket or its boundary. Thus the selected outcomes cannot be verified as equivalent from these documents. If the Polymarket YES is the one-week proposition indicated by its title, a four-week streak would produce different selected-side payouts; the missing bracket specification makes this a material terms gap rather than a demonstrated full mapping. The Polymarket zero-bracket fallback is explicitly stated, while Kalshi provides no corresponding fallback in the supplied clauses.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for one, two, or three consecutive weeks and then its first streak ends. Under the one-week threshold indicated by the Polymarket title, Polymarket YES wins while Kalshi YES does not. A divergence in the normal course of the event.
- **divergence_edge (Material):** The album's first streak is exactly four consecutive weeks. Polymarket YES is treated as satisfied by the one-week condition in its title, but Kalshi's strict 'more than 4' condition is not satisfied. rare_probability is not set (TODO: team decision).
- **divergence_edge (Material):** The album's first streak lasts exactly 4 consecutive weeks. This is a divergence if Polymarket YES represents at least one consecutive week, as suggested by the market title; the supplied Polymarket rules do not explicitly establish that selected-side boundary. A payout in this situation is not determined by the rules.
- **judge_disagreement (Material):** The two judge runs reached different tiers (Blocking, Material).

### Polymarket 575509 — Will 'The Life of a Showgirl' be #1 for 2 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575510 — Will 'The Life of a Showgirl' be #1 for 3 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The Kalshi rule explicitly requires more than four consecutive weeks, while the Polymarket title describes a three-straight-week YES outcome; a three- or four-week first streak therefore creates a likely non-complementary result. However, the supplied Polymarket rules do not specify the selected YES bracket or its payout threshold, and the independent outcome_verification reports the operator, strike, timing, and side mapping as unverified. The independent pair_findings also flags missing frozen Kalshi terms and an unverified ordinary-outcome comparison as Material. These documentation and outcome-alignment gaps warrant Material rather than Equivalent. The early-close clause is not treated as a settlement cutoff, and no tie divergence is reported.

**Model review 2 — proposed tier: Material.**

The markets do not establish equivalent YES criteria: Kalshi explicitly requires more than 4 consecutive weeks, while Polymarket's supplied description says it resolves by the number of consecutive weeks but does not state the selected YES threshold or bracket boundaries. The supplied Polymarket title refers to 3 straight weeks, so an exact 4-week first streak is a concrete apparent mismatch, but its payout mapping is not verified by the description. The independent outcome_verification check is unverified (including operator, strike, timing, and side mapping); pair_findings independently mark missing frozen Kalshi terms and unverified ordinary-outcome checks as Material. The accepted boundary-only-tie policy does not cover this threshold difference.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The first streak reaches exactly three or four consecutive weekly Billboard 200 publications at #1 and then ends. The Polymarket market title describes YES as three straight weeks, while Kalshi requires more than four; the supplied Polymarket rules do not independently state the bracket threshold, so its payout below relies on the title’s stated three-week criterion. A divergence in the normal course of the event.
- **divergence_edge (Material):** The first streak lasts exactly 4 consecutive weekly Billboard 200 chart publications and then ends. A payout in this situation is not determined by the rules.
- **judge_disagreement (Material):** The two judge runs reached different tiers (Blocking, Material).

### Polymarket 575511 — Will 'The Life of a Showgirl' be #1 for 4 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

Material: Kalshi explicitly requires more than 4 consecutive weeks, while the Polymarket rules provided here state that resolution depends on the consecutive-week count but do not define the selected YES threshold or bracket. Thus the apparent four-week comparison cannot be fully verified from the settlement rules. Polymarket also has a specified lowest-bracket fallback if the album fails to debut at #1 or is not released by its deadline, while Kalshi states no corresponding fallback. The supplied outcome_verification independently flags the operator and strike as unverified for Polymarket and does not pass the pair; pair_findings independently mark both missing terms and outcome verification Material.

**Model review 2 — proposed tier: Material.**

The Kalshi YES condition is explicitly more than four weeks, while the supplied Polymarket rules describe a count of consecutive weeks and a lowest bracket but do not give the bracket boundaries or establish how the selected YES side maps to that count. Thus the pair's selected-side equivalence cannot be verified, consistent with the supplied outcome_verification checks being unverified for operator, strike, bucket, timing, and side mapping. The Polymarket no-debut/no-release contingency is stated, but its payout for this selected YES side is not established by the supplied text. The independent pair_findings also identify missing terms and ordinary-outcome verification as Material. No definite non-$1 combined payout can be established from the supplied clauses without assuming the missing Polymarket bracket/side mapping.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_edge (Material):** The album's first #1 streak lasts exactly 4 consecutive weeks. This is a boundary between Kalshi's explicit '> 4' condition and the apparent four-week condition suggested by the Polymarket market title; the Polymarket settlement text does not itself establish the YES operator. A payout in this situation is not determined by the rules.

### Polymarket 575512 — Will 'The Life of a Showgirl' be #1 for 5 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

Material: Kalshi expressly limits its market to the album's first #1 streak, while Polymarket describes the number of consecutive weeks without a corresponding first-streak limitation. A possible later five-week streak after an initial shorter streak can therefore make the YES outcomes differ. The supplied outcome_verification reports an identical relationship but leaves the operator, strike, timing, and side mapping unverified; pair_findings independently mark missing terms and outcome verification as Material. These checks do not establish equivalence of the rules.

**Model review 2 — proposed tier: Material.**

The rules do not establish identical outcomes: Kalshi explicitly limits its market to the first streak, while Polymarket describes the consecutive-week count and separately mandates its lowest bracket if the album does not debut at #1 or is not released by its deadline. Those terms allow ordinary scenarios in which selected-side payouts diverge, so this is Material rather than Equivalent. Independently, the supplied outcome_verification marks operator, strike, timing, and side mapping unverified, and pair_findings flags missing terms and outcome verification; those checks do not override the quoted market rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts four weeks or fewer, ends, and a later streak reaches five consecutive weeks. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts four weeks or fewer, ends, and a later consecutive-week streak reaches five weeks. Kalshi covers only the first streak; Polymarket's stated count can include the later streak. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album does not debut at #1, but later reaches #1 and holds that position for more than four consecutive weeks. A divergence in the normal course of the event.

### Polymarket 575513 — Will 'The Life of a Showgirl' be #1 for 6 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The Kalshi YES rule is explicitly more than four consecutive weeks, while the Polymarket title specifies six straight weeks; a five-week first streak therefore produces a non-complementary result. The supplied Polymarket rules do not include the title’s six-week threshold in a cited passage or provide fuller bracket terms, so that side’s exact threshold and resolution mechanics are not independently verifiable from the rule text. The explicit Polymarket fallback to the lowest bracket is a separate contingency and does not itself create a divergence on the stated selected YES sides.

**Model review 2 — proposed tier: Material.**

The terms do not establish equivalent selected outcomes: Kalshi's YES test is explicitly more than four weeks, while the Polymarket title specifies six straight weeks and its cited rules describe a count-based resolution without supplying the selected bracket or its payout mapping. A five-week streak therefore creates a plausible mismatch (Kalshi YES, Polymarket YES not satisfied). The Polymarket no-debut/not-released fallback adds another resolution path. The supplied outcome_verification is unverified on operator, strike, timing, and side mapping; pair_findings independently flags missing terms and unverified ordinary-outcome checks. These uncertainties warrant Material rather than Equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album's first Billboard 200 #1 streak lasts exactly five consecutive weeks. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first uninterrupted #1 streak lasts exactly five consecutive weeks, then ends. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album does not debut at #1, but later reaches #1 for more than four consecutive weeks. rare_probability is not set (TODO: team decision).

### Polymarket 575514 — Will 'The Life of a Showgirl' be #1 for 7 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected Kalshi YES condition is explicitly more than 4 consecutive weeks, while the Polymarket title targets 7 straight weeks and its supplied rules do not specify the YES threshold or bracket boundaries. A 5- or 6-week first streak therefore creates a plausible ordinary-course mismatch: Kalshi YES can pay while the Polymarket selected YES does not. This is material rather than equivalent. The independent pair checks also flag the comparison as unverified, and the supplied pair finding rates the verification gap Material.

**Model review 2 — proposed tier: Material.**

Material: Kalshi expressly resolves YES only for more than four consecutive weeks and limits its market to the first streak. Polymarket’s supplied rules describe counting consecutive weeks and an official Billboard source, but do not state the selected 7-week threshold in those rules; its fallback also resolves to the lowest bracket under the stated non-debut/non-release condition. The supplied outcome_verification check leaves Poly’s operator and strike unverified, and pair_findings independently flags missing terms and unverifiable ordinary outcomes as Material. The first-streak condition is recorded separately; no divergence is asserted for it because the supplied Polymarket rules do not establish how a later streak would be treated.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts 5 or 6 consecutive weeks: it exceeds Kalshi's stated 4-week threshold but falls short of the Polymarket market title's 7-week target. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album debuts at #1 and its first consecutive #1 streak lasts 5 or 6 weeks. This satisfies Kalshi’s explicit more-than-4-weeks test but not the 7-straight-weeks selection stated in the Polymarket market title. A divergence in the normal course of the event.

### Polymarket 575515 — Will 'The Life of a Showgirl' be #1 for 8 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575516 — Will 'The Life of a Showgirl' be #1 for 9 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575517 — Will 'The Life of a Showgirl' be #1 for 10 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575518 — Will 'The Life of a Showgirl' be #1 for 11 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575519 — Will 'The Life of a Showgirl' be #1 for 12 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575520 — Will 'The Life of a Showgirl' be #1 for 13 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575521 — Will 'The Life of a Showgirl' be #1 for 14 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575522 — Will 'The Life of a Showgirl' be #1 for 15 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575523 — Will 'The Life of a Showgirl' be #1 for 16 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575524 — Will 'The Life of a Showgirl' be #1 for 17 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575525 — Will 'The Life of a Showgirl' be #1 for 18 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575526 — Will 'The Life of a Showgirl' be #1 for 19 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575527 — Will 'The Life of a Showgirl' be #1 for 20 or more straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The Kalshi YES condition is explicit: more than four consecutive weeks, and only the first streak counts. The supplied Polymarket rules establish a consecutive-week count and an official chart source, but do not state the selected YES contract's threshold or bucket, nor how its stated lowest-bracket fallback maps to the selected contract's payout. Thus the selected-side outcomes cannot be compared reliably, and a concrete non-$1 hedge payout cannot be established from these rules alone. This is a material terms gap, consistent with the supplied pair finding that terms are missing and ordinary-outcome verification is unverified. The early close language is trading metadata, not a settlement cutoff.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.


## 69. KXTOPALBUMRECORDTLOASG-TLOASG-7

**Kalshi market:** How many straight weeks will The Life of a Showgirl be #1?

**Your initial decision:** rejected.

**Your initial reason:** Requires multiple contracts to match outcome

### Polymarket 575507 — Will 'The Life of a Showgirl' be #1 for 0 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not complementary: Kalshi YES requires a first streak longer than seven weeks, while Polymarket YES is the zero-weeks outcome. Thus ordinary outcomes can make both selected sides lose or both win, so the YES/NO hedge can pay $0 or $2 rather than $1. The Polymarket zero-outcome fallback is also explicit. Independent pair checks are not conclusive: outcome_verification marks the operator, strike, bucket, timing, and side mapping unverified, and pair_findings flags missing Kalshi terms and unverified ordinary-outcome checks. This warrants Material rather than Equivalent; the accepted boundary-tie policy does not account for these divergences.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are materially different: Kalshi requires the first streak to exceed 7 consecutive weeks, while Polymarket's selected outcome is 0 weeks and explicitly includes a no-debut/no-release fallback. Thus ordinary outcomes can make the selected YES sides disagree, so a YES/NO hedge can fail to pay exactly $1. The supplied outcome_verification labels the relationship identical, but its operator, strike, timing, and side-mapping checks are unverified; pair_findings independently assigns Material for missing terms and unverified ordinary-outcome checks. The comparison above relies on the market rules, not those unverified checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has zero consecutive weeks at #1 on the Billboard 200. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The first streak exceeds 7 consecutive weeks at #1. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The album does not debut at #1 or is not released by December 31, 2025, 11:59 PM ET, invoking Polymarket's stated lowest-bracket fallback. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The album does not debut as #1 (or is not released) by the Polymarket cutoff, so its result is 0 consecutive weeks. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first #1 streak lasts more than 7 consecutive weeks. A divergence in the normal course of the event.

### Polymarket 575508 — Will 'The Life of a Showgirl' be #1 for 1 straight week?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The stated Kalshi YES condition is strictly more than seven consecutive weeks, whereas the Polymarket title refers to one straight week. A run of one through seven weeks can therefore produce different selected-side outcomes, creating a material hedge mismatch. The supplied Polymarket rules do not identify the selected YES bracket, and the independent outcome_verification also leaves the Polymarket operator and strike unverified; pair_findings separately flags terms_missing and outcome_verification as Material. The Polymarket non-debut/non-release fallback is recorded above; it is not a divergence because both selected YES sides resolve NO in that scenario.

**Model review 2 — proposed tier: Material.**

Material: the Kalshi YES condition is expressly more than 7 consecutive weeks, while the Polymarket rules only say resolution depends on the consecutive-week count and do not provide the selected YES bracket or its payout terms. Thus the pair is not established as equivalent, and an ordinary 1–7-week streak can separate the apparent selected outcomes. The independent outcome_verification check is unverified for the operator, strike, timing, and side mapping, and pair_findings separately flags missing Kalshi terms and unverified ordinary-outcome checks as Material. Kalshi also specifies the first streak; that condition is not stated in the Polymarket text.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album has a first #1 streak of between one and seven consecutive weekly Billboard 200 chart publications, inclusive. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album's first streak lasts from 1 through 7 consecutive weeks at #1. The Kalshi threshold is not reached; the selected Polymarket title suggests a one-week YES outcome, although the supplied Polymarket rules do not specify its winning bracket. A divergence in the normal course of the event.

### Polymarket 575509 — Will 'The Life of a Showgirl' be #1 for 2 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575510 — Will 'The Life of a Showgirl' be #1 for 3 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The Kalshi Yes condition is explicitly more than seven consecutive weeks and is limited to the first streak. The Polymarket description uses the number of consecutive weeks, but the supplied rule passages do not specify the selected Yes threshold or its payout mapping; its market title indicates a three-week condition. This leaves a material threshold and rule-verification mismatch, so the two selected Yes outcomes cannot be confirmed as complements. The Polymarket fallback to the lowest bracket is stated, but the passages do not establish how that bracket maps to a particular selected-side payout.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes do not have the same threshold: Kalshi requires more than 7 consecutive weeks and limits the test to the first streak, while Polymarket’s title specifies 3 straight weeks and its rules count consecutive weekly chart publications. For example, a first run of exactly 4 weeks makes Kalshi YES lose and Polymarket YES win, so the same-direction YES/NO hedge returns $0 rather than $1. The outcome-verification record labels the relationship identical, but its operator, strike, timing, and side-mapping checks are unverified; that label does not resolve the substantive threshold difference. The stated Polymarket no-debut/unreleased fallback is not itself a divergence: it puts the album at 0 weeks, so both YES contracts lose and the hedge pays $1.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album holds the Billboard 200 #1 position for three consecutive weeks, but no more than seven consecutive weeks in its first streak. This is a divergence under the three-week condition indicated by the Polymarket market title and the Kalshi rule's explicit more-than-seven-week threshold. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album debuts at #1 and its first uninterrupted #1 run lasts exactly 4 consecutive weekly Billboard 200 chart publications, then ends. A divergence in the normal course of the event.

### Polymarket 575511 — Will 'The Life of a Showgirl' be #1 for 4 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The rules are not equivalent: Kalshi's stated YES condition is more than 7 consecutive weeks and applies to the first streak, while Polymarket's supplied description does not specify its selected YES threshold or bracket and includes a lowest-bracket fallback. Thus the selected YES outcomes can align in ordinary or fallback situations, leaving the YES/NO hedge short of an exact $1 payout. This is consistent with the provided pair findings marking terms and outcome verification as Material; the verifier itself reports the comparison as unverified.

**Model review 2 — proposed tier: Material.**

Material: the Kalshi rule explicitly requires the first streak to exceed 7 consecutive weeks, while the Polymarket description specifies a count of consecutive weeks but the supplied rules do not establish its brackets or exact YES threshold. Thus the apparent 4-week-versus-more-than-7-week mismatch cannot be fully verified from the Polymarket rule passages. The pair's supplied findings also identify missing Kalshi product terms and unverified ordinary-outcome checks as Material; the stated identical relationship is not sufficient to establish payout equivalence.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different aggregation.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Material):** The album does not debut at #1. The judge reported a divergence whose stated payouts do not differ.
- **divergence_exceptional (Material):** The album is not released by December 31, 2025, 11:59 PM ET. The judge reported a divergence whose stated payouts do not differ.
- **divergence_normal_course (Material):** The first streak reaches more than 7 consecutive weeks at #1. The judge reported a divergence whose stated payouts do not differ.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for exactly 4 consecutive weekly Billboard 200 publications and then the streak ends. This is a divergence if the Polymarket YES side corresponds to the market-title condition of 4 straight weeks; the supplied Polymarket rule passages do not state its exact bracket threshold. A divergence in the normal course of the event.
- **judge_disagreement (Material):** The two judge runs reached different tiers (Material, Blocking).

### Polymarket 575512 — Will 'The Life of a Showgirl' be #1 for 5 straight weeks?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The Kalshi rule clearly requires more than seven consecutive weeks, while the supplied Polymarket resolution rules describe a consecutive-week count but do not specify the selected YES bracket or its cutoff. The markets therefore cannot be verified as equivalent from these documents. The Polymarket lowest-bracket contingency is stated, but its payout for the selected YES side cannot be established without the bracket definition. Kalshi’s first-streak condition is also an additional payout-relevant restriction.

**Model review 2 — proposed tier: Material.**

The Kalshi rule explicitly requires more than 7 consecutive weeks, while the Polymarket title identifies a 5-week outcome and its supplied description does not state the selected bracket's exact payout terms. On the apparent threshold mapping, outcomes with 5 through 7 consecutive weeks make the selected YES sides differ, so the proposed same-direction hedge does not reliably return exactly $1. The missing Polymarket bracket details also prevent treating the pair as verified equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different evidence_standard.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The album holds the #1 spot for 5 through 7 consecutive weekly Billboard 200 publications. The Polymarket market title identifies a five-week YES proposition, but its cited resolution rules do not state the selected bracket threshold. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The album reaches exactly 5, 6, or 7 consecutive weeks at #1. The Polymarket market title specifies 5 straight weeks, while Kalshi requires more than 7 consecutive weeks. A divergence in the normal course of the event.

### Polymarket 575513 — Will 'The Life of a Showgirl' be #1 for 6 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575514 — Will 'The Life of a Showgirl' be #1 for 7 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575515 — Will 'The Life of a Showgirl' be #1 for 8 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575516 — Will 'The Life of a Showgirl' be #1 for 9 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575517 — Will 'The Life of a Showgirl' be #1 for 10 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575518 — Will 'The Life of a Showgirl' be #1 for 11 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575519 — Will 'The Life of a Showgirl' be #1 for 12 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575520 — Will 'The Life of a Showgirl' be #1 for 13 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575521 — Will 'The Life of a Showgirl' be #1 for 14 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575522 — Will 'The Life of a Showgirl' be #1 for 15 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575523 — Will 'The Life of a Showgirl' be #1 for 16 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575524 — Will 'The Life of a Showgirl' be #1 for 17 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575525 — Will 'The Life of a Showgirl' be #1 for 18 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575526 — Will 'The Life of a Showgirl' be #1 for 19 straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.

### Polymarket 575527 — Will 'The Life of a Showgirl' be #1 for 20 or more straight weeks?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Blocking.**

The Kalshi YES condition is explicitly more than seven consecutive weeks and explicitly limited to the first streak. The Polymarket rules say the market resolves according to the number of consecutive weeks, but the supplied text does not establish the selected YES threshold or bracket. Its lowest-bracket fallback also does not establish the selected YES-side payout. Thus the apparent pair cannot be verified as complementary from these terms, and a concrete non-$1 payout divergence cannot be stated without assuming missing Polymarket terms. The independent outcome-verification evidence likewise leaves the Polymarket operator, strike, and side mapping unverified; the pair findings separately note missing frozen Kalshi terms and unverified ordinary-outcome checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Billboard is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.


## 70. KXOSCARINTLFILM-25-TSOTSF

**Kalshi market:** Will The Seed of the Sacred Fig win Best International Feature Film at the Oscars?

**Your initial decision:** capped.

**Your initial reason:** Tie or delays could lead to different outcome on Polymarket

### Polymarket 524205 — Will "The Seed of the Sacred Fig" win Best International Feature Film at the 2025 Oscars?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The ordinary award outcome appears aligned, but the Polymarket rules explicitly provide an alphabetical nominee fallback if no winner is declared by the stated deadline. The supplied Kalshi rule has no corresponding fallback, leaving meaningful settlement divergence in that contingency. The supplied verification record also reports terms missing and an unverified side mapping; those checks do not establish equivalence.

**Model review 2 — proposed tier: Material.**

The ordinary award outcome is substantially aligned: both contracts concern the same film winning the same Academy Award. The Polymarket rules add an alphabetical-order resolution if no winner is declared by the stated deadline or if there is a tie, while the Kalshi excerpt gives no corresponding fallback or tie rule. In the exceptional no-winner-by-deadline case, if this film is first alphabetically, Polymarket YES can resolve YES while Kalshi YES does not satisfy its stated win condition. This is a material contingency difference. Independently, the supplied outcome_verification reports matching timing but unverified side mapping; pair_findings flags missing frozen Kalshi terms and material verification uncertainty.

**Checks and policy findings:**

- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** No winner is declared by the Polymarket deadline, and The Seed of the Sacred Fig is the nominated film that comes first alphabetically. Kalshi's supplied rule conditions YES on the film having won, while Polymarket's fallback selects that film. rare_probability is not set (TODO: team decision).
- **divergence_exceptional (Material):** No winner is declared by June 30, 2025, 11:59 PM ET, and The Seed of the Sacred Fig is the nominated film that comes first alphabetically. The Kalshi YES condition that the film has won the award is not met, while the Polymarket alphabetical fallback favors this film. rare_probability is not set (TODO: team decision).


## 71. KXOSCARNOMBCASTING-26-ROB

**Kalshi market:** 2026 Achievement in Casting Oscar nominations?

**Your initial decision:** capped.

**Your initial reason:** The Kalshi YES condition is that Robin D. Cook is nominated, while the Polymarket rule resolves YES on Frankenstein being nominated

### Polymarket 615024 — Will Robin D. Cook (Frankenstein) be nominated for Achievement in Casting at the 98th Academy Awards?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The nominal outcomes are related, but not equivalent: Kalshi tests whether Robin D. Cook is nominated, while Polymarket tests whether Frankenstein is nominated. Either can be true without the other, creating ordinary-course outcomes where the same-direction YES/NO hedge pays 0 or 2 rather than exactly 1. The pair verifier labels the relationship identical, but its side mapping is unverified; the independent pair findings also flag missing frozen Kalshi terms and an ordinary-outcome verification issue as Material. Those unresolved checks reinforce a Material tier.

**Model review 2 — proposed tier: Material.**

The rules are not equivalent despite the supplied outcome_verification relationship being labeled “identical”: Kalshi tests whether Robin D. Cook is officially credited as a nominee, while Polymarket’s resolution text tests whether the listed movie is nominated. A movie nomination can occur without Robin D. Cook being officially credited, producing a one-sided payout in an ordinary outcome. The independent pair_findings also flag Material concerns: referenced Kalshi terms could not be frozen, and ordinary-outcome verification was not complete; the side mapping was unverified. The stated boundary-only tie policy does not cover this person-versus-film difference.

**Checks and policy findings:**

- **unread_clause (Material):** A payout-relevant sentence is not quoted by any extracted field.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Frankenstein is nominated for Achievement in Casting, but Robin D. Cook is not officially credited as a nominee. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Robin D. Cook is officially credited as a nominee for Achievement in Casting for a film other than Frankenstein, while Frankenstein is not nominated. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The listed movie Frankenstein is nominated for Achievement in Casting, but Robin D. Cook is not officially credited as a nominee. Kalshi’s individual-person condition is not met, while Polymarket’s listed-movie condition is met. A divergence in the normal course of the event.


## 72. KXVOTEPERCENTCUOMO-25NOV04-27

**Kalshi market:** Will Andrew Cuomo receive between 25% and 29.99% of the popular vote in New York City?

**Your initial decision:** match.

**Your initial reason:** No written reason saved.

### Polymarket 589093 — Will Andrew Cuomo get between 25% and 30% of the vote in 2025 NYC mayoral election?

**Final reviewer decision:** hold (final tier: Material).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes are not demonstrably equivalent. Kalshi's bucket is stated as 25% to 29.99%, while Polymarket's title describes 25% to 30%, and Polymarket specifies that an exact boundary between brackets goes to the higher range. More importantly, the recount rules can produce a definite settlement divergence: Kalshi uses a changed certified percentage before expiration, but Polymarket says a recount initiated after certification does not affect resolution. Kalshi also explicitly resolves NO for cancellation, postponement beyond expiration, or missing certified results by expiration, while the supplied Polymarket terms do not specify those contingencies. The independent outcome_verification record does not establish equivalence: its operator, strike, bucket, units, and side-mapping checks are unverified, and pair_findings separately flags missing terms and unverified ordinary-outcome checks as Material.

**Model review 2 — proposed tier: Blocking.**

The supplied evidence does not establish that the selected Polymarket bracket has the same bounds as Kalshi's 25%–29.99% bucket: the Polymarket rules describe a higher-bracket tie rule but do not specify this market's bracket boundaries. The outcome verifier likewise leaves the operator, bucket, strike, and side mapping unverified, and pair_findings separately reports missing frozen terms and a Material verification concern. No payout-proven divergence can be stated from the supplied rules: in particular, Kalshi expressly resolves certain no-result contingencies to No, while Polymarket gives no corresponding contingency payout, so its payout in that situation is undetermined. The accepted boundary-only tie policy does not cure the missing bracket terms.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Board of Elections in the City of New York, New York City Board of Elections is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_exceptional (Material):** An initial certified result puts Cuomo in the 25% to 29.99% range, then a recount initiated after certification changes the certified percentage to outside that range before Kalshi expiration. Kalshi uses the most recent certified percentage before expiration; Polymarket's resolution is unaffected by a recount initiated after certification. rare_probability is not set (TODO: team decision).


## 73. KXVOTEPERCENTPIRATES-25OCT04

**Kalshi market:** Will Czech Pirate Party receive between 10% and 100% of the popular vote in Czech Republic?

**Your initial decision:** capped.

**Your initial reason:** Kalshi resolves No if the election is postponed beyond its expiration, while Polymarket allows voting to occur through August 31, 2026

### Polymarket 580918 — Pirates wins 10% or more of vote in Czech election?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The ordinary threshold outcomes appear aligned across the valid 0–100% vote-share range, but the rules do not specify matching resolution deadlines. Kalshi explicitly resolves No if the election is postponed beyond its market expiration, while Polymarket resolves No only if voting has not occurred by August 31, 2026. Thus, an election held after Kalshi expiration but by Polymarket’s stated cutoff can produce opposite selected-side payouts if Pirates reaches 10%. The absence of a stated UTC time for Polymarket’s calendar-date cutoff does not support inventing one.

**Model review 2 — proposed tier: Minor.**

The clearest divergence is at exactly 10%: Polymarket explicitly includes that value, while Kalshi specifies a 10%-to-100% range without stating whether its lower bound is inclusive. Treating “between” as excluding the lower boundary, Kalshi YES pays 0 while Polymarket YES pays 1; this is a narrow boundary-only mismatch, so the proposed tier is Minor. Kalshi also specifies how it handles cancellation, postponement, missing certification, and pre-expiration recounts, while Polymarket states a separate no-vote-by date; these terms are captured in the fields above and do not by themselves establish a further divergence with determinate payouts.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether ABC News, Bloomberg News, CBS News, CNN, Czech Republic’s government, Czech electoral authority, Federal Election Commission, NBC News, NPR, New York Times, Politico, Reuters, Secretary of State of <geography>, The Wall Street Journal, official government website of <geography> is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_exceptional (Material):** The election is postponed beyond Kalshi’s market expiration, but voting occurs by August 31, 2026; Pirates receives at least 10% of all valid votes. rare_probability is not set (TODO: team decision).
- **divergence_edge (Material):** The official valid-vote percentage is exactly 10%. Kalshi's “10% to 100%” wording does not state endpoint inclusivity; under the strict-lower-bound reading of “between,” Kalshi YES loses, while Polymarket's “10% or more” includes the value. rare_probability is not set (TODO: team decision).


## 74. KXRTSMURFS-30

**Kalshi market:** Smurfs Rotten Tomatoes score?

**Your initial decision:** rejected.

**Your initial reason:** Multiple contracts required to match

### Polymarket 551891 — Will "Smurfs" Rotten Tomatoes score be less than 30?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

Blocking: the supplied outcome_verification reports a timing failure because Kalshi observes on July 21 while Polymarket observes on July 18, and it marks the Polymarket operator, strike, and side mapping unverified. The pair_findings independently classify outcome verification as Blocking and note missing Kalshi terms. The supplied Polymarket description does not state the selected YES outcome or its threshold, so this is not a safely verifiable hedge despite the market title suggesting a less-than-30 comparison. The timestamp mismatch can also produce different outcomes if the score crosses the apparent 30-point boundary between observations.

**Model review 2 — proposed tier: Blocking.**

The observation times differ by three days, and the supplied Polymarket rules passage does not establish the selected YES threshold, so the two payout functions cannot be verified as complements. The market title suggests a less-than-30 proposition, but that condition is not present in the cited Polymarket evidence passages; a hedge should not be treated as equivalent on that basis. Outcome verification is therefore unverified for the Polymarket operator/strike and fails on timing; independently, pair findings include a material missing-terms concern and a blocking outcome-verification concern.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Assuming the Polymarket title's less-than-30 condition governs its YES side, the score is below 30 at the Polymarket observation on July 18, 2025 at 10:00 AM ET, then rises above 30 by the Kalshi observation on July 21, 2025 at 10:00 AM ET. The selected YES-side payouts differ; the corresponding same-direction hedge (Kalshi YES and Polymarket NO) totals $2. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Assuming the Polymarket title's less-than-30 condition governs its YES side, the score is at least 30 at the Polymarket observation on July 18, 2025 at 10:00 AM ET, then falls to 30 or below by the Kalshi observation on July 21, 2025 at 10:00 AM ET. The selected YES-side payouts differ; the corresponding same-direction hedge (Kalshi YES and Polymarket NO) totals $0. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Tomatometer score is above 30 at both observation times. Kalshi YES is determined by the cited above-30 rule; the supplied Polymarket rules passage does not state the selected YES threshold, so its payout cannot be determined from those passages. A divergence in the normal course of the event.

### Polymarket 551892 — Will "Smurfs" Rotten Tomatoes score be between 30–39?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The stated observation times differ by three days, and the Polymarket rules supplied here do not specify its bracket boundaries in a cited rules passage. Thus the selected YES outcomes are not demonstrated to be complements, and a Rotten Tomatoes score change between the two readings can make the hedge pay something other than $1. The supplied outcome_verification independently reports a timing failure and unverified Polymarket operator/strike evidence; pair_findings independently labels outcome verification Blocking and missing Kalshi terms Material. The exact-bracket rule is recorded above; the illustrative subtitle clause does not alter payout.

**Model review 2 — proposed tier: Blocking.**

The observation cutoffs differ by three days: Kalshi tests whether the score is above 30 on July 21, while Polymarket tests the 30–39 bracket on July 18. Ordinary score movement across those dates can make the selected YES outcomes differ, so holding YES on one venue and NO on the other need not return exactly $1. The supplied outcome_verification independently fails on timing, and pair_findings independently labels outcome_verification Blocking; the terms-missing finding is Material. The timing and ordinary-outcome mismatch make the same-direction pair Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **extraction_disagreement (Material):** Only one reading found structure stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The Rotten Tomatoes All Critics score is 35% at the Polymarket observation on July 18, then falls to 29% by the Kalshi observation on July 21. Under the Polymarket market title’s 30–39 bracket, its YES pays; Kalshi YES, which requires above 30, does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The July 18 score is 35, but the score is 30 at Kalshi's July 21 observation. Polymarket YES falls in the 30–39 bracket; Kalshi's strict above-30 test is false. A divergence in the normal course of the event.
- **divergence_edge (Material):** The score is exactly 30 at both observation times. Kalshi's strict above-30 test is false, while the Polymarket 30–39 bracket includes 30. rare_probability is not set (TODO: team decision).

### Polymarket 551893 — Will "Smurfs" Rotten Tomatoes score be between 40–49?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The YES outcomes are not equivalent: Kalshi uses a strict score-above-30 test at July 21, while Polymarket uses a 40–49 bracket at July 18. For example, a score of 35 at both observations makes Kalshi YES and Polymarket NO, so holding Kalshi YES with Polymarket NO would pay 2 rather than 1. The distinct cutoffs and tests are supported by ak1, ak3, ap1, and ap2.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi tests whether the score is above 30 on July 21, while Polymarket tests a 40–49 bracket on July 18. In an ordinary situation where the score is 35 at both observations, Kalshi YES pays 1 and Polymarket YES pays 0, so the proposed YES/NO hedge pays 2 in total. Conversely, a score of 45 on July 18 and exactly 30 on July 21 makes both selected YES contracts pay 0, so the hedge pays 0. The dates, operators, and outcome tests therefore create material ordinary-course divergence. The supplied verification record independently reports a timing failure and proposed ordinary outcomes that differ; it also records missing terms for Kalshi.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The Tomatometer score is 35 at both the July 18, 2025 10:00 AM ET Polymarket observation and the July 21, 2025 10:00 AM ET Kalshi observation. This is outside Polymarket’s 40–49 bracket but above Kalshi’s strict 30 threshold. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The All Critics score is 35 at the July 18, 2025 observation and remains 35 at the July 21, 2025 observation. Kalshi YES wins because 35 is above 30; Polymarket YES loses because 35 is outside the 40–49 bracket. A divergence in the normal course of the event.
- **divergence_edge (Material):** The score is 45 at the July 18, 2025 observation and exactly 30 at the July 21, 2025 observation. Polymarket YES wins in the 40–49 bracket, while Kalshi YES loses because its rule requires a score strictly above 30. rare_probability is not set (TODO: team decision).

### Polymarket 551894 — Will "Smurfs" Rotten Tomatoes score be between 50–59?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The observation times differ by three days, and the Kalshi rule explicitly tests >30 while the supplied Polymarket passages do not substantiate the selected 50–59 bracket or its bounds. An ordinary score of 40 at both observation times would therefore make Kalshi YES and Polymarket NO under the market titles, so the same-direction YES/NO hedge would not total $1. This is consistent with the independent outcome-verification timing failure and the pair finding that outcome verification is Blocking; the missing frozen Kalshi terms also support caution. The Polymarket missing bracket evidence prevents treating the pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

The same-direction hedge is not a complementary-outcome hedge: Kalshi Yes is a threshold above 30, while Polymarket Yes is the 50–59 bucket, and the stated observation moments are three days apart. For example, scores in the 31–49 range at both observations make both selected Yes outcomes differ in the way that causes the held Kalshi Yes and Polymarket No legs to pay 2 total; a score in the Polymarket bucket at the earlier observation followed by 30 or lower at the Kalshi observation can make both held legs pay 0. The independent outcome_verification also reports a timing fail and unverified operator, strike, bucket, units, and side mapping; pair_findings separately flags missing Kalshi terms as Material and outcome verification as Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The Tomatometer score is 40 at both observation times: this is above Kalshi's 30 threshold, but outside the 50–59 range stated in the Polymarket market title. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Tomatometer score is in the 31–49 range at both the July 18 Polymarket observation and the July 21 Kalshi observation. Kalshi Yes is true, while the Polymarket 50–59 Yes outcome is false, so the held Kalshi Yes and Polymarket No legs pay 2 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The score is in the 50–59 Polymarket bracket on July 18, then is 30 or lower at the July 21 Kalshi observation. The selected Polymarket Yes pays, while Kalshi Yes does not, so the held Kalshi Yes and Polymarket No legs pay 0 in total. A divergence in the normal course of the event.

### Polymarket 551895 — Will "Smurfs" Rotten Tomatoes score be between 60–69?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The stated observation times differ by three days, and the Polymarket rules supplied here do not specify its bracket boundaries in a cited rules passage. Thus the selected YES outcomes are not demonstrated to be complements, and a Rotten Tomatoes score change between the two readings can make the hedge pay something other than $1. The supplied outcome_verification independently reports a timing failure and unverified Polymarket operator/strike evidence; pair_findings independently labels outcome verification Blocking and missing Kalshi terms Material. The exact-bracket rule is recorded above; the illustrative subtitle clause does not alter payout.

**Model review 2 — proposed tier: Blocking.**

The observation cutoffs differ by three days: Kalshi tests whether the score is above 30 on July 21, while Polymarket tests the 30–39 bracket on July 18. Ordinary score movement across those dates can make the selected YES outcomes differ, so holding YES on one venue and NO on the other need not return exactly $1. The supplied outcome_verification independently fails on timing, and pair_findings independently labels outcome_verification Blocking; the terms-missing finding is Material. The timing and ordinary-outcome mismatch make the same-direction pair Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **extraction_disagreement (Material):** Only one reading found structure stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The Rotten Tomatoes All Critics score is 35% at the Polymarket observation on July 18, then falls to 29% by the Kalshi observation on July 21. Under the Polymarket market title’s 30–39 bracket, its YES pays; Kalshi YES, which requires above 30, does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The July 18 score is 35, but the score is 30 at Kalshi's July 21 observation. Polymarket YES falls in the 30–39 bracket; Kalshi's strict above-30 test is false. A divergence in the normal course of the event.
- **divergence_edge (Material):** The score is exactly 30 at both observation times. Kalshi's strict above-30 test is false, while the Polymarket 30–39 bracket includes 30. rare_probability is not set (TODO: team decision).

### Polymarket 551896 — Will "Smurfs" Rotten Tomatoes score be 70 or higher?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The stated observation times differ by three days, and the Polymarket rules supplied here do not specify its bracket boundaries in a cited rules passage. Thus the selected YES outcomes are not demonstrated to be complements, and a Rotten Tomatoes score change between the two readings can make the hedge pay something other than $1. The supplied outcome_verification independently reports a timing failure and unverified Polymarket operator/strike evidence; pair_findings independently labels outcome verification Blocking and missing Kalshi terms Material. The exact-bracket rule is recorded above; the illustrative subtitle clause does not alter payout.

**Model review 2 — proposed tier: Blocking.**

The observation cutoffs differ by three days: Kalshi tests whether the score is above 30 on July 21, while Polymarket tests the 30–39 bracket on July 18. Ordinary score movement across those dates can make the selected YES outcomes differ, so holding YES on one venue and NO on the other need not return exactly $1. The supplied outcome_verification independently fails on timing, and pair_findings independently labels outcome_verification Blocking; the terms-missing finding is Material. The timing and ordinary-outcome mismatch make the same-direction pair Blocking.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **extraction_disagreement (Material):** Only one reading found structure stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The Rotten Tomatoes All Critics score is 35% at the Polymarket observation on July 18, then falls to 29% by the Kalshi observation on July 21. Under the Polymarket market title’s 30–39 bracket, its YES pays; Kalshi YES, which requires above 30, does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The July 18 score is 35, but the score is 30 at Kalshi's July 21 observation. Polymarket YES falls in the 30–39 bracket; Kalshi's strict above-30 test is false. A divergence in the normal course of the event.
- **divergence_edge (Material):** The score is exactly 30 at both observation times. Kalshi's strict above-30 test is false, while the Polymarket 30–39 bracket includes 30. rare_probability is not set (TODO: team decision).


## 75. KXRTSUPERMAN-80

**Kalshi market:** Superman Rotten Tomatoes score?

**Your initial decision:** rejected.

**Your initial reason:** Multiple contracts required

### Polymarket 551885 — Will "Superman" Rotten Tomatoes score be less than 60?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The proposed same-direction hedge is not outcome-equivalent: Kalshi tests for a score above 80 at the July 14 observation, while the Polymarket title specifies a less-than-60 outcome at the earlier July 11 observation. Those different thresholds can make the selected YES sides agree or disagree in ordinary score outcomes, so holding YES on one venue and NO on the other does not reliably return $1. The observation times also differ. The supplied Polymarket resolution text does not independently state the less-than-60 threshold, so that part of the comparison is not fully supported by its cited rule passages.

**Model review 2 — proposed tier: Blocking.**

The same-direction hedge is not equivalent: Kalshi tests whether the score is above 80 on July 14, while Polymarket tests whether the All Critics score is below 60 on July 11. For example, a score above 80 at both observations makes both selected YES contracts pay, so YES on Kalshi plus NO on Polymarket pays $2; a score below 60 on July 11 followed by a score at or below 80 on July 14 makes neither selected YES contract pay, so the hedge pays $0. The supplied outcome_verification independently reports a timing failure and unverified operator, strike, units, and side mapping; pair_findings also marks outcome verification Blocking and missing terms Material. Its relationship label of “identical” does not resolve those documented mismatches.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** Both observations show a Tomatometer score of 85: the score is above 80 at Kalshi’s July 14 observation and is not less than 60 at Polymarket’s July 11 observation. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Both observations show a Tomatometer score of 55: it is not above 80 at Kalshi’s July 14 observation and is less than 60 at Polymarket’s July 11 observation. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Rotten Tomatoes score is 85 on July 11, 2025 at 10:00 AM ET and remains 85 on July 14, 2025 at 10:00 AM ET. Polymarket YES (less than 60) loses, while Kalshi YES (above 80) wins. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The score is 55 on July 11, 2025 at 10:00 AM ET and rises to 75 on July 14, 2025 at 10:00 AM ET. Polymarket YES (less than 60) wins, while Kalshi YES (above 80) loses. A divergence in the normal course of the event.

### Polymarket 551886 — Will "Superman" Rotten Tomatoes score be between 60–69?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes do not describe equivalent events: Kalshi tests whether the score is above 80 on July 14, while Polymarket tests whether the score is in the 60–69 bracket on July 11. Even if the score is unchanged between the two observations, scores in either market’s winning range create a mismatch between selected-side payouts, so the proposed YES/NO hedge can pay 0 or 2 rather than 1. The supplied outcome verification also reports a timing failure and does not verify the Polymarket operator or strike; those checks reinforce that equivalence has not been established. The data-unavailable clause names repeated checks but does not specify a payout or a final deadline.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not complements: Kalshi tests a score above 80 at July 14, while Polymarket tests a 60–69 bracket at July 11 and specifies the All Critics metric. The three-day observation mismatch alone permits an ordinary score change to make both YES contracts pay the same, so a YES/NO hedge does not reliably total $1. The supplied outcome_verification independently reports a timing failure and unverified operator and strike/bucket checks; pair_findings independently marks outcome verification Blocking and missing Kalshi terms Material. These findings support Blocking rather than treating the pair as equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different bucket.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The Tomatometer score is 65% at both the July 11 Polymarket observation and the July 14 Kalshi observation. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Tomatometer score is 85% at both the July 11 Polymarket observation and the July 14 Kalshi observation. A divergence in the normal course of the event.
- **divergence_edge (Material):** The score is exactly 80% at the July 14 Kalshi observation and 65% at the July 11 Polymarket observation. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** Rotten Tomatoes reports a score of 65% on July 11, 2025 at 10:00 AM ET and a score of 70% on July 14, 2025 at 10:00 AM ET. A divergence in the normal course of the event.

### Polymarket 551887 — Will "Superman" Rotten Tomatoes score be between 70–74?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes test materially different things: Kalshi is a strict >80 threshold, while Polymarket is the 70–74 bracket. Their observation times also differ by three days. For the same-direction hedge (Kalshi YES plus Polymarket NO), an ordinary score in the 70–74 bracket makes both selected YES contracts pay 0, while a change in score between observation times can also make both pay 1. The supplied outcome_verification is not a successful independent validation: its operator, strike, bucket, units and side-mapping checks are unverified and its timing check fails. The pair_findings separately flags outcome verification as Blocking and missing terms as Material.

**Model review 2 — proposed tier: Blocking.**

The selected YES outcomes are not equivalent: Kalshi tests whether the score is above 80 on July 14, while Polymarket resolves on the July 11 score and its cited rules do not specify the selected bracket's bounds. The three-day observation mismatch permits ordinary score paths where one YES pays and the other does not, so the YES/NO hedge can return either $0 or $2 rather than exactly $1. The supplied outcome-verification record independently flags timing as failed and the pair findings flag the proposed ordinary outcomes as different.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The Tomatometer score is 72 at both observation times. Kalshi's >80 condition is false, but the Polymarket 70–74 bracket is true. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The score is 75 at the July 11 observation and rises to 81 by the July 14 observation. Polymarket's selected bracket is false, while Kalshi's >80 condition is true. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The July 11 reported score is in the selected 70–74 bracket, but by July 14 the score is 80 or lower. The selected YES outcomes differ: Polymarket YES pays and Kalshi YES does not. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The July 11 reported score is outside the selected 70–74 bracket, and the score is above 80 at Kalshi's July 14 observation. The selected YES outcomes differ: Kalshi YES pays and Polymarket YES does not. A divergence in the normal course of the event.

### Polymarket 551888 — Will "Superman" Rotten Tomatoes score be between 75–79?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

These are not equivalent outcomes: Kalshi tests whether the July 14 score is strictly above 80, while the Polymarket title describes a July 11 score in the 75–79 range. The observation times differ by three days, well beyond the accepted 60-second tolerance, and ordinary score changes can leave the two YES outcomes mismatched. The independent outcome_verification check fails on timing and records the Polymarket operator and strike as unverified; its relationship label of “identical” does not resolve those failures. The independent pair_findings also reports a Blocking outcome_verification issue because proposed ordinary outcomes differ, as well as a Material terms-missing issue.

**Model review 2 — proposed tier: Blocking.**

Blocking for the same-direction hedge: the YES conditions are not complements. A score in the 75–79 bracket makes Polymarket YES while Kalshi YES is false; a score above 80 can make Kalshi YES while Polymarket YES is false. The markets also observe at different moments—July 11 versus July 14, 2025—so the score may change between them. The independent outcome_verification reports a timing fail and does not pass; pair_findings separately identifies an outcome-verification Blocking issue and missing Kalshi terms as Material. These checks reinforce, but do not substitute for, the rule-based mismatches.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found bucket stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The All Critics score is 78 on July 11, 2025 at 10:00 AM ET, then 80 on July 14, 2025 at 10:00 AM ET. The Polymarket YES outcome is in its titled 75–79 range on July 11, while Kalshi’s strictly-above-80 condition is false on July 14. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The All Critics score is 80 on July 11, 2025 at 10:00 AM ET, then 81 on July 14, 2025 at 10:00 AM ET. The Polymarket YES outcome is outside its titled 75–79 range on July 11, while Kalshi’s strictly-above-80 condition is true on July 14. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The score is 77 at both observation times. Kalshi's strict above-80 condition is false, while the Polymarket 75–79 bracket condition is true; the same-direction YES/NO hedge pays 0 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The score is 81 at both observation times. Kalshi YES is true and Polymarket YES for the 75–79 bracket is false; the same-direction YES/NO hedge pays 2 in total. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The score is 74 on July 11, 2025 at 10:00 AM ET and 81 on July 14, 2025 at 10:00 AM ET. The different observations make Polymarket YES false and Kalshi YES true; the hedge pays 2 in total. A divergence in the normal course of the event.

### Polymarket 551889 — Will "Superman" Rotten Tomatoes score be between 80–89?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Blocking.**

The selected YES outcomes are not complements: Kalshi tests whether the score is above 80, while Polymarket tests whether it falls in the 80–89 bracket. For example, a score above 89 makes both YES contracts pay, so the YES/NO hedge pays $2; a score below 80 makes both YES contracts fail, so the hedge pays $0. The markets also observe the score three days apart, allowing ordinary score changes to create further divergence. The supplied outcome_verification flags the timing comparison as failed and the pair_findings identify a Blocking outcome-verification issue; those checks reinforce, but are independent of, the rule-based mismatch.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent: Kalshi uses a strict above-80 threshold at July 14, while Polymarket uses an 80–89 bucket at July 11. A score above 89 can make Kalshi YES and Polymarket NO; a score of 80 can produce the reverse. The observations are also three days apart, so the score may cross the relevant boundary between them. The supplied outcome_verification independently flags the timing mismatch and marks the comparison unpassed; pair_findings also reports a Material terms issue and a Blocking outcome-verification issue. Those checks support treating the pair as materially non-equivalent, notwithstanding the supplied boundary-only-tie policy, which does not cover these divergences.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The score is above 89 at both observation times—for example, 90 on July 11 and 90 on July 14. A divergence in the normal course of the event.
- **divergence_normal_course (Material):** The score is below 80 at both observation times—for example, 75 on July 11 and 75 on July 14. The judge reported a divergence whose stated payouts do not differ.
- **divergence_edge (Material):** The score is exactly 80 at both observation times. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The reported Tomatometer score is 90 or higher at both observation times. Kalshi's above-80 condition is YES, but the score is outside Polymarket's 80–89 bucket, so Polymarket is NO. A divergence in the normal course of the event.
- **divergence_edge (Material):** The score is exactly 80 at both observation times. Polymarket's 80–89 bucket includes the value, while Kalshi's strict above-80 threshold does not. rare_probability is not set (TODO: team decision).
- **divergence_normal_course (Blocking):** The score is 85 on July 11, 2025 at 10:00 AM ET and 80 on July 14, 2025 at 10:00 AM ET. Polymarket resolves YES at its earlier observation, while Kalshi resolves NO at its later observation. A divergence in the normal course of the event.

### Polymarket 551890 — Will "Superman" Rotten Tomatoes score be 90 or higher?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The pair is not established as equivalent: Kalshi explicitly tests for a score above 80 on July 14, while Polymarket observes an “All Critics” score on July 11 and the supplied rule passages do not state its strike. The distinct observation times alone permit ordinary outcome divergence if the score changes between them. Polymarket’s bracket rule is also stated, but the relevant brackets are not supplied. The independent outcome-verification record reports a timing failure and unverified Polymarket operator/strike; the pair findings also identify a material terms issue and a blocking outcome-verification issue. Those checks reinforce that the hedge is not verified, though the divergence examples below rely on the cited market rules.

**Model review 2 — proposed tier: Blocking.**

The markets use different observation dates, three days apart, and the supplied outcome-verification check independently flags the timing mismatch and reports that the proposed ordinary outcomes differ. Kalshi explicitly uses a strict >80 threshold; the Polymarket rules text supplied here identifies the score and observation time but does not state its threshold, so the threshold comparison cannot be verified from those rules. The supplied pair findings also flag missing Kalshi product terms and classify outcome verification as Blocking. These are not equivalent settlement terms; the stated 60-second time tolerance does not cover a three-day difference.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Rotten Tomatoes is the same authority as the other venue's source.
- **extraction_disagreement (Material):** Only one reading found fallbacks stated.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Blocking):** The proposed ordinary outcomes differ.
- **divergence_normal_course (Blocking):** The score is 85 at both stated observation times. This is above Kalshi’s 80 threshold, but below the Polymarket market title’s stated 90 threshold; the YES legs therefore differ. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The score is 95 on July 11 and falls to 80 by July 14. Polymarket YES is met at its earlier observation, while Kalshi’s strict “above 80” condition is not met at its later observation. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Rotten Tomatoes score is 85 at the Polymarket observation time on July 11 and remains 85 at the Kalshi observation time on July 14. Using the supplied Polymarket market title’s 90-or-higher criterion, the selected YES outcomes differ. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Rotten Tomatoes score is 90 at the Polymarket observation time on July 11 and falls to 80 by the Kalshi observation time on July 14. Using the supplied Polymarket market title’s 90-or-higher criterion, the selected YES outcomes differ. A divergence in the normal course of the event.


## 76. KXMCMETALGEARSOLIDDELTASNAKEEATER-69

**Kalshi market:** Metal Gear Solid Delta: Snake Eater Metacritic score?

**Your initial decision:** rejected.

**Your initial reason:** Multiple contracts required to match outcomes

### Polymarket 570082 — "Metal Gear Solid Delta: Snake Eater" Metascore <60

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The supplied Kalshi rule is a strict score-above-69 test, while the Polymarket title identifies a different score proposition (<60); the supplied Polymarket rule passages do not themselves verify that threshold. These propositions can produce opposite Yes results in ordinary score outcomes, so the same-direction YES/NO hedge can pay 0 or 2 rather than exactly 1. The observation times also differ substantially (10:00AM versus 11:59 PM ET), and Polymarket has an explicit no-release fallback with no corresponding Kalshi fallback in the supplied text. The independent outcome-verification checks are unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks; these uncertainties do not support treating the pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

The proposed same-direction hedge is not equivalent: the Kalshi rule explicitly tests >69, while the Polymarket title identifies a <60 market but the supplied rule passages do not establish its operator or strike. The two stated observation times also differ by 1 hour 59 minutes, beyond the accepted 60-second tolerance. Polymarket additionally has a no-release contingency resolving to the lowest bracket, while Kalshi states no corresponding fallback. These unresolved terms and the unverified Polymarket operator/strike are material to payout; this is consistent with the supplied outcome_verification and pair_findings checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 55 at the relevant observation: it is not above 69 for Kalshi, while it is below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 75 at the relevant observation: it is above 69 for Kalshi, while it is not below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by February 28, 2026. Polymarket resolves to the lowest bracket, while the supplied Kalshi rule gives no no-release resolution. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Metascore at the applicable observation is below 60, as described by the Polymarket market title. A divergence in the normal course of the event.

### Polymarket 570083 — "Metal Gear Solid Delta: Snake Eater" Metascore 60–69

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The supplied Kalshi rule is a strict score-above-69 test, while the Polymarket title identifies a different score proposition (<60); the supplied Polymarket rule passages do not themselves verify that threshold. These propositions can produce opposite Yes results in ordinary score outcomes, so the same-direction YES/NO hedge can pay 0 or 2 rather than exactly 1. The observation times also differ substantially (10:00AM versus 11:59 PM ET), and Polymarket has an explicit no-release fallback with no corresponding Kalshi fallback in the supplied text. The independent outcome-verification checks are unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks; these uncertainties do not support treating the pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

The proposed same-direction hedge is not equivalent: the Kalshi rule explicitly tests >69, while the Polymarket title identifies a <60 market but the supplied rule passages do not establish its operator or strike. The two stated observation times also differ by 1 hour 59 minutes, beyond the accepted 60-second tolerance. Polymarket additionally has a no-release contingency resolving to the lowest bracket, while Kalshi states no corresponding fallback. These unresolved terms and the unverified Polymarket operator/strike are material to payout; this is consistent with the supplied outcome_verification and pair_findings checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 55 at the relevant observation: it is not above 69 for Kalshi, while it is below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 75 at the relevant observation: it is above 69 for Kalshi, while it is not below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by February 28, 2026. Polymarket resolves to the lowest bracket, while the supplied Kalshi rule gives no no-release resolution. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Metascore at the applicable observation is below 60, as described by the Polymarket market title. A divergence in the normal course of the event.

### Polymarket 570084 — "Metal Gear Solid Delta: Snake Eater" Metascore 70–79

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The supplied Kalshi rule is a strict score-above-69 test, while the Polymarket title identifies a different score proposition (<60); the supplied Polymarket rule passages do not themselves verify that threshold. These propositions can produce opposite Yes results in ordinary score outcomes, so the same-direction YES/NO hedge can pay 0 or 2 rather than exactly 1. The observation times also differ substantially (10:00AM versus 11:59 PM ET), and Polymarket has an explicit no-release fallback with no corresponding Kalshi fallback in the supplied text. The independent outcome-verification checks are unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks; these uncertainties do not support treating the pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

The proposed same-direction hedge is not equivalent: the Kalshi rule explicitly tests >69, while the Polymarket title identifies a <60 market but the supplied rule passages do not establish its operator or strike. The two stated observation times also differ by 1 hour 59 minutes, beyond the accepted 60-second tolerance. Polymarket additionally has a no-release contingency resolving to the lowest bracket, while Kalshi states no corresponding fallback. These unresolved terms and the unverified Polymarket operator/strike are material to payout; this is consistent with the supplied outcome_verification and pair_findings checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 55 at the relevant observation: it is not above 69 for Kalshi, while it is below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 75 at the relevant observation: it is above 69 for Kalshi, while it is not below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by February 28, 2026. Polymarket resolves to the lowest bracket, while the supplied Kalshi rule gives no no-release resolution. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Metascore at the applicable observation is below 60, as described by the Polymarket market title. A divergence in the normal course of the event.

### Polymarket 570085 — "Metal Gear Solid Delta: Snake Eater" Metascore 80–89

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The supplied Kalshi rule is a strict score-above-69 test, while the Polymarket title identifies a different score proposition (<60); the supplied Polymarket rule passages do not themselves verify that threshold. These propositions can produce opposite Yes results in ordinary score outcomes, so the same-direction YES/NO hedge can pay 0 or 2 rather than exactly 1. The observation times also differ substantially (10:00AM versus 11:59 PM ET), and Polymarket has an explicit no-release fallback with no corresponding Kalshi fallback in the supplied text. The independent outcome-verification checks are unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks; these uncertainties do not support treating the pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

The proposed same-direction hedge is not equivalent: the Kalshi rule explicitly tests >69, while the Polymarket title identifies a <60 market but the supplied rule passages do not establish its operator or strike. The two stated observation times also differ by 1 hour 59 minutes, beyond the accepted 60-second tolerance. Polymarket additionally has a no-release contingency resolving to the lowest bracket, while Kalshi states no corresponding fallback. These unresolved terms and the unverified Polymarket operator/strike are material to payout; this is consistent with the supplied outcome_verification and pair_findings checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 55 at the relevant observation: it is not above 69 for Kalshi, while it is below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 75 at the relevant observation: it is above 69 for Kalshi, while it is not below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by February 28, 2026. Polymarket resolves to the lowest bracket, while the supplied Kalshi rule gives no no-release resolution. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Metascore at the applicable observation is below 60, as described by the Polymarket market title. A divergence in the normal course of the event.

### Polymarket 570086 — "Metal Gear Solid Delta: Snake Eater" Metascore 90+

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The supplied Kalshi rule is a strict score-above-69 test, while the Polymarket title identifies a different score proposition (<60); the supplied Polymarket rule passages do not themselves verify that threshold. These propositions can produce opposite Yes results in ordinary score outcomes, so the same-direction YES/NO hedge can pay 0 or 2 rather than exactly 1. The observation times also differ substantially (10:00AM versus 11:59 PM ET), and Polymarket has an explicit no-release fallback with no corresponding Kalshi fallback in the supplied text. The independent outcome-verification checks are unverified, and the pair findings flag missing Kalshi terms and unverified ordinary-outcome checks; these uncertainties do not support treating the pair as equivalent.

**Model review 2 — proposed tier: Blocking.**

The proposed same-direction hedge is not equivalent: the Kalshi rule explicitly tests >69, while the Polymarket title identifies a <60 market but the supplied rule passages do not establish its operator or strike. The two stated observation times also differ by 1 hour 59 minutes, beyond the accepted 60-second tolerance. Polymarket additionally has a no-release contingency resolving to the lowest bracket, while Kalshi states no corresponding fallback. These unresolved terms and the unverified Polymarket operator/strike are material to payout; this is consistent with the supplied outcome_verification and pair_findings checks.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 55 at the relevant observation: it is not above 69 for Kalshi, while it is below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The Metacritic Metascore is 75 at the relevant observation: it is above 69 for Kalshi, while it is not below 60 for the Polymarket market identified by its title. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by February 28, 2026. Polymarket resolves to the lowest bracket, while the supplied Kalshi rule gives no no-release resolution. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Metascore at the applicable observation is below 60, as described by the Polymarket market title. A divergence in the normal course of the event.


## 77. KXMCMETALGEARSOLIDDELTASNAKEEATER-89

**Kalshi market:** Metal Gear Solid Delta: Snake Eater Metacritic score?

**Your initial decision:** capped.

**Your initial reason:** the markets determine the score at different times on the seventh day after release: Kalshi at 10:00 AM ET and Polymarket at 11:59 PM ET

### Polymarket 570086 — "Metal Gear Solid Delta: Snake Eater" Metascore 90+

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes use the same apparent score threshold, but the observation times differ by nearly two hours, allowing Metacritic’s score to cross the threshold between the two reads. Polymarket also defines a US-public-availability release and an explicit no-release fallback, while the supplied Kalshi terms do not specify those conditions or a no-release settlement rule. The pair is therefore not outcome-equivalent. Independent pair checks: outcome_verification is not established as identical by the supplied evidence; operator, strike, units, timing, and side mapping are not fully verified across both venues. pair_findings: the supplied terms leave material outcome differences and missing Kalshi release-contingency terms unresolved.

**Model review 2 — proposed tier: Material.**

The markets observe the Metascore at different moments: Kalshi uses 10:00AM ET, while Polymarket uses 11:59 PM ET seven days after release. A score that changes across those observations can make the same-direction YES/NO hedge fail to pay exactly $1. The supplied Polymarket rules passage does not state the selected YES cutoff, so the operator, strike, and side mapping remain unverified by the independent outcome check; the market title indicates 90+, but that cutoff is not supported by a passage ID here. The independent pair finding reports missing frozen Kalshi terms and an unverified ordinary-outcome comparison, both Material. Polymarket also has a stated no-release fallback that is not matched by an express Kalshi fallback in the supplied terms.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Metacritic is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different threshold.
- **extraction_disagreement (Material):** Only one reading found threshold stated.
- **extraction_disagreement (Material):** The two readings give different fallbacks.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** The Metascore is above 89 at seven days after release at 10:00AM ET, but falls below 90 by the Polymarket observation at 11:59 PM ET. A divergence in the normal course of the event.
- **divergence_exceptional (Material):** The game is not released by February 28, 2026. A payout in this situation is not determined by the rules.
- **divergence_normal_course (Blocking):** The Metascore is 90 at Kalshi's observation seven days after release at 10:00AM ET, then is 89 at Polymarket's observation at 11:59 PM ET that day. A divergence in the normal course of the event.


## 78. KXFEDCHAIRNOM-29-DMAL

**Kalshi market:** Will Trump next nominate David Malpass as Fed Chair?

**Your initial decision:** capped.

**Your initial reason:** Kalshi can resolve Yes for David Malpass through January 20, 2029, while Polymarket's stated deadline is December 31, 2026. Thus, a Malpass nomination in 2027 or 2028 would produce Kalshi Yes and Polymarket No

### Polymarket 572474 — Will Trump nominate David Malpass as the next Fed chair?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The settlement windows are materially different: Kalshi covers a qualifying nomination before Jan 20, 2029, whereas Polymarket's explicit deadline is Dec 31, 2026. A Malpass nomination after the Polymarket deadline but before the Kalshi cutoff makes the selected YES contracts pay differently, so the same-direction hedge can pay $0 or $2 rather than exactly $1. The supplied outcome_verification independently flags timing as unverified, and pair_findings independently rates the missing frozen Kalshi terms and outcome verification Material; these checks support, but do not replace, the divergence established from the market rules.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent over their full time periods. Kalshi covers the first formal nomination before Jan 20, 2029, while Polymarket's cutoff is Dec 31, 2026, 11:59 PM ET. If no qualifying nomination occurs by Polymarket's cutoff and Malpass is the first person formally nominated afterward but before the Kalshi cutoff, Kalshi YES and Polymarket NO diverge. The supplied outcome_verification independently marks timing unverified because the rules use an on-trigger condition versus a deadline condition; pair_findings independently rates the missing frozen Kalshi terms and unverified ordinary-outcome checks as Material. No payout-changing cancellation, postponement, abandonment, forfeit, revision, tie, or void clause is stated in the supplied rules.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Library of Congress, U.S. Senate is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Donald Trump formally nominates David Malpass to be Fed Chair after December 31, 2026, 11:59 PM ET, but before Jan 20, 2029. Kalshi's stated condition is met; Polymarket's nomination deadline has passed. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** No person is formally nominated to be Fed Chair by Polymarket's Dec 31, 2026, 11:59 PM ET cutoff; David Malpass is then the first person formally nominated before Jan 20, 2029. A divergence in the normal course of the event.


## 79. KXFEDCHAIRNOM-29-LK

**Kalshi market:** Will Trump next nominate Larry Kudlow as Fed Chair?

**Your initial decision:** capped.

**Your initial reason:** Kalshi can resolve Yes for David Malpass through January 20, 2029, while Polymarket's stated deadline is December 31, 2026. Thus, a Malpass nomination in 2027 or 2028 would produce Kalshi Yes and Polymarket No

### Polymarket 572477 — Will Trump nominate Larry Kudlow as the next Fed chair?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The selected YES outcomes differ materially in their time limits: Kalshi covers a first formal nomination before Jan 20, 2029, while Polymarket covers the next formal nomination only through Dec 31, 2026, 11:59 PM ET. A Larry Kudlow first nomination in the intervening period can make both selected YES contracts pay YES, so the same-direction YES/NO hedge pays $2 rather than $1. The independent outcome verification reports timing as unverified and side mapping as unverified; pair findings also flag missing frozen Kalshi terms and unverified ordinary-outcome checks. Those checks reinforce that the pair should not be treated as equivalent.

**Model review 2 — proposed tier: Material.**

The central outcomes differ in their cutoff: Kalshi tests whether Kudlow is the first formal nominee before Jan 20, 2029, while Polymarket tests the next formal nominee only through Dec 31, 2026. A first Kudlow nomination in the intervening period makes the selected YES outcomes differ and causes the same-direction YES/NO hedge to pay other than $1. The independent verification record also flags timing and side mapping as unverified, and pair_findings rates missing frozen Kalshi terms and outcome verification as Material; those checks reinforce that equivalence is not established.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Library of Congress, U.S. Senate is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Larry Kudlow is the first person Trump formally nominates to be Fed Chair after Polymarket's Dec 31, 2026, 11:59 PM ET cutoff but before Kalshi's Jan 20, 2029 cutoff. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Larry Kudlow is the first person formally nominated by Trump to be Fed Chair after December 31, 2026, 11:59 PM ET, but before Jan 20, 2029. A divergence in the normal course of the event.


## 80. KXFEDCHAIRNOM-29-PJEF

**Kalshi market:** Will Trump next nominate Philip Jefferson as Fed Chair?

**Your initial decision:** capped.

**Your initial reason:** Kalshi can resolve Yes for David Malpass through January 20, 2029, while Polymarket's stated deadline is December 31, 2026. Thus, a Malpass nomination in 2027 or 2028 would produce Kalshi Yes and Polymarket No

### Polymarket 572488 — Will Trump nominate Philip Jefferson as the next Fed chair?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The pair has a material cutoff mismatch: Kalshi tests for a nomination before January 20, 2029, while Polymarket's deadline is December 31, 2026 at 11:59 PM ET. Thus, if Jefferson is the first formal nominee after the Polymarket deadline but before the Kalshi cutoff, Kalshi YES pays 1 and Polymarket YES pays 0, so the same-direction YES/NO hedge pays 2 in total. The supplied outcome_verification independently marks timing unverified, and pair_findings independently assigns Material to terms_missing and outcome_verification. The early-close language is not treated as a different outcome cutoff.

**Model review 2 — proposed tier: Material.**

The selected YES outcomes are not equivalent because Kalshi's stated event window extends to before January 20, 2029, while Polymarket requires the nomination by December 31, 2026, 11:59 PM ET. For example, Jefferson could be the first formal nominee in January 2027: Kalshi YES would pay while Polymarket YES would not. The supplied outcome_verification independently flags timing as unverified, and pair_findings flags missing frozen Kalshi terms and an unverified ordinary-outcome check; these checks reinforce that the pair should not be treated as equivalent.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Library of Congress, U.S. Senate is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Philip Jefferson is the first person formally nominated by the President to be Fed Chair after December 31, 2026, 11:59 PM ET, but before January 20, 2029. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Philip Jefferson is the first person formally nominated by Trump to be Fed Chair on January 15, 2027, after Polymarket's December 31, 2026 deadline but before Kalshi's January 20, 2029 cutoff. A divergence in the normal course of the event.


## 81. KXFEDCHAIRNOM-29-SBES

**Kalshi market:** Will Trump next nominate Scott Bessent as Fed Chair?

**Your initial decision:** capped.

**Your initial reason:** Kalshi can resolve Yes for David Malpass through January 20, 2029, while Polymarket's stated deadline is December 31, 2026. Thus, a Malpass nomination in 2027 or 2028 would produce Kalshi Yes and Polymarket No

### Polymarket 572481 — Will Trump nominate Scott Bessent as the next Fed chair?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The markets are not equivalent in timing: Kalshi's YES condition can be met before Jan 20, 2029, while Polymarket's stated cutoff is December 31, 2026, 11:59 PM ET. Thus, Scott Bessent could be the first formal nominee in the later interval and produce different selected-side YES outcomes. The supplied outcome_verification independently flags timing as unverified and side mapping as unverified; pair_findings independently assigns Material to missing Kalshi terms and to outcome verification. The divergence below is a timing mismatch, not an accepted-policy tie or time-tolerance case.

**Model review 2 — proposed tier: Material.**

The markets have a material timing mismatch: Kalshi’s outcome runs until before January 20, 2029, while Polymarket’s cutoff is December 31, 2026 at 11:59 PM ET. Thus a Bessent nomination after the Polymarket cutoff but before the Kalshi cutoff can make the selected YES sides disagree, so a same-direction YES/NO hedge need not return exactly $1. The supplied outcome_verification independently flags timing as unverified, and pair_findings flags missing Kalshi terms and an unverified ordinary-outcome check; the evidence does not establish additional payout-changing contingencies. The 60-second tolerance and boundary-only tie policy do not reconcile this multi-year difference.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether Library of Congress, U.S. Senate is the same authority as the other venue's source.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Scott Bessent is the first person formally nominated by the President to be Fed Chair after December 31, 2026, 11:59 PM ET, but before Jan 20, 2029. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** Scott Bessent is the first person formally nominated by Trump to be Fed Chair after December 31, 2026, 11:59 PM ET, but before January 20, 2029. A divergence in the normal course of the event.


## 82. KXGABBARDCOUNT-25-B53

**Kalshi market:** How many Senators vote to confirm  as Director of National Intelligence?

**Your initial decision:** capped.

**Your initial reason:** Vote on Kalshi needs to occur before Aug 1. 2025 while Polymarket goes until 31st Dec 2025

### Polymarket 518141 — Will 53 Senators vote to confirm Tulsi Gabbard as as Director of National Intelligence?

**Final reviewer decision:** excluded (final tier: Blocking).

**Model review 1 — proposed tier: Material.**

The outcome_verification record reports the operator, strike, and units as passing, but timing as unverified because Kalshi uses a before-August-1 cutoff while Polymarket specifies the first roll-call vote; side mapping is also unverified. The pair_findings independently flag missing frozen Kalshi terms and unverified ordinary-outcome checks as Material. The deadline mismatch allows a vote after Kalshi's stated cutoff but within Polymarket's period to produce different selected-side payouts, so the pair is not equivalent. The accepted boundary-only tie policy does not address this timing divergence.

**Model review 2 — proposed tier: Material.**

The exact-count condition is aligned, but the timing rules are not established as equivalent: Kalshi specifies a cutoff before Aug 1, 2025 and does not specify which roll-call vote counts, while Polymarket limits the test to the first roll-call vote and permits no-vote resolution through December 31, 2025. The supplied outcome_verification independently marks timing unverified, and pair_findings independently flags missing Kalshi terms and an unverified outcome check as Material. No opposite-direction pair was supplied.

**Checks and policy findings:**

- **source_unresolved (Material):** Cannot tell whether U.S. Senate, U.S. Senate website is the same authority as the other venue's source.
- **extraction_disagreement (Material):** The two readings give different timing.
- **terms_missing (Material):** Referenced product terms could not be frozen for kalshi.
- **outcome_verification (Material):** One or more ordinary-outcome checks could not be verified.
- **divergence_normal_course (Blocking):** Tulsi Gabbard receives exactly 53 YEA votes in the first roll-call confirmation vote after August 1, 2025, and by December 31, 2025, 11:59 PM ET. A divergence in the normal course of the event.
- **divergence_normal_course (Blocking):** The first roll-call confirmation vote has 52 YEA votes, but a subsequent qualifying confirmation vote before Aug 1, 2025 has exactly 53 Senators voting in favor. A divergence in the normal course of the event.

