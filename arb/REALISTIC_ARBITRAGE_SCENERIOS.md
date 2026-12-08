# Realistic arbitrage scenarios: three paper books from one detection stream

Status: decided 2026-12-05, recorded as DECISIONS.md D13. Built in `arb/execution.py` (execution models, per-model
portfolios), `arb/paper.py` (one detection stream feeding every model), the dashboard's Paper and Metrics tabs
(model switch and a side-by-side strip). Read with [DECISIONS.md](../DECISIONS.md) D11 (execution rules) and D12.7
(the scale incident).

This document is written for the team and for the research paper: what we found wrong with the first paper
trader, what we read about how comparable projects simulate execution, and exactly how the paper trader now works.

## 1. Why the first paper book could not be trusted

The first version (D11.9, 2026-11-26 to 2026-12-05) fired 20 ms after detecting an edge and booked the fill
against the books that triggered the detection. Audit of its 1,679 trades (2026-12-05, laptop mirror of the box):

| Finding | Measurement |
|---|---|
| Paper P&L cannot lose by construction | settlement uses Kalshi's result for both legs; settled equals locked on all 1,561 settled trades |
| It is an in-play strategy | 1,653 of 1,679 trades and $8,589 of $8,627 locked P&L fired after kickoff |
| It is stale-quote sniping | in 56% of P&L the two venues disagreed by more than 5¢ on the same event at fire; Polymarket was the venue further from the final result in 77% of P&L |
| The Kalshi leg is the losing side | Kalshi leg won 40% of trades although it was the cheaper leg in 57%; a Kalshi leg bought at 50–65¢ won 38% of the time, the matching Polymarket leg bought at 35–50¢ won 67% |
| Leg risk is adverse | the Kalshi leg on its own lost $21.27 per trade against $5.36 locked; one Polymarket miss in five erases all profit |
| Liquidity was counted more than once | 108 trades ($552) re-filled the same resting Polymarket order within 60 s after a full-book snapshot restored it |
| Limits leaked | two Kalshi markets per game pair with one Polymarket market, so the $10k pair cap was $20k per game |
| Some fills were booked on frozen books | 169 trades ($1,350) fired during the 2026-12-03 CPU saturation, 49 with confirm latencies of 100 ms to 5 s |

The venue-level numbers explain what the team saw on the dashboard: the Kalshi account fell steadily and the
Polymarket account rose. That is not a bookkeeping error. The edge appears when Kalshi has just repriced a side
down and Polymarket has not; we buy the falling side on Kalshi and the stale side on Polymarket, so Kalshi holds
the losing leg almost every time. In a real account the cash migrates and has to be moved back; in a real fill the
Polymarket leg is the one most likely to miss, leaving us with the losing leg.

## 2. What comparable work does (research, 2026-12-04/05)

### 2.1 Cross-venue prediction-market arbitrage

| Source | What was measured | Result that matters to us |
|---|---|---|
| Pantera Research, Kalshi vs Polymarket, every 2025 NFL game (282 per venue) | onset of repricing on large moves, trade-level data | **Kalshi leads about 80% of large moves, median lead 7 s.** Polymarket (global) applies a ~3 s delay to marketable orders in live sports; Kalshi has no explicit delay |
| UCLA, Polymarket NBA, 173 games, 75M book snapshots (arXiv 2605.00864) | executable top-of-book arbitrage, $100 cap, zero fees | 7 single-market in-game episodes in a month, median life 3.6 s; 77% of combinatorial episodes could not fill $100, average fillable size 14.8 shares; all post-game "arbs" were dead quotes; liquidity counted once per episode "to avoid assuming regenerating liquidity" |
| TUM, executable arbitrage on Polymarket (arXiv 2608.00666) | depth walk after every book update, all-taker fees | $39M of naive mispricing became $1.1M of realised profit; CLOB violation episodes have a 16 s median life; median profit per conversion fell from $1 (2024) to $0.08 (2026) |
| TUM, law of one price across 10 venues incl. Kalshi (arXiv 2601.01706) | execution-adjusted parity, non-sports, 1-hour persistence | persistent 2–4% gaps exist because capital is locked to resolution and resolution rules differ; latency and fill risk not modelled |
| Zenhodl, Kalshi vs Polymarket MLB, 3 days, 30 s sampling | top-of-book cross spread | median quoted cross-spread −1¢; 92.8% of the rare >3¢ windows gone by the next sample; 10–37¢ gaps were lag artifacts |

