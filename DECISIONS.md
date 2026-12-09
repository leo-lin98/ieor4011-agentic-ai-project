# Data Collection Decisions

Last updated: 2026-11-05
Status: agreed before build. Change this file before changing the code.

Related: [GAMEPLAN_11_5.md](GAMEPLAN_11_5.md), [project_plan.md](project_plan.md)

---

## D1. Venues

| Platform | API | Base URL | Auth for market data |
|---|---|---|---|
| Kalshi | Trade API v2 | `https://external-api.kalshi.com/trade-api/v2` (alias `https://api.elections.kalshi.com/trade-api/v2`) | None for REST reads |
| Polymarket US | Retail API | `https://gateway.polymarket.us` (`/v1/...`) | None for public endpoints |

- We use **Polymarket US** (CFTC-regulated) for now, not international Polymarket (`gamma-api` / `clob.polymarket.com`). Reason: our question is about arbitrage we can actually trade, and US users can trade on Polymarket US.
- Later we may add international Polymarket as a third venue. The schema must not assume only two platforms.
- Platform codes used in every table: `KALSHI`, `POLYUS`.

---

## D2. Unique identifiers

Every row in every table carries `market_uid`. The `market_uid` value for a market never changes.

| Field | Format | Kalshi example | Polymarket US example |
|---|---|---|---|
| `market_uid` | `{platform}:{native_market_id}` | `KALSHI:<market ticker>` | `POLYUS:<market id>` |
| `event_uid` | `{platform}:{native_event_id}` | `KALSHI:<event_ticker>` | `POLYUS:<event id>` |
| `pair_id` | `{kalshi market_uid}__{polyus market_uid}` | n/a | n/a |

- One market means one tradable binary contract (one Yes/No outcome). A multi-outcome event has many markets. This replaces the `Yes_Title_{i}` / `Yes_Price_{i}` columns: outcome `i` is its own `market_uid`. The wide layout can be rebuilt as a view if needed.
- We store the Polymarket US `slug` too, because the order book endpoint (`GET /v1/markets/{slug}/book`) uses the slug. The uid uses `id`, which should not change if a slug is edited (to verify, see Open items).

---

## D3. Tables

| # | Table | Grain | Refresh | Purpose |
|---|---|---|---|---|
| T0 | `market_profiles` | 1 row per **open** `market_uid` | Rebuilt from T1 after every catalog refresh | **First input to the agentic workflow.** Same columns on both platforms: title, summary, rules, category, time until close (added 2026-11-05) |
| T1 | `market_catalog` | 1 row per `market_uid` (current version) | Incremental, on change | Everything the LLM needs to decide "market identical" |
| T2 | `match_flags` | 1 row per `pair_id` | When matching runs | Output of matching and verification. Decides which order books we pull |
| T3 | `pricing_snapshots` | 1 row per `market_uid` per tick | Every tick, open markets only | Top-of-book prices, per-market volume, status, **all fee parameters** |
| T4 | `orderbook_snapshots` | 1 row per `market_uid` per tick per price level | Flagged markets only | Full depth for arbitrage and slippage |
| T5 | `platform_counts` | 1 row per platform per tick | Every tick | Total open events and markets on each platform |
| T6 | `market_stats` | 1 row per `market_uid` per fetch | Flagged: every book tick. All others: rolling background sweep | Polymarket US per-market volume, notional, open interest and last trade. The list endpoint does not return these (added 2026-11-05) |

### T0. `market_profiles` (agent input)

Built from T1. Only open markets whose close time has not passed. File: `data/market_profiles/market_profiles.parquet`.

| Column | Kalshi source | Polymarket US source |
|---|---|---|
| `market_uid`, `platform`, `event_uid` | Keys | Keys |
| `category`, `subcategory`, `tags` | Series category, series tags | `category`, `eventSubcategory`, tag labels |
| `title` | Event `title` | Event `title` |
| `market_title` | Market `title` | Market `question` (+ `title` if it adds something) |
| `yes_means` | `yes_sub_title` | YES side label, or the question if the label is just "Yes" |
| `summary` | `Event: … \| Market: … \| YES means: …` | same format |
| `rules` | `rules_primary` + `rules_secondary` + early-close condition + settlement source names | `description` + `rulesDisclaimer` + event `description` (if it differs from the title) |
| `open_time_ms`, `close_time_ms` | `open_time`, `close_time` | `startDate`, `endDate` |
| `time_until_close_hours` | `(close_time − as_of) / 1h` | same |
| `status`, `market_url`, `rules_hash`, `as_of_ms` | From T1 | From T1 |

- Neither API has an "about" or summary field. `summary` is built from the titles, so it is the same format on both platforms. The workflow could later replace it with an LLM-written summary.
- `time_until_close_hours` is correct as of `as_of_ms` (the last catalog refresh, at most about an hour old). For exact values, recompute from `close_time_ms`.

### T1. `market_catalog` (events and markets in one table)

Event fields are copied onto each market row so the LLM gets everything in one record.

| Group | Kalshi source | Polymarket US source |
|---|---|---|
| Keys | `market_uid`, `event_uid`, `ticker`, `event_ticker`, `series_ticker` | `market_uid`, `event_uid`, market `id`, `slug`, event `id`, event `ticker`, event `slug` |
| Titles | event `title`, event `sub_title`, `yes_sub_title`, `no_sub_title` | event `title`, event `subtitle`, market `question`, `title`, `subtitle`, `marketSides` labels |
| Classification | `market_type`, series `category`, event `mutually_exclusive`, `collateral_return_type`, `strike_date`, `strike_period` | `category`, `subcategory`, `tags`, `marketTypes` |
| Rules and resolution | `rules_primary`, `rules_secondary`, event `settlement_sources` | market `description`, `rulesDisclaimer`, event `description`, event `resolutionSource` |
| Dates (UTC) | `open_time`, `close_time`, `expected_expiration_time`, `latest_expiration_time`, `settlement_ts`, `created_time`, `can_close_early` | `startDate`, `endDate`, event `startDate`, event `endDate`, event `closedTime`, `createdAt` |
| Status (all raw fields) | see D5 | see D5 |
| Result | `result`, `settlement_value_dollars`, `expiration_value` | book `stats.settlementPx` |
| Link | `market_url` (format to verify) | `market_url` (format to verify) |
| Bookkeeping | `first_seen_ts`, `last_seen_ts`, `catalog_updated_ts`, `rules_hash` | same |

