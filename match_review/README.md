# Match review: one call per event pair

Replaces three LLM steps for non-sports (proposer, outcome-verifier reading, tier judge) with one call per
event pair, followed by code checks. Website rules only; no product-terms PDFs.

```
embeddings (top-3 candidates per query event)
  → one call: readings, per-pair checklist, scoped divergences, a label for every sentence, relationship last
  → code: Leo's ID/shape checks, every sentence labelled, citations real, strike/date/side compared exactly
  → decision (policy/match_review.yaml): rejected / unsure / approved / approved_with_exceptional
  → search agent for each exceptional risk (LLM + web search, once per clause, cached 90 days):
      upper-bound probability ≤ 1% → approved (capped); 1-10% → approved (capped) with risk=<p>, and the paper
      trader fires only when the edge per contract is above p; above 10% → unsure; cannot estimate → approved (capped)
  → fact check for ordinary divergences that could only happen in a past period (did_not_happen with a trusted
      source → approved, capped)
  → second look for approved pairs (holds only if it rejects the pair; unsure or missing is recorded)
  → run folder in the layout nonsports/flag.py reads
```

## Divergence scopes (the sports judge's labels)

| Scope | Meaning | Decision |
|---|---|---|
| ordinary | the legs split in a normal course of events (announcement vs departure; different date, strike, measure) | rejected |
| exceptional | they split only if something unusual happens (postponement, outage, revision, exact boundary) | approved, capped, recorded; held if on the watch list |
| informational | no payout changes | note |

Code also rejects a pair when the readings show different thresholds or dates, and holds it when the YES side is
not stated, a threshold or date appears on one side only, or units differ.

## Commands

```bash
python -m match_review prompt   --candidates data/embeddings/candidates.json            # first prompt, no call
python -m match_review run      --candidates data/embeddings/candidates.json --max-queries 20
python -m match_review evaluate                                                         # recall on known divergences
python -m nonsports.flag --run data/match_review_runs/run-<id> --dry-run                # what the adapter would activate
```

A standalone `run` goes to `data/match_review_runs/`, not `data/non_sports_runs/`, so the hourly adapter never
picks it up by itself; the daily pipeline run does go to `data/non_sports_runs/` (below). Answers are cached in `data/match_review/responses.sqlite3` by a hash of the model, prompt version, schema
and input, so a rerun only calls for new or changed events.

## Reused, not changed

- Leo: `proposer.contract` (input), `proposer.adapter` (reading candidates.json), `proposer.validate` (ID and shape
  checks), `proposer.llm` (error types and transient-error rule), `proposer.response.Relationship`.
- Stefan: `collector.schemas.MATCH_FLAGS`, the run-folder layout of `nonsports/flag.py`, the scope labels of
  `judge/core.py`.
- Ours: `judge.rules_checks.passages` (sentences), `judge.core.openai_client` (key loading).

## In the daily pipeline (since 2026-12-04)

- `python -m judge pipeline` runs this review by default (`--engine combined`): embeddings, then
  `python -m match_review run --run-dir <run folder>`, so the run lands in `data/non_sports_runs/run-*` next to the
  frozen catalog and shows on the dashboard's Runs tab. `--engine proposer` (or `NONSPORTS_ENGINE=proposer` in
  `scripts/refresh_loop.sh`) runs the earlier proposer -> tier judge.
- `nonsports.flag` writes `cap=<size_cap>` into the flag note of approved_with_exceptional pairs; `arb/paper.py` reads it
  and holds that pair to the cap per leg, per trade and cumulative. Not enforced yet: `caps.per_trade_usd` (250) and
  `caps.per_clause_usd` (a running total per clause key across pairs).

## Search agent (`search.py`)

For every exceptional risk of a pair that would otherwise be approved, one call with the Responses API web-search
tool answers: how often has this happened (occurrences, out of how many, over what period, with source URLs), and a
cautious upper-bound probability within one market's horizon. No sources or no valid number → cannot_estimate. A
failed call counts as cannot_estimate and is recorded. Answers are keyed by the clause key (the cited rule sentences
with numbers removed) and the horizon bucket, so one search covers every pair, ladder and meeting with that clause.
Decisions (Riddhi): threshold 1%, cannot estimate → approve with the cap (2026-12-02); edge-aware up to 10% (2026-12-04).
The agent gets today's date and first checks whether this instance is already settled by known facts.
`--no-search` skips it and the fact check.

Example (live, 2026-12-02): "FOMC meeting postponed" → 2 of ~380 scheduled meetings since 1978 (Fed archive memos)
→ upper bound 0.8% → approved, capped.

## Known limits

- Website text only: rules that exist only in the PDFs are not read.
- Exceptional risks are accepted, not measured; check them against settlements.
- Very large events (long strike ladders) make long answers; split them if a response comes back incomplete.
- Caps in the policy are proposed starting values, not calibrated.
- Search estimates are only as good as the history found online; rounding-window cases often come back
  cannot_estimate (no countable history) even though the window is tiny. A code calculation from volatility
  would answer those without a search.