Reading: durable cross-venue gaps are pre-game or non-sports and exist because someone must lock capital. In-play
gaps are short, and the only question is who wins the race to the stale quote.

### 2.2 Latency arbitrage and stale quotes

- Aquilina, Budish and O'Neill (BIS WP 955), from exchange message data that includes failed cancels and failed
  takes: races happen about once a minute per symbol, last 5–10 µs, and a handful of fast takers win the large
  majority. The prize per race is about half a tick. The mechanism is ours: a public signal (Kalshi repricing)
  makes a resting Polymarket quote stale, and the taker's order races the maker's cancel.
- Rosenbaum, Souilmi and Noble, "Bridging the Reality Gap in LOB Simulation" (arXiv 2603.24137): a strategy's
  marketable order fills for certain only if the next book event arrives later than the strategy's own round trip;
  otherwise it is in a race and fills with a probability that must be calibrated from missed-order data.
- Venues treat in-play sniping as an attack. Polymarket (global) holds every marketable order on configured sports
  markets in a delay window (documented 3 s; 1 s tested on NBA and MLB); the order cannot be cancelled during the
  hold and is re-validated and matched against the book as it stands at the end. Betfair has delayed in-play
  placements since launch (1–5 s by sport) so makers can pull quotes first. Crypto.com added a 3 s delay for
  non-market-makers in December 2025. Kalshi filed for order delays with the CFTC in December 2025; we found no
  record of it taking effect. **Polymarket US (the venue we trade) documents no delay**; its order lifecycle has a
  Pending state, so the only way to know is to measure.

### 2.3 How practitioners make paper fills honest

The same rules recur in hftbacktest, the Betfair automation community, the Polymarket shadow-mode guides and the
arbpercept replay project:

1. **Three latencies, measured.** Feed latency, order entry latency, order response latency, per venue.
   hftbacktest records them by regularly submitting unfillable orders and cancelling them, then replays the
   recorded samples ("the best approach is to gather your own order latencies").
2. **Fill against the book at arrival.** The order is created at fire time but evaluated against the book as it
   stands at fire time plus entry latency plus any exchange hold. Betfair traders "price at t plus delay".
3. **Price the miss.** arbpercept's expected value per trigger is q·(edge − fees) + (1 − q)·L, where q is the
   chance both legs fill and L the measured average loss when one leg fills and is unwound. Its naive backtest went
   from +$228/day at 1 ms latency to −$1,074 at 10 ms and −$2,557 at 50 ms. The authors list what had inflated their
   earlier numbers: quotes frozen by a network outage, one-way position accumulation on one venue, inventory
   accounting. We had all three.
4. **Liquidity is consumed once.** No refills of a resting order the simulation already took.
5. **Shadow before live, with a gate.** Run against live quotes without sending orders; promote only past a
   threshold (the published rules of thumb: at least 50 trades, fill rate at least 60%). Known shadow bugs: shadow
   fills counted as real, limit prices ignored, the shadow never moving the book.

## 3. What we learned

1. The number that decides whether this strategy works is the **Polymarket fill rate on stale in-play quotes**,
   not the edge size. Break-even is about an 80% fill rate (one miss in five).
2. **Random lag on the order book is the wrong knob.** Delaying the feed changes which edges we see, but the fill
   would still be evaluated against the stale book that triggered it. The miss has to come from the book moving
   between fire and arrival, which only a delayed order checked against the live book captures.
3. Our own stream already measures the quantity we need: how long a stale Polymarket quote survives after Kalshi
   moves. Recorded at millisecond resolution it is a survival curve, and the fill probability at any latency is
   read off it.
4. Reported P&L must be split: pre-game vs in-play, and trades fired while the engine was degraded must be
   excluded.

## 4. Decision: three paper books from one detection stream

Detection is unchanged (D11.9: edge after both taker fees, skew ≤ 150 ms, both markets tradeable, 20 ms
persistence). Every fire is handed to three **execution models**. Each model keeps its own cash, positions, trades
and state, so differences between the books are execution only, never signal.