- `rules_hash` is a hash of all rules and resolution text. If it changes, every `match_flags` row that uses that market is marked stale and must be re-verified.
- Note: the request listed `description`, `rulesDisclaimer`, `resolutionSource` under Kalshi. These are Polymarket US fields, so they are listed under Polymarket US here.
- Kalshi has no "About" field in the API. "About" is dropped; the rules fields above replace it.
- Found in the first pull (2026-11-05):
  - The Polymarket US API never returns `resolutionSource`, so that column is always null. `rulesDisclaimer` is present on about 12% of markets.
  - Polymarket US has no No-side title, so `no_title` is null there.
  - For multi-team markets (for example moneylines), which team is the YES side is in `yes_side_label` and the market title. Matching must check this.

### T2. `match_flags`

| Field | Notes |
|---|---|
| `pair_id`, `kalshi_market_uid`, `polyus_market_uid` | Keys |
| `market_identical` | Boolean. The flag that turns on order book collection |
| `relationship` | `identical`, `complementary`, `basket`, `none` |
| `proposer_explanation`, `judge_verdict`, `numeric_checks_passed` | From workstreams 3–4 |
| `rules_review_status`, `human_review_status` | From workstream 5 |
| `kalshi_rules_hash`, `polyus_rules_hash` | Rules hashes when flagged (see T1) |
| `flagged_ts`, `is_active` | `is_active = false` when stale, settled or rejected |

### T3. `pricing_snapshots`

| Group | Fields |
|---|---|
| Keys and time | `tick_ts`, `market_uid`, `platform`, `request_sent_ts`, `response_received_ts` (see D7) |
| Prices (cents, 0–100) | `yes_bid`, `yes_ask`, `no_bid`, `no_ask`, `last_price`, `price_derived` (flag for prices computed as 100 − the other side) |
| Sizes (contracts) | `yes_bid_size`, `yes_ask_size` |
| Per-market volume | Kalshi: `volume_fp`, `volume_24h_fp`, `open_interest_fp`. Polymarket US: `volume`, `volume24hr`, `volume1wk`, `volume1mo`, `volume1yr`, book `stats.openInterest`, `sharesTraded`, `notionalTraded` |
| Status | All raw status fields and `status_canonical` (D5) |
| Fees (D6) | `fee_formula`, `fee_coefficient`, `fee_type_override`, `fee_multiplier_override`, `maker_fee_coefficient`, plus trade limits `tick_size` (`orderPriceMinTickSize`) and `min_order_qty` (`minimumTradeQty`) |

- Volume is always **per market**, never a platform total. On both platforms it counts contracts with a $1 payout, so the numbers can be compared.
- The Polymarket US market list returns best bid and ask only. It has no sizes, last trade, or volume, so those are null in T3 for Polymarket US and are filled in T6 instead.
- Kalshi uses yes_bid = 0 / yes_ask = 100 when one side of the book is empty. Treat these as "no quote", not as prices.
- `time_until_close` is computed at query time as `close_time − tick_ts`. It is not stored.

### T4. `orderbook_snapshots`

Pulled for **every market in an active `match_flags` row**. Long format, one row per price level:

| Field | Notes |
|---|---|
| `tick_ts`, `market_uid`, `platform`, `request_sent_ts`, `response_received_ts`, `exchange_ts` (if the API provides one) | Keys and time |
| `outcome` | `yes` or `no` |
| `side` | `bid` or `ask` |
| `level` | 0 = best price |
| `price` | Cents, float |
| `qty` | Contracts |
| `derived` | True if computed rather than returned by the API |
| `book_hash` | Hash of the whole book. Used for change-only writes (D9) |

- Kalshi returns **bids only** (`orderbook_fp.yes_dollars`, `no_dollars`). Asks are derived: YES ask = 100 − best NO bid, NO ask = 100 − best YES bid.
- Polymarket US returns `bids` and `offers`, each `{px: {value, currency}, qty}`, plus `state` and `stats`. We store `state` and `stats` with the snapshot.

### T5. `platform_counts`

`tick_ts`, `platform`, `open_events`, `open_markets`, `open_markets_excl_mve` (Kalshi), `flagged_pairs_open_both` (filled once matching exists).

---

## D4. Units and conventions

- **Time:** all timestamps are UTC, stored as int64 epoch milliseconds. ISO 8601 only for display.
- **Prices:** both APIs return dollars as decimal strings (for example `"0.1500"`). We store **cents as a float** (`15.0`), because sub-cent prices exist. We never round prices to integers.
- **Quantities:** contracts. Kalshi `_fp` fields are decimal strings and are parsed to float.
- **Raw payloads:** we keep the raw API JSON for each pull (compressed), so missed fields can be recovered later without re-pulling.

---

## D5. Status: keep every raw status field

We store every status field each API returns, with no information dropped. We add one `status_canonical` column for easy filtering.

| Source | Raw fields stored |
|---|---|
| Kalshi market | `status`: `initialized`, `inactive`, `active`, `closed`, `determined`, `disputed`, `amended`, `finalized` (`paused` also appears in the filter schema) |
| Kalshi market | `result`: `yes`, `no`, `scalar`, empty |
| Polymarket US market | `status`: `MARKET_STATUS_OPEN`, `_CLOSED`, `_RESOLVING`, `_RESOLVED`, `_HALTED`. Booleans `active`, `closed`, `archived` (deprecated) |
| Polymarket US book | `state`: `MARKET_STATE_OPEN`, `_PREOPEN`, `_SUSPENDED`, `_EXPIRED`, `_TERMINATED`, `_HALTED`, `_MATCH_AND_CLOSE_AUCTION` |
| Polymarket US event | `active`, `closed`, `archived`, `live`, `ended`, `eventState` |

`status_canonical` values: `unopened`, `open`, `halted`, `closed`, `resolving`, `settled`. The exact mapping from each raw value is written once in code and documented next to it.

---

## D6. Fees: record all of them

