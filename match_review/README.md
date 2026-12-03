# Match review: one call per event pair

Replaces three LLM steps for non-sports (proposer, outcome-verifier reading, tier judge) with one call per
event pair, followed by code checks. Website rules only; no product-terms PDFs.

```
embeddings (top-3 candidates per query event)
  → one call: readings, per-pair checklist, scoped divergences, a label for every sentence, relationship last
  → code: Leo's ID/shape checks, every sentence labelled, citations real, strike/date/side compared exactly
  → decision (policy/match_review.yaml): rejected / unsure / approved / approved_with_exceptional
  → search agent for each exceptional risk (LLM + web search, once per clause, cached 90 days):
      upper-bound probability ≤ 1% → stays approved (capped); above → unsure; cannot estimate → approved (capped)
  → second look for approved pairs (disagreement → unsure)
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

Runs go to `data/match_review_runs/`, not `data/non_sports_runs/`, so the hourly adapter never picks one up by
itself. Answers are cached in `data/match_review/responses.sqlite3` by a hash of the model, prompt version, schema
and input, so a rerun only calls for new or changed events.

## Reused, not changed

- Leo: `proposer.contract` (input), `proposer.adapter` (reading candidates.json), `proposer.validate` (ID and shape
  checks), `proposer.llm` (error types and transient-error rule), `proposer.response.Relationship`.
- Stefan: `collector.schemas.MATCH_FLAGS`, the run-folder layout of `nonsports/flag.py`, the scope labels of
  `judge/core.py`.
- Ours: `judge.rules_checks.passages` (sentences), `judge.core.openai_client` (key loading).

## For Stefan (not done here, his code)

- `arb/paper.py` reads one fixed cap. Approved-with-exceptional pairs carry `size_cap` (per pair) and `clause_keys`
  plus `caps.per_trade_usd` / `caps.per_clause_usd` in reviews.json; the per-clause cap needs a running total per
  key in the paper trader.
- `judge/pipeline.py`: an `--engine combined` switch would call `python -m match_review run` instead of the
  proposer + tier judge.

## Search agent (`search.py`)

For every exceptional risk of a pair that would otherwise be approved, one call with the Responses API web-search
tool answers: how often has this happened (occurrences, out of how many, over what period, with source URLs), and a
cautious upper-bound probability within one market's horizon. No sources or no valid number → cannot_estimate. A
failed call counts as cannot_estimate and is recorded. Answers are keyed by the clause key (the cited rule sentences
with numbers removed) and the horizon bucket, so one search covers every pair, ladder and meeting with that clause.
Decisions (Riddhi, 2026-12-02): threshold 1%; cannot estimate → approve with the cap. `--no-search` skips it.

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