| Book | Kalshi order latency | Polymarket US order latency | Exchange hold | Files |
|---|---|---|---|---|
| `instant` | 0 | 0 | 0 | `data/paper/` (the original book, continuity with D11.9) |
| `measured` | drawn from recorded samples, default 30 ms | drawn from recorded samples, default 40 ms | 0 | `data/paper/measured/` |
| `hold3s` | as measured | as measured | 3,000 ms on the Polymarket leg (Polymarket-global sports rule) | `data/paper/hold3s/` |

Defaults come from HTTPS round trips measured from the box on 2026-12-05 (Kalshi 25 ms median, Polymarket US 37 ms
median, 10 samples each) rounded up; they are a floor, not an order acknowledgement time. `python -m arb latency`
records signed round trips to both venues into `data/arb/latency.json`; when that file exists the measured models
draw each order's latency from it. Order-based measurement (unfillable post-and-cancel) needs real API orders and
is a separate, approved step.

Mechanics per model, per fire:

1. **Two independent legs.** Each leg is an FOK order for the fire-time quantity at a limit equal to the worst
   (highest) level the fire-time walk touched on that leg, which is where a real limit order would be placed (a
   limit at the average price would miss its own fill whenever the walk crossed more than one level). Each arrives
   at fire time + its venue's latency (+ hold). The engine does not cancel the second leg when the first misses:
   on Polymarket a pending order cannot be cancelled during the hold, and on Kalshi the order has already landed.
2. **Fill at arrival.** At arrival the leg's live book is re-walked. If the full quantity is available at or below
   the limit and the market is still tradeable, the leg fills at the arrival-time average price; otherwise it
   misses (FOK). Nothing about the fire-time book is reused.
3. **Both fill:** a trade, as before, with arrival prices.
   **One fills, one misses:** the filled leg is hedged on its own venue the moment the miss is known, by buying the
   opposite side of the same market from that venue's live book (D11.5). The loss is booked as a trade of kind
   `hedged`. Depth that cannot be hedged stays as a `naked` position, carried at its worst case until settlement.
   **Both miss:** counted, nothing booked.
4. **Liquidity is consumed once.** Each model remembers the quantity it took per market, side and price. A later
   walk subtracts it until the live book shows that level changed, or 60 s pass. The shared in-memory books are no
   longer mutated by paper fills.
5. **Caps per game, not per pair.** The $10,000 per-leg cumulative cap applies to the game (the Kalshi event
   ticker), because the two Kalshi markets of a game pair with the same Polymarket market and are the same
   position.
6. **Pre-game or in-play** is recorded on every trade (`game_start_ms`, `phase`) from the candidate set's
   `event_time_ms`.
7. **Quote survival** is recorded for every fire (`data/paper/survival.jsonl`): for each leg, milliseconds until
   the level we would have hit changed, censored at 10 s. This is the calibration data for the race model.

Settlement is unchanged (Kalshi result settles both legs; a tie pays $0.50 per leg) and runs over every model's
trades. A `naked` position settles like a single leg.

Files and operation:

- Per model: `trades.jsonl` (every booked trade, `kind` = filled / hedged / naked, `model`, `cap_key`, `phase`,
  both legs with `limit_c`, `arrive_ms`, `filled_ms`), `orders.jsonl` (every completed order, filled or not: the
  fill-rate data), `state.json` (cash, equity, `fills` counters, the model's latency settings).
- Per lane: `edges.jsonl`, `vanished.jsonl`, `survival.jsonl`; `data/arb/live.json` carries a `models` summary.
- `python -m arb` runs all three models (`--models` to pick; `--latency-k-ms`, `--latency-p-ms`, `--hold-ms` to
  override the defaults). `python -m arb latency --n 20` measures signed round trips and writes
  `data/arb/latency.json`; the sampled models pick it up at the next start.
- The existing `data/paper/` book continues as `instant`: its trades, cash and counters load unchanged, and the
  per-game cap is rebuilt from the trade log at start. The measured books start at $100,000 per venue from the
  moment the new code runs, so comparisons are fair only from that time on (`compare` on the Metrics tab shows
  each book's own trade count). Orders in flight when the process restarts are lost (at most the 3 s hold window).

## 5. How to read the dashboard

- **Paper tab:** a switch `instant | measured | hold3s`. Same table as before plus a Fill column (`filled`,
  `hedged`, `naked`) and the arrival times of each leg.
- **Metrics tab:** the same switch, plus a strip at the top comparing the three books on locked P&L, fill rate per
  venue, hedge losses and trades, and a split by phase (pre-game / in-play). Trades with a confirm latency over 100
  ms (engine degraded) are shown separately and excluded from the headline.

What to expect: `instant` is the upper bound from D11.9. `measured` shows what a box in Ohio with no exchange hold
would capture if the Polymarket stale quote is still there 40 ms later. `hold3s` shows what is left if Polymarket
US ever applies the same 3 s in-play hold as Polymarket global, which from the Pantera lead-lag numbers should be
close to nothing.

## 6. What this still does not model, and the next steps

- The maker's reaction to **our** order. A shadow fill never moves the book and never provokes a cancel; the race
  probability has to come from live data. One small live FOK per venue on an in-play college game is the single
  most informative experiment left (D11.4 also needs it for the fee schedule).
- Order acknowledgement latency on each venue (the `latency` subcommand measures signed HTTPS round trips, not
  order placement).
- Queue position for resting orders: not needed while every leg is a taker.
- Kalshi's filed order delay, if it is ever switched on.

## Sources

- Pantera Research Lab, "The Super Bowl of Prediction Markets: Kalshi and Polymarket's Battle for Price vs Liquidity" (2026-02-05): https://panteraresearchlab.xyz/research/the-super-bowl-of-prediction-markets-kalshi-and-polymarkets-battle-for-price-vs-liquidity/
- Yang, Cheng, Zou, "Arbitrage Analysis in Polymarket NBA Markets" (arXiv 2605.00864): https://arxiv.org/html/2605.00864v1
- Gebele, Mutzel, Matthes, "Executable Arbitrage and Market Efficiency in Prediction Markets" (arXiv 2608.00666): https://arxiv.org/pdf/2608.00666
- Gebele, Matthes, "Semantic Non-Fungibility and Violations of the Law of One Price in Prediction Markets" (arXiv 2601.01706): https://arxiv.org/html/2601.01706v1
- Aquilina, Budish, O'Neill, "Quantifying the High-Frequency Trading Arms Race" (BIS Working Paper 955): https://www.bis.org/publ/work955.pdf
- Rosenbaum, Souilmi, Noble, "Bridging the Reality Gap in Limit Order Book Simulation" (arXiv 2603.24137): https://arxiv.org/html/2603.24137v1
- Zenhodl, "Are There Free Arbitrages Between Polymarket and Kalshi? We Checked": https://zenhodl.net/blog/polymarket-kalshi-cross-venue-arbitrage
- Polymarket order lifecycle (taker delay, sports game delay): https://docs.polymarket.com/concepts/order-lifecycle ; market `secondsDelay`: https://docs.polymarket.com/market-data/market-details.md ; help centre, sports 3 s delay: https://help.polymarket.com/en/articles/13364444-limit-orders
- Polymarket US order management (no delay documented): https://docs.polymarket.us/trader-guide/order-management.md
- Orcas Capital, "Measuring a speed bump": https://www.orcas.capital/research/measuring-a-speed-bump
- Betfair in-play delay: https://support.developer.betfair.com/hc/en-us/articles/360002825652-Why-do-you-have-a-delay-on-placing-bets-on-a-market-that-is-in-play ; Pauling, "Exchange Betting - Bet Delay Mechanics": https://betcode.substack.com/p/exchange-betting-bet-delay-mechanics
- Crypto.com 3 s retail delay (2025-12-11): https://www.yogonet.com/international/news/2025/12/11/116729-cryptocom-implements-a-threesecond-delay-for-retail-users-in-its-sports-eventbetting-market ; Kalshi CFTC delay filing (2025-12-09): https://gambling911.com/prediction-markets/kalshi-delay-implementation-on-order-executions-120925
- hftbacktest latency models and order latency data: https://hftbacktest.readthedocs.io/en/latest/latency_models.html , https://hftbacktest.readthedocs.io/en/latest/tutorials/Order%20Latency%20Data.html , order fill: https://hftbacktest.readthedocs.io/en/latest/order_fill.html
- arbpercept, latency-aware cross-exchange arbitrage replay: https://github.com/Mqhnish/arbpercept
- Shadow-mode practice: https://polybot.cryptuon.com/guides/shadow-mode/ , https://github.com/gepappas98/polymarket-quant-bot-lite/pull/12