Fee parameters are stored per market in `pricing_snapshots` (T3), so every price row carries the fees in effect when it was pulled. Fees that depend on account tier, not on the market, are kept in config and listed here.

**Polymarket US** (from `docs.polymarket.us/fees`, effective 2026-10-28):
- Taker fee: `Θ × C × p × (1 − p)`, Θ = 0.0695 (0.10 for Table Tennis). Per-market value: `feeCoefficient`.
- Maker rebate: Θ from −0.0035 to −0.0104 by maker tier. Tier 1 gets none.
- Taker rebate: 0–30% by volume tier.
- Combo taker fee: `C × p × [0.0695 × (1 − p) + 0.085 × (1 − p)^4]`.
- Change on 2026-11-06 at 1:00 PM ET: rebate tiers switch to a rolling 30-day window.

**Kalshi** (fee schedule PDF, effective 2026-07-07, copy in `kalshi-fee-schedule.pdf`; verified 2026-11-25):
- Taker: `fees = round_up(M × 0.07 × C × P × (1 − P))`, P in dollars, C contracts, M the series taker multiplier (default 1). Round up "such that fee + positionCost is rounded to a centicent" ($0.0001); `fee_rounding` docs: ceil to 6 dp per fill, then aligned to the member's balance precision ($0.01 non-direct) with a per-order rebate accumulator. Table check: 100 contracts at $0.50 → $1.75; at $0.90 → $0.63.
- Maker: `fees = round_up(M × 0.0175 × C × P × (1 − P))`, M default 0 unless the series is listed. **Our game series charge maker fees**: `KXNFLGAME` (PDF: maker 1 / taker 1) and, per the live API, `KXNBAGAME`, `KXNFLSPREAD`, `KXNBATOTAL` are `fee_type = quadratic_with_maker_fees`, `fee_multiplier = 1`. Player-prop series are plain `quadratic` (no maker fee). Posting on Kalshi is therefore not free for our markets (~0.44¢ per contract at 50¢).
- `KXMVE` (combos excluding uncorrelated NFL combos): maker 2 / taker 1. Several politics / crypto EOY series are 0 / 0.
- No settlement fee, no membership fee, no ACH deposit/withdrawal fee; card deposits up to 2%; wire withdrawals only ≥ $500k. Fees are charged only on matched orders; no fee on cancels.
- Live parameters: series `fee_type`, `fee_multiplier`; event `fee_type_override`, `fee_multiplier_override` (none set on our games); `GET /series/fee_changes` (empty on 2026-11-25). All stored per market in T3.

**Polymarket US vs the market object (2026-11-25):** every open market reports `feeCoefficient = 0.095` while the fee page gives Θ = 0.0695 for API accounts (with a 70% rebate paid weekly through 2026-12-31). Which one is charged is unresolved until a real trade shows the fee. NFL moneylines tick at $0.0025, NBA at $0.01; minimum quantity 0.01 contract. Note docs.polymarket.**com** (international Polymarket: 0.05 taker on sports) is a different exchange and does not apply.

---

## D7. Timestamps and speed

This is speed arbitrage, so timestamps measure staleness, not just log time.

1. **One shared tick.** Each cycle has one `tick_ts`, shared by both platforms, so rows from Kalshi and Polymarket US at the same tick join directly.
2. **Per-request times.** Every request records `request_sent_ts` and `response_received_ts`, and `exchange_ts` when the API provides one. Latency = received − sent.
3. **Concurrent fetching.** Both platforms are fetched at the same time (async), never one after the other. The `response_received_ts` gap between the two legs of a pair is that pair's **skew**.
4. **Skew threshold.** An opportunity is only valid if both legs' books are fresh and the skew is below a threshold (value TBD from measured latency).
5. **Clock.** The collector machine is NTP-synced. Durations use a monotonic clock. Stored timestamps use UTC wall-clock time.
6. **Polling for discovery, streaming for trading.**
   - 60s polling is enough for the catalog, pricing and counts.
   - Flagged pairs should move to **WebSocket order book streams** where available. Kalshi has WebSocket channels; they likely need the API keys in `.env`. Polymarket US WebSocket support is not yet confirmed.
   - Until then, flagged books are polled faster than 60s, within rate limits.
7. **Keep the hot path fast.**
   - Keep persistent HTTP connections (keep-alive).
   - Arbitrage detection reads the latest books from memory.
   - Writing to disk is batched and runs in the background, so it never blocks detection.

---

## D8. Scope: order book first

- **The order book is the main data product.** Price discrepancies between Kalshi and Polymarket US are measured on executable prices and depth (T4), not last-trade prices.
- T1 and T3 support it: T1 feeds matching, which decides what goes into T4. T3 comes free with the list endpoints and is used for screening and counts.
- **Out of scope for now:** backfilling price history (Kalshi candlesticks, Polymarket US price history). Both can be pulled later because the endpoints keep history. Order book depth cannot be pulled later, so we collect it now.

---

## D9. Scale

**Problem:** pulling everything every 60s, plus order books, can exceed rate limits and storage if done naively.

**Measured on 2026-11-05 (first pull):**

| | Kalshi | Polymarket US |
|---|---|---|
| Open markets / events | ~182,500 / ~21,800 (combo markets excluded) | ~78,400 / ~5,500 |
| Pricing sweep per tick | ~110 requests, ~423 MB JSON, 25–28s | ~160–220 requests, ~231 MB JSON, 10–13s |
| Rows written per tick (change-only) | First tick 185k, then ~8–10k | First tick 78k, then ~1.7k |
| Catalog refresh | Reuses the pricing sweep (no extra requests) + 1 `/series` call | ~827 requests, ~50s (815 sports events re-fetched by slug) |
| Practical rate (unauthenticated) | ~4–5 req/s before 429s (well below the documented 20) | 20 req/s with no 429s |

- The Polymarket US `/v1/events` list truncates nested markets for big sports events. Spreads, totals and props (~53k markets) only appear when the event is fetched by `?slug=`.
- Kalshi `min_updated_ts` returns only ~100–250 changed markets per minute (mostly status changes). It can only be combined with `series_ticker` / `mve_filter`. Useful for incremental status updates, not for prices.
- The T6 sweep runs at 6 req/s, so a full pass over all Polymarket US markets takes about 3.6 hours. Flagged markets get T6 on every book tick.

