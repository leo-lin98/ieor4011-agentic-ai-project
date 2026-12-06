# Historical candidate-conditioned evaluation

This separate benchmark compares a Kalshi contract with the complete frozen set of **international Polymarket** candidates. The operational proposer accepts venue-ordered event pairs and POLYUS-specific leg identities; it cannot represent this task without changing their meaning. `model.py` supplies a separate set-valued prompt and adapter. It sends the operational proposer market fields (`market_uid`, `market_title`, `yes_means`, `rules`, `close_time_ms`), including available event descriptions and settlement-source names. The candidate set can span multiple events, so associated event titles and categories are supplied separately with their market IDs instead of inventing a single event. International YES meaning is set to its question only when captured outcomes explicitly say Yes and No. Polymarket end dates are mapped to close time as in the operational collector. Unavailable fields remain null. The task prompt and set-valued output still differ from the operational proposer and it is not a direct production-proposer benchmark. Results are not live retrieval recall, trading profitability, settlement risk, or a comparison against the operational proposer without qualification. An empty label means no labeled answer among the supplied candidates.

## Source and provenance

The source is [AgenticsFintekColumbia/cross-platform-pm-arbitrage](https://github.com/AgenticsFintekColumbia/cross-platform-pm-arbitrage), commit `6779f4b0d439d8ee0f85924457a6225d7f99d072`. The source's `LICENSE` at that commit is **empty**; it does not grant an identifiable license. The upstream files and their derivatives are therefore kept in ignored local directories rather than redistributed here. Obtain any additional permission necessary for redistribution from their owner. The original paths and SHA-256 digests are pinned in `__main__.py`; ingestion refuses changed files. Keep the empty license alongside the local original files.

From the repository root, obtain and verify the files (the checkout is read-only for this task):

```bash
git clone https://github.com/AgenticsFintekColumbia/cross-platform-pm-arbitrage.git /tmp/historical-pm-source
git -C /tmp/historical-pm-source checkout 6779f4b0d439d8ee0f85924457a6225d7f99d072
mkdir -p evaluation/historical/source
cp /tmp/historical-pm-source/LICENSE /tmp/historical-pm-source/data/{MarketMatchCheck_sample_labeled.json,CandidateMatchesAll.json,OpenAIResponses_gpt-4.1.json,OpenAIResponses_gpt-4o-2024-08-06.json} evaluation/historical/source/
python -m evaluation.historical ingest
python -m evaluation.historical baselines
```

The join produces separate `work/inputs.json` and `work/labels.json`; labels and upstream predictions never enter the model prompt. `work/ingestion.json` records counts, candidate order, duplicate IDs, missing text, join failures, and out-of-set labels. IDs are strings internally to preserve exact identity. The checked dataset has 300 cases, 142 positive, 158 empty, 2,834 candidate entries and 1,148 distinct IDs. Baselines reproduce 210/300 and 179/300; one GPT-4o response repeats an ID; the duplicate is reported and set equality uses each ID once. The per-case results are in ignored `work/baseline-*.json`.

## Evidence capture and coverage

The 2026-12-01 collection summary is in [results/coverage.md](results/coverage.md), with [pilot traces](results/pilot.md) and [baseline totals](results/baselines.json). Raw captures, the per-market manifest and the full fixture remain in the ignored local `work/` directory.

```bash
python -m evaluation.historical retrieve --pilot
python -m evaluation.historical retrieve --delay 0.3
python -m evaluation.historical coverage
```

The pilot selects empty, one-leg, multi-leg and large candidate sets; inspect the raw text, IDs and market status to ensure both open and settled examples are represented. The collector queries Kalshi's public market endpoint, falling back to its historical endpoint on 404, and records the historical cutoff. It uses Gamma market-by-ID for each unique international candidate, including closed markets. Calls use two workers with a delay, bounded retries and exponential backoff. Run again to resume; `--refresh` records new versions. Raw response bytes, status, request URL, UTC time, returned ID, SHA-256 and errors are captured under `work/raw`. No credentials are used. Captures from the initial collection record the final attempt per endpoint; captures made by the current collector also retain individual retry attempts. A full run may take several minutes. `--limit N` limits cases, not distinct candidates. A coverage report can be generated while capture is incomplete; `not_requested` is distinct from a failure.

Collect event-level context after the market evidence:

```bash
python -m evaluation.historical retrieve-events --pilot
python -m evaluation.historical retrieve-events
python -m evaluation.historical coverage
python -m evaluation.historical export-inputs --output evaluation/historical/work/model-inputs.json
```

Kalshi events are fetched by their returned event ticker; Polymarket parent events are obtained in ID-validated batches using the Gamma markets list endpoint with `closed=any`. Raw responses are stored separately and successful calls are reused. `work/event-context.json` retains every market-to-event association, response hash and retrieval time; `work/event-coverage.json` summarizes missing fields. In the 2026-12-01 collection, all 161 distinct Kalshi events returned titles, categories and settlement sources. All 1,148 Polymarket markets returned a parent event title, 1,147 an event description and 10 an event category. These are present-day API captures, not verified contemporary snapshots. Review event descriptions for later information or settlement outcomes before a rules-aware run.

`work/manifest.json` indexes market captures, hashes, timestamps and errors. `work/fixture.json` contains the ordered candidate inputs, venue names, evidence, missing flags and response hashes; `work/coverage.json` and `work/coverage.md` provide the denominators, class mix and reasons. A primary rule or description is provisionally usable if it has at least 40 characters and six words. This mechanical screen cannot establish correctness or completeness. Before a rules-aware run, manually inspect a stratified sample including both venues, closed and open markets, multi-leg answers, large candidate sets and failures. Investigate linked official documents and dated archives where needed; record inaccessible documents and temporal provenance. The code does **not** fetch or verify referenced documents and marks them `not_checked`. Later captures cannot establish the wording used at label creation. Current evidence can contain later edits; exclude or separately classify disputed cases. No settlement-risk labels can be derived from these labels.

## Predictions and scoring

### Draft rule-risk suggestions

The independent suggestion prompt assesses the supplied candidate set against the original label; it does not alter the existing matcher or original labels. It returns a draft decision, rationale, divergence scenario, uncertainty, and verbatim rule excerpts. Excerpts and candidate IDs are checked against the frozen input, but the reasoning and completeness still require human review. Failed or invalid results are saved as failures and retried on a later run. Inputs, labels, prompt, model, response IDs and token usage are recorded; a changed input or model requires a new output file. Captured rules may postdate the historical labels.

With `OPENAI_API_KEY` in the environment, run a small pilot (this makes paid model calls):

```bash
python -m evaluation.historical.suggestions --model MODEL --limit 10
```

Omit `--limit` to continue through the remaining cases; successful drafts are reused. Use `--output PATH` for a separate run. The review interface automatically loads `work/risk-suggestions.json` and the manual pilot notes. Filter by **Cases with suggestions** to inspect them. They remain drafts; save your own decision separately. To use another suggestion file, start the interface with `--suggestions PATH`.

### Hand review labels

Start the local review interface from the repository root (no model calls or extra packages):

```bash
python -m evaluation.historical.review_ui
```

Open the address printed in the terminal (normally http://127.0.0.1:8765; if that port is busy, an available port is chosen). The default view shows disagreements and abstentions; use the filter to review all cases or sample agreements. Select a case, expand candidate rules, and record your decision, any relevant candidate IDs, and your reasoning or evidence. You can hide the model answer while reviewing. Saved decisions are written immediately to ignored `work/risk-label-reviews.json`; the original labels and predictions are never changed. The review file records hashes of the input, label, and prediction files, and the interface refuses to reuse it if those sources change. Stop the server with Ctrl+C. Use one review server at a time so separate instances do not overwrite each other's changes.

The decision describes the selected candidate set: match (equivalent outcomes), capped (an exceptional rule difference), rejected (an ordinary-outcome difference), unsure (insufficient evidence), or no candidate found. Capped is a review category, not a trading authorization. Predictions suggest candidate IDs only; they are not risk classifications. Examine every supplied candidate before recording no candidate found. Describe the decisive rules and a concrete divergence scenario in the notes. Multiple selected candidates may form a set; explain its interpretation in the notes. A saved review is a separate annotation and does not automatically modify the benchmark or its accuracy. Review against archived rules where possible: the API captures can postdate the original labels. To use another run or output file, pass `--predictions PATH` or `--output PATH`; `--port` changes the local port.

To inspect exactly the model inputs produced from the current frozen fixture, without labels or predictions:

```bash
python -m evaluation.historical export-inputs --output evaluation/historical/work/model-inputs.json
```

The regenerated fixture includes any successfully captured event context; regenerating the fixture does not make API requests. For this collection, Kalshi YES meaning and close time are present for all 300 cases; international YES meaning is unavailable for 1 of 2,834 candidate associations and close time is unavailable for 190. Those are association counts, not unique markets.

After reviewing evidence, create a local JSON review file with `approved_for_rules_aware_scoring: true` and substantive `review_notes` documenting sample, gaps, inaccessible sources, and decision. This gate records review; it does not substitute for it. With `OPENAI_API_KEY` configured, choose an explicit model and current input/output prices per million tokens:

```bash
python -m evaluation.historical run --model MODEL --review /path/to/review.json \
  --input-price INPUT_PRICE --output-price OUTPUT_PRICE --output evaluation/historical/work/run.json
python -m evaluation.historical score evaluation/historical/work/run.json --output evaluation/historical/work/score.json
```

Only complete-evidence cases are sent; others are marked `missing_evidence`. The runner saves each output as it arrives and records prompt, input and adapter hashes, model, SDK retry setting, token usage, estimated cost and code commit/dirty status. Use an immutable commit for a reproducible run. Errors, malformed responses and abstentions are never counted as correct empty sets. The scorer compares complete ID sets, reports false positives and missed legs per case, all-case accuracy, failure statuses and the complete-evidence subset. An `ok` response must contain only candidate IDs; repeated IDs are reported and deduplicated for set equality. Rescoring needs no model calls. For external predictions, supply a JSON list of `{"ticker": "...", "status": "ok", "ids": ["..."]}`; use `status` values such as `failed` or `abstained` when no valid answer exists. No YES/NO direction or settlement-risk tier is inferred.

To test offline: `python -m unittest tests.test_historical_evaluation`. Do not report a rules-aware score as reviewed until the manual evidence review and the full coverage assessment are complete.