| Constraint | Kalshi | Polymarket US |
|---|---|---|
| Rate limit | Basic tier: 200 read tokens/s, about 10 tokens per request ≈ **20 req/s** sustained, bursts up to ~60. 429 responses have no `Retry-After` | **25 req/s**, shared across endpoints, per IP |
| Page size | `GET /markets` up to 1000, `GET /events` up to 200, cursor pagination | To verify |
| Order book | 1 request per market (`GET /markets/{ticker}/orderbook`) | 1 request per market (`GET /v1/markets/{slug}/book`) |

**How we deal with it:**
1. **Measure first.** A one-off sizing pull counts open events and markets and bytes per row before any 60s loop runs.
2. **Filter at the source.**
   - Kalshi: `mve_filter=exclude` drops multivariate/combo markets.
   - Snapshots cover open markets only.
3. **Incremental catalog.** Re-pull only markets that changed (Kalshi `min_updated_ts`, Polymarket US `updatedAt`), not the full catalog every tick.
4. **Tiered polling.**
   - Tier A, flagged pairs: streaming, or fastest polling.
   - Tier B, all open markets: top of book every 60s from list endpoints.
   - Tier C, catalog text: on change, about hourly.
5. **Rate limiter per platform.**
   - Each platform gets a token bucket set to about 80% of its limit.
   - Tier A requests go first.
   - On a 429 we back off with jitter.
6. **Order book budget.** About 1,200 Kalshi and 1,500 Polymarket US requests per minute in total, so order books are limited to flagged markets. If flagged markets exceed the budget, the ones closest to a profitable spread go first.
7. **Change-only writes.** An order book is written only when `book_hash` changes. A pricing row is written only when a price, size or status changes, with one heartbeat row per market per N minutes.
8. **Storage.** Parquet, zstd-compressed, partitioned by `platform/date/table`. Queried with DuckDB. Raw JSON is archived separately.
9. **Prune `current` (added 2026-11-30).** A market the open sweep has not returned for 2 days (closed, settled or delisted) is dropped from `market_catalog/current` at the next refresh (`CATALOG_PRUNE_UNSEEN_DAYS`, CLI `--prune-unseen-days`, 0 = keep all). Nothing is lost: its last version is in `history/` and the daily raw archive, and the laptop mirror (`scripts/sync_box.sh`, every 15 min, never deletes) keeps everything the box has ever written. Why: after 3 days `current` held 333k Kalshi rows of which only 159k were still open; the stale rows were still marked `open` (status is only updated while a market is in the sweep), which bloated `market_profiles`, the dashboard and the collector's memory on the 8 GB box, where it was OOM-killed on 2026-11-29. The collector now also logs its RSS per tick and runs under an auto-restart loop on the box, with a 4 GB swap file as a cushion.

---

## D10. Candidate generation (added 2026-11-17)

Narrow Kalshi × Polymarket US down to likely-identical pairs before any LLM call. Code in `candidates/`, one folder per category and, for sports, one per sport. Each subcategory documents its filters in its own `FILTERING.md`.

- **Scope, sports:** 12 sports kept (football, basketball, soccer, hockey, golf, baseball, motorsport, esports, tennis, MMA, boxing, table tennis). Dropped: chess, rugby, cricket, darts, volleyball, lacrosse, Kalshi "Other", pickleball. Label mapping in `candidates/sports/sport_map.py` and `SUBCATEGORIES.md`.
- **Events first, then markets.** Events are paired on a structured key (season for futures; teams + scheduled start for games), then markets inside them on player, team code or team name, plus direction (same or opposite side).
- **Each sport has its own code** in `candidates/sports/<sport>/`, written for that sport's markets. Nothing is shared across sports except loading, name normalisation, rules templates and output writing (`candidates/common.py`).
- **No game or market is hard-coded.** Each sport's `config.py` names its leagues, every bet type on each platform, and its futures series. Seasons, dates, teams, players and lines are read from the data. Anything the config does not recognise is reported by name and count, never dropped silently. Match on tickers, slugs and structured fields, never titles.
- **T1 gained bet-type fields (2026-11-17):** `competition`, `competition_scope` (Kalshi event `product_metadata`), `sports_market_type`, `line` (Polymarket US), `yes_team_code`, `no_team_code`, `event_teams`. Catalogs pulled before this lack them. The first refresh after the change rewrites every row into catalog history once, because the content hash includes the new fields.
- **The LLM reviews rules templates, not markets.** Rules text is reduced to a template (names, dates, numbers removed). Each Kalshi × Polymarket US template pair is reviewed once; approved pairs make every matching market pair `auto_confirmed`. Changed wording means a new template, so the pair goes back to review.
- **T7 `candidate_pairs`** is written to `data/candidate_pairs/<category>/<subcategory>/` with `pair_id` in the T2 format, `match_key`, `direction`, `template_pair_id` and `status`.
- **Close window (2026-11-17):** only pairs whose earlier close is within 7 days of the run. Kalshi `close_time`; Polymarket US event end (the market `endDate` is padded ~2 weeks).
- **Kalshi game start times:** sports milestones (`GET /milestones`), pulled with each catalog refresh into T1 `game_start_ms` and `game_id`. Football tickers carry only the date.
- **Football** is split into `football/nfl/` and `football/cfb/` (`candidates/sports/football/FILTERING.md`). Nov 25 catalog, 7-day window: NFL 16/16 games, 6,301 pairs / 75 template pairs; college 76 games, 5,477 / 82.
- **Basketball** (`candidates/sports/basketball/FILTERING.md`): NBA only (`basketball/nba/`), same layout as football. Nov 25: 30/30 Kalshi games, 6,288 pairs / 86 template pairs, mostly player lines.
- **Scope decision (2026-11-25):** NFL and NBA only until the end-to-end path (template review → T2 → books → edge) works. Other sports and leagues stay in the "Not covered" report. Each league config has `BETS`; set to full-game moneylines for the initial build-out.
- **LLM judge (2026-11-25, `judge/`):** one call per template pair (one example pair per direction, each with its own two rulebooks, plus the code's claim), `gpt-6-luna`, strict JSON: `identical` / `not_identical` / `unsure` + `opposite_side_ok` + a checklist. Writes `template_approvals.json`; never overwrites a human entry; logs every call to `data/judge/`. `unsure` leaves pairs at `needs_template_review`.
- **One rubric per category (`judge/rubrics/`):** `core.py` is domain-neutral (schema, call, approvals, logs); a rubric supplies the checklist dimensions, the verdict scope, the accepted-risks policy, per-league notes and what the code already verified. `sports.py` is the only rubric so far; crypto / economics / politics get one when their `candidates/` matcher exists. Human labels on verdicts (`--label agree|disagree`) build the eval set; `--eval` reports agreement by prompt version.
- **Judge scope / accepted risks (2026-11-25):** the judge decides whether two contracts pay the same way when the game is **played to an official result** (win, loss, tie, overtime) and whether the direction holds in those outcomes. Cancellation, postponement beyond each platform's window, suspension and shortened games are recorded on the checklist but are **accepted risks**: both platforms then settle at their own "fair price", which may differ, and nothing can be done about it; too rare to matter. First verdicts (prompt v3): NFL moneyline identical, opposite OK (tie → $0.50 both); NBA moneyline identical.
- **Baseball** (`candidates/sports/baseball/FILTERING.md`): futures by season + player/team; games by league + scheduled start + teams, then (period, bet, team, line) for winner, run line, totals, team totals, first 5 innings, single innings, first-inning run, extra innings. Verified on the 2026 World Series Game 5 (`selftest.py`).

---

## D11. Monitoring and execution (added 2026-11-25)

Agreed before building `arb/`:

1. **Directions are explicit everywhere.** A pair's `direction` (`same` / `opposite`) is turned into two combos of two legs each (`arb/legs.py`), derived from the payoff matrix and asserted: in every outcome exactly one leg pays $1. Legs are shown in words (platform, market, side bought) in T2, logs and the dashboard. Tests cover both directions. A direction bug is the one way to lose with certainty.
2. **Speed: event-driven, not polled.** Flagged markets stream over both WebSockets (Kalshi `orderbook_delta` with `seq`, Polymarket US `SUBSCRIPTION_TYPE_MARKET_DATA` full books); books are kept in memory and the edge is recomputed on every message. REST remains the fallback. Target is sub-second detection; the process runs on the EC2 box (`arb-collector-use2`, Amazon Linux 2023, us-east-2; the free plan cannot use us-east-1, ~10 ms away, not worth an upgrade).
3. **Depth always.** Never top-of-book alone. Size = the quantity available on both legs at prices that still clear fees (first version: min of the two sides' quantity at their best levels; general version: joint walk of both ask ladders until `ask_K + ask_P + fees ≥ 100¢`). Edge is reported as executable quantity + average price per leg.
4. **Fees on the walked quantity**, with each exchange's rounding (D6): Kalshi ceil to the cent per fill, taker 0.07 / maker 0.0175 × series multiplier (our game series charge maker fees); Polymarket US 0.0695 API taker with banker's rounding per order, maker 0, 70% rebate credited weekly (tracked separately from the fee paid at fill). Parameters per market from T3, never hard-coded. One small real fill per platform confirms the schedule before paper P&L is trusted.
5. **Leg risk.** Both legs sent at once as FOK/IOC, thinner leg first. If one fills and the other misses: re-send the missing leg at the next price level while total cost ≤ break-even; else hedge on the same platform and book the loss. Every such event is logged; realised slippage is the number that decides whether the strategy works.
6. **Horizon.** Only pairs closing within 7 days (D10 window), so capital lock-up is hours to days.
7. **Cadence.** Collector catalog hourly → candidates → judge → `flag` adapter. T3 sweep can slow to 5 min (discovery and counts only). Once flagged, a market is streamed until it settles; its flag then goes inactive.
8. **Paper before live.** Phase A measures edge size, depth and persistence from stored/streamed books (T8). Live execution (tiny size, hard caps, kill switch) only after that, and only with verified fees.
9. **Paper rules (2026-11-26, `arb/paper.py`):** $100,000 per account; fire on any net edge > 0 after both taker fees; both legs' books received within **150 ms** (was 500; night one showed the Polymarket leg 50–230 ms older at every fire); both markets must be tradeable (Polymarket `MARKET_STATE_OPEN` from the stream; Kalshi `active` and before `close_time` from a signed `GET /markets?tickers=` poll every 15 s; no Kalshi book is used between a sequence gap and its snapshot); the edge must still be there **20 ms** after detection (one order round trip from the box; first night's in-game edges all vanished within 300 ms); $1,000 cost per side per trade, $10,000 per side per pair; consumed depth removed from the in-memory book; same combo re-fires only after both books changed and 3 s passed. Settlement from Kalshi's result (ties pay $0.50 a leg). Every detected edge that vanishes is logged with how long it lived (`data/paper/vanished.jsonl`) to tune the window from data. `data/paper/` is tracked in git as the trading log for the write-up.
10. **Two lanes, two paper books (2026-12-01, `arb/lane.py`, `nonsports/flag.py`).** Sports pairs (deterministic matcher + template judge) and non-sports pairs (teammates' embeddings → proposer → outcome verifier → rules tier judge, `judge/pipeline.py`) come from different pipelines, so each is tracked on its own: `python -m arb --lane sports` (unchanged paths, `data/paper/`, `data/arb/live.json`) and `python -m arb --lane nonsports` (`data/paper_nonsports/`, `data/arb/live_nonsports.json`), each starting with $100,000 per venue and the same paper rules as D11.9. A flag belongs to the nonsports lane when its `source` starts with `nonsports:`. The dashboard has a Sports / Non-sports switch; Live, Paper and Metrics show the selected lane. **Non-sports eligibility is the team's policy, unchanged:** `nonsports.flag` activates pairs the tier judge left `eligible` (or `eligible_capped`, impossible while `rare_probability`, `max_expected_loss_vs_edge` and `size_cap_minor` are null in `policy/settlement_risk.yaml`, so only Equivalent pairs trade), provided both markets are open in the current catalog, neither rules hash changed since the run, and the Kalshi market closes within **30 days** (non-sports markets would otherwise lock paper capital for months). No human gate: eligible pairs go active on the next hourly adapter run. The pipeline runs daily on the box at ≥ 09:00 UTC at full scope (`--live --all-queries`, every open non-sports Polymarket US event, judge concurrency 4), skipped when under 3 GB of memory is available (`scripts/refresh_loop.sh`).

---

## D12. League onboarding: every two-team binary-winner league (added 2026-12-02)

Plan and measurements: `candidates/sports/ONBOARDING_PLAN.md`. Agreed 2026-12-02:

1. **Scope: full-game, two-team, binary winner markets only.** Spreads, totals, props, futures, three-way soccer, player sports and field events stay out; the matcher still counts them in the run report ("recognised, not matched yet") so the next extension is visible.
2. **The schedule is not the missing input.** Kalshi milestones (`game_id`, `game_start_ms`, `yes_team_code`) and Polymarket US (`gameStartTime`, `event_teams`, `sportsMarketType`) already identify every game. Kalshi encodes the winner market identically in every competition checked (series `KX<LEAGUE>GAME`, scope `Game`); Polymarket US uses `{sport}_team_full_game_winner`. An outside schedule (ESPN) is used only as reference data for team aliases.
3. **Two loops.** Onboarding (`python -m candidates onboard <sport>/<league>`, `candidates/onboard.py`) runs once per league: discover the (competition, prefix) pair by scoring paired games, reconcile teams (code / display abbreviation, then ESPN location + nickname, then the judge's model for leftovers with confidence ≥ 0.8 written and every proposal reported), confirm the winner encoding, dry-run the matcher, write the league folder (`config.py`, `team_aliases.json`, `template_approvals.json`, `match.py`, `ONBOARDING.md`). The hourly loop (`candidates/sports/generic/run.py` through `scripts/refresh_loop.sh` `SPORTS_LEAGUES`) stays deterministic; no model call in candidate generation.
4. **The judge is unchanged.** Same payload, rubric, schema and per-template approvals; it only sees new leagues' template pairs.
5. **One human review per league:** the aliases and the competition/prefix choice in `ONBOARDING.md`, then the league is added to `SPORTS_LEAGUES` on the box.
6. **Onboarded 2026-12-02** (Nov 26 catalog, 7-day window), each with its `ONBOARDING.md`:
   - **NHL** (`hockey/nhl`): 44/44 Polymarket US games paired, all 32 teams by code, 88 winner pairs, **1 template pair**.
   - **Men's college basketball** (`basketball/cbb`): 178/183 Kalshi games paired, 356 winner pairs, 2 template pairs. 286 Kalshi teams: 253 by code, name match for most of the rest, 1 via ESPN, 1 via the model.
   - **Women's college basketball** (`basketball/wcbb`): 202/203 Kalshi games paired, 404 winner pairs, 1 template pair. Polymarket US codes differ from Kalshi's for most women's teams (78 by code), but school names match once the "(W)" tag is dropped; 3 aliases via ESPN, 4 via the model.
   - **College football** (`football/cfb`): built 2026-11-17, added to the loop now; no templates judged yet.
   Team resolution order in the tool: code / display abbreviation, then normalised school name, then ESPN, then the model. Still to come: MLB and WNBA when their seasons start; the discovery step also lists AHL, KHL, SHL and the Swiss league as pairable hockey leagues.
7. **Scale incident, 2026-12-03 00:53 UTC.** Activating the four leagues took the engine from 86 to 1,202 pairs (1,116 Kalshi + 642 Polymarket US markets). The Kalshi stream rebuilt a set over every book on every message (2,000 msg/s): 77% of one core, the event loop starved, the Polymarket US socket dropped on keepalive and then could not complete its handshake for 30+ minutes, and the frozen Polymarket books kept quoting (the Live tab showed 40c "edges" with 13-minute skews; the paper trader rejected them on skew). Fixes in `arb/books.py` / `arb/__main__.py`: pending-add sets instead of the per-message scan, books marked stale while a stream is disconnected (not tradeable until the next snapshot), spaced 100-slug Polymarket subscriptions, 30 s handshake timeout, coalesced update bursts. Open question carried forward: Polymarket US college books showed 20-30 s old transaction times during live games while Kalshi repriced; whether those resting quotes are fillable in play is unverified, so in-play college paper trades from Dec 2 are not evidence of edge.

---

## D13. Three paper books: execution realism without touching detection (added 2026-12-05)

Research, audit of the first 1,679 paper trades and the full mechanics: `arb/REALISTIC_ARBITRAGE_SCENERIOS.md`. Agreed 2026-12-05:

1. **The D11.9 book is an upper bound, not an estimate.** 99% of its trades were in play, fired when Kalshi repriced first and the Polymarket US quote lagged (stale-quote sniping). Every fill was assumed at the fire-time book with zero order latency; the same resting Polymarket order was "hit" repeatedly; the cumulative cap reset on every restart and was per pair although both winner markets of a game share one Polymarket market. The Kalshi account bled while the Polymarket account grew because the Kalshi leg was systematically the fresh (fair) price and the Polymarket leg the stale one.
2. **Delay the order, not the feed.** Realism is modelled on the execution side, with the live books: every fire becomes two independent FOK legs, each arriving after its venue's order latency (plus any exchange hold), filled against the book as it is at arrival or missed. No noise is added to market data.
3. **Three execution models run side by side on one detection stream** (`arb/execution.py`, `python -m arb --models instant,measured,hold3s`, default all three): `instant` (0 ms, the D11.9 book, `data/paper/`), `measured` (Kalshi 30 ms, Polymarket US 40 ms by default, drawn from `data/arb/latency.json` when `python -m arb latency` has written it; `data/paper/measured/`), `hold3s` (measured plus a 3,000 ms hold on the Polymarket leg, Polymarket global's documented in-play sports rule; `data/paper/hold3s/`). Each model has its own cash, caps, trades, `orders.jsonl` and state. Differences between the books are execution only.
4. **A stranded leg is hedged, never ignored.** One leg filled and the other missed: the filled leg is bought back on its own venue (the opposite side of the same market, live book) the moment the miss is known; the loss is booked as a trade of kind `hedged`. What the book cannot absorb stays `naked` at its worst case until Kalshi's result settles it. Both legs missed: counted, nothing booked.
5. **Liquidity is consumed once, per model, without mutating the shared books.** A model remembers what it took per (market, side, price) and subtracts it from later walks until the live level changes or 60 s pass. Detection uses the first model's view, so the same stale quote does not fire twice.
6. **Caps follow the position:** the $10,000 per-leg cumulative cap is per game (Kalshi event ticker) in the sports lane, per pair in the nonsports lane, and is rebuilt from the trade log at start, so a restart no longer resets it.
7. **Phase and quote survival are recorded.** Every trade carries `game_start_ms` / `phase` (pre_game, in_play) from the candidate set; every fire writes, per leg, how long the level it would hit kept quoting (`data/paper/survival.jsonl`, censored at 10 s). This is the calibration data for a fill-probability model.
8. **Dashboard:** Paper and Metrics have an `instant | measured | hold3s` switch, a Fill column (filled / hedged / naked) with arrival times, a strip comparing the three books (locked P&L, fill rate per venue, hedge losses, naked positions, pre-game vs in-play) and, in the headline, trades whose confirm latency exceeded 100 ms (engine starved) are shown separately. `logging.getLogger("httpx")` is at WARNING (the status poll wrote ~250 MB of log a day).
9. **Not modelled yet, in order:** order-acknowledgement latency from real (unfillable) orders; a live tiny FOK fill per venue to calibrate the fill rate; voids and refunds at settlement; orders in flight are lost on a restart (at most the 3 s hold window).

## D14. Human review in the sports lane, only where the judge is not sure (added 2026-12-08)

Mirrors the non-sports human review (nonsports/human.py), at the sports lane's unit of review: the **template pair**
(one Kalshi rules wording × one Polymarket US wording), so one decision settles every market pair that shares them.

1. **Who gets asked.** Only templates the judge could not settle: verdict `unsure`, confidence below 0.9, or an
   approved template whose opposite direction the judge left undecided while opposite-direction pairs wait at
   `needs_template_review`. Confident identical / not_identical verdicts are not shown for review (an "override"
   link stays available on every row for a model error someone spots). 17 templates on 2026-12-08.
2. **Decisions:** approve (both directions), approve same-direction only, reject, or hand back to the judge.
   Name and a note saying what was checked are required.
3. **Storage and effect.** `judge/human.py` writes the decision into the league's `template_approvals.json` as an
   ordinary entry with `reviewed_by = "human:<name>"`, keeping the model's verdict, reasoning and checklist under
   `llm`; every decision is also appended to `data/judge/human_decisions.jsonl`. Nothing downstream changed: the
   hourly candidates run marks the pairs auto_confirmed or template_rejected, `candidates.flag` activates them,
   and `python -m judge` never overwrites a human entry. The judge now merges human entries written during a run
   before it writes the file back (`merge_human`).
4. **Binding to the rules text.** The template_pair_id is a hash of both wordings, so a reworded rule is a new
   template the judge reviews afresh; a decision cannot outlive the text it was made on (the non-sports lane
   does the same with rules hashes).
5. **Dashboard:** a **Review** tab (sports lane) lists only the templates that need a person, one card each:
   Market 1 (Kalshi) and Market 2 (Polymarket US) with the live example per direction and the rules text, the
   direction(s) the pairs trade in, and the judge's question and reasoning. Two answers: **Identical** (approve;
   same-direction only when no opposite-direction pair exists on the template) or **Not identical** (reject). A
   decided card (shown with "show decided") has a "Hand back" button that restores the judge's verdict.
   `GET /api/judge/review` feeds the tab, `POST /api/judge/human` records a decision. The
   Judge tab keeps the "needs a person" filter, pill and per-template form for overrides. Trading picks a decision up
   at the next hourly refresh.
6. **Labelled set for later.** Each `human_decisions.jsonl` row keeps the model's full answer (verdict, confidence,
   reasoning, question, prompt version) next to the person's label in the model's own vocabulary, and every judge
   call's prompt and response is already in `data/judge/<set>/verdicts.jsonl`. `python -m judge.human export`
   joins the two into one JSONL ({messages, model_response, target, human}) so a judge model could be fine-tuned or
   evaluated on human-settled templates later. Not planned now; the data is simply kept (and mirrored to the laptop
   with the rest of `data/`).

## D15. Every sports bet type trades, with a small cap on everything but the winner (added 2026-12-08)

Until today each league config's `BETS` kept only full-game winners (the 2026-11-25 scope decision); the matcher and
the judge already covered every bet type, so the other templates were judged but never traded. Decided 2026-12-08:

1. **Scope.** `BETS = None` in the NFL, NBA and CFB configs: every bet type the matcher recognises (spreads, totals,
   team totals, half and quarter markets, player props, first touchdown, race-to) flows to candidate_pairs. The
   other leagues only have winner markets. On 2026-12-08 this adds about 2,300 pairs on templates the judge had
   already approved, with 825 more waiting for a person and 1,325 rejected.
2. **Same gates as before.** A pair trades only when its template is approved: by the judge with a confident
   identical verdict, or by a person in the Review tab. A person's Identical covers every pair on the template
   (the rules text is the same for all of them) and reaches trading at the next hourly refresh; the Review card
   now says so. Unsure stays untraded; not identical never trades.
3. **Cap on non-winner bets.** `candidates.flag` writes `cap=250` into the flag note of every pair whose bet type
   is not the full-game winner; the engine already honours it (per leg per trade and cumulative per pair). A
   changed cap rewrites the flag so the engine picks it up within 60 s. Winners keep the engine's own caps.
   Reason: thinner books and rules the judge was less sure about; a wrong template is limited to small money.
4. **Known limit.** Paper settlement uses Kalshi's result for both legs, so a wrongly approved template is not
   visible in paper P&L. Prop rules (player did not play, stat corrections, pushes) are where that risk lives,
   which is why the cap is small and why the Review tab asks the reviewer to read the full rules text.
5. **Reporting.** `/api/metrics` splits trades by bet type (`by.bet`, from the flag note), so winners and the newly
   enabled bets can be reported separately; the three paper books were not reset. The Metrics tab shows only the
   fill, direction and league tables (the phase, regime, bet-type, day and game tables were dropped as clutter on
   2026-12-08; the data is still in the API).
6. **Polymarket US subscriptions.** Going live added 2,653 Polymarket US markets at once and the exchange answered
   "max subscriptions per connection reached" past about 1,000 markets on one WebSocket. `arb/books.py` now
   spreads markets over one connection per 900 (`PolyusStreams`); a dropped connection stales only its own books.

## D16. Non-sports human review per template, on the dashboard, with a labelled set (added 2026-12-08)

The sports lane's D14 brought to the non-sports lane. Non-sports markets recur like sports templates do: a Bitcoin
strike ladder, the weekly gas price, every monthly Treasury yield, both parties of one race carry the same two
rulebooks with only numbers, dates and month names changed. On 2026-12-08 the latest run held 198 pairs for a
person; they fall into about 100 such families.

1. **Template key** (`nonsports/templates.py`): a hash of both rulebooks with numbers, dates, clock times, month
   and weekday names replaced (`candidates.common.rules_template`, the matcher's grouping key) plus the
   relationship. Computed from a run's frozen catalog and cached in `<run>/template_keys.json`, so runs reviewed
   before today get keys too; `match_review` also writes it into each review row. A reworded rule, a new source or
   the other direction is a new template.
2. **One decision per template** (`nonsports/human.py`, `nonsports/flag.py`): a person's decision records the
   template key and covers every pair of the run with the same two wordings, and every later pair with the same
   wordings, so a renewed ladder or next month's market needs no second look. A reworded rule is a new template, so
   a decision cannot outlive the text it was made on. Rows written before today (no key) still bind to one pair
   through both rules hashes. New decision `defer` hands a template back to the reviewer. The flag note carries
   `template=<key>`.
3. **Review tab (non-sports lane)**: mirrors the sports one. One card per held template: Market 1 (Kalshi) and
   Market 2 (Polymarket US) with the rules text from the run's frozen catalog, the sibling markets the decision
   will cover, the reviewer's reason and findings. **Identical** approves with the lane's $1,000 per-pair cap (every
   held pair carries at least a Material finding), **Not identical** rejects; a decided card has **Hand back**.
   `GET /api/nonsports/queue` feeds it; `POST /api/nonsports/human` records (unchanged route, now template-scoped
   unless the body says `scope = "pair"`). The per-pair form in Pairs & reviews stays, also template-scoped, and
   says how many pairs it covers.
4. **Labelled set.** Each decision row keeps the reviewer's record at decision time (decision, tier, findings,
   reasoning, checklist) under `llm` and the person's label in the reviewer's vocabulary under `label`.
   `python -m nonsports.human export [out.jsonl]` joins the decisions in force with the run's frozen rulebooks and
   titles: one row per pair a decision covers ({input, model_response, target, human}, `via` pair or template),
   default `data/match_review/labelled.jsonl`. The prompt is not stored per pair (responses are cached by prompt
   hash), so `messages` is null; the rulebooks are the input.
5. **What this does not do.** The reviewer still runs one model call per event pair per run (unchanged events hit
   the response cache); a renewed ladder is re-reviewed by the model before a person's template decision applies to
   it. Skipping the call for a known template would need a code matcher that pairs new markets by strike and date,
   as the sports lane has. The daily run has failed since 2026-12-07 on the dead OpenAI key; until it is replaced
   the lane trades the 2026-12-06 review set and the Review tab shows that run's held templates.

---

## Open items (to verify before or during build)

- [x] Polymarket US max page size: 500. The book has an exchange timestamp (`transactTime`). BBO path: `/v1/markets/{slug}/bbo`.
- [ ] Polymarket US: a Markets WebSocket exists (`docs.polymarket.us/api-reference/websocket/markets`). Auth and message format not yet checked. Also check whether market `id` stays fixed when a slug is edited.
- [x] Kalshi series fee fields: `fee_type` (`quadratic`, `quadratic_with_maker_fees`, `quadratic_with_combo_maker_fees`), `fee_multiplier`. `GET /series` returns all ~15.8k series in one call. Endpoint costs: default 10 tokens.
- [x] Kalshi fee formula: taker 0.07, maker 0.0175, see D6 (PDF effective 2026-07-07).
- [ ] Polymarket US: is the fee charged Θ = 0.0695 (API program) or the market's `feeCoefficient = 0.095`? Verify with one small real order on each platform and read the fee from the fill.
- [x] API keys (verified 2026-11-25 with `python -m collector auth`, see `collector/auth.py`). Kalshi: key ID + Ed25519 private key (RSA also accepted); signed `GET /portfolio/balance` returns 200. Polymarket US: key ID + Ed25519 secret; authenticated endpoints are on `https://api.polymarket.us` (public market data stays on `gateway.polymarket.us`); signed `GET /v1/account/balances` returns 200. `.env`: `KALSHI_KEY_ID`, `KALSHI_API`, `POLYMARKET_API`, `SECRET_POLY`.
- [ ] Both WebSockets **require authentication on the handshake**, even for public channels (Kalshi `orderbook_delta` / `ticker`; Polymarket US `wss://api.polymarket.us/v1/ws/markets`, full books, ≤100 markets per subscription). Not wired into the collector yet; the collector still polls public REST unauthenticated.
- [ ] Kalshi rate limits (docs): signed requests use the account Read budget (Basic 200 tokens/s ≈ 20 req/s); unauthenticated requests have a separate, undocumented limit (measured ~4–5 req/s). Polymarket US: 25 req/s per IP either way. Switch the Kalshi sweep to signed requests when the flagged list grows.
- [x] Polymarket US URL: `https://polymarket.us/event/{event_slug}` (confirmed 200). Kalshi URL: `https://kalshi.com/markets/{series_ticker}` (unconfirmed; kalshi.com blocks automated fetches).
- [ ] Final status/result for markets that leave the open list: use Kalshi `min_updated_ts` and Polymarket US `/v1/markets/{slug}/settlement`. Not built yet.
- [ ] Skew threshold for D7.4, set from measured latency.
- [ ] Mapping from each raw status to `status_canonical`.
- [ ] Data workstream ownership: Colin leads in the project plan. Confirm who builds this collector.
