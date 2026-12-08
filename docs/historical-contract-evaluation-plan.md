# Plan: retrieve historical contract rules for the 300-case evaluation

## Goal and scope

Recover the best available settlement evidence for the 300 hand-labeled Kalshi markets and the Polymarket international candidates in the Columbia [cross-platform matching dataset](https://github.com/AgenticsFintekColumbia/cross-platform-pm-arbitrage). Use it to evaluate our contract-matching proposer against the same candidate sets and labels. First measure retrieval coverage; do not assume every historical rule is still available or unchanged.

This is a historical, candidate-conditioned evaluation. It does not measure our live Polymarket US pipeline, retrieval recall across the full market universe, trade profitability, or settlement-risk tiers. The source labels describe logically equivalent sets of Polymarket contracts; some answers contain multiple legs. The 158 empty sets mean no labeled answer among the supplied candidates, not necessarily that no match existed elsewhere.

## 1. Freeze the source dataset

- Pin upstream commit `6779f4b0d439d8ee0f85924457a6225d7f99d072`, its repository URL, license, file paths, and SHA-256 hashes. Preserve the original files unchanged and keep the license and attribution with any redistributed material.
- Use `data/MarketMatchCheck_sample_labeled.json` for labels and join on Kalshi ticker to `data/CandidateMatchesAll.json` for each frozen candidate set, preserving candidate order and all original IDs and titles. Preserve the reference predictions in `data/OpenAIResponses_gpt-4.1.json` and `data/OpenAIResponses_gpt-4o-2024-08-06.json` for baseline verification.
- Validate the join and report duplicates, missing IDs, labels outside their candidate set, candidate counts, and missing text. Initial inspection found 300 unique labeled tickers, 142 nonempty labels, 158 empty labels, and 2,834 candidate entries; recheck these values during ingestion. Deduplicate market IDs for fetching, while retaining every case-to-candidate association.
- Do not use reference predictions or human labels in model inputs. Keep labeled answers separate from the frozen input fixture.

## 2. Run a retrieval pilot, then collect evidence

Start with a small, diverse sample: settled and open markets, empty and nonempty labels, one-leg and multi-leg answers, and several large candidate sets. Confirm returned IDs and inspect the actual rule text before scaling. Use only public read-only requests, modest concurrency, backoff for rate limits, bounded retries, and resumable checkpoints. Record errors distinctly from missing data; never silently replace missing rules with titles.

**Kalshi:** Query the [market endpoint](https://docs.kalshi.com/api-reference/market/get-market) by ticker and, when absent, the [historical market endpoint](https://docs.kalshi.com/api-reference/historical/get-historical-market). Check the [historical cutoff](https://docs.kalshi.com/api-reference/historical/get-historical-cutoff-timestamps) rather than assuming all settled markets use the same endpoint. Capture `rules_primary`, `rules_secondary`, title, ticker, event ticker, relevant timing and settlement fields, and referenced terms or sources where available. Use event or official contract documents where needed to recover context, and mark an unavailable document explicitly.

**Polymarket international:** Query the [Gamma market-by-ID endpoint](https://docs.polymarket.com/api-reference/markets/get-market-by-id) for every distinct candidate ID, including closed markets. Capture `description`, `resolutionSource`, question, ID, slug, event identifiers, outcomes, relevant dates, and any accessible clarifications or referenced terms. Confirm the response ID and retain the original candidate-to-market mapping. Use the international API, not the Polymarket US gateway.

For each request, save the raw response or a durable error record, endpoint and parameters, HTTP status, UTC retrieval time, returned identifier, content hash, and available source update timestamps. Preserve immutable raw captures separately from normalized evidence; never include API credentials. On a rerun, reuse successful captures unless explicitly refreshing, and retain prior versions if refreshed.

## 3. Check coverage and evidence quality

Publish a machine-readable manifest and human-readable summary with denominators for all 300 cases and all unique candidate IDs. Report:

- Kalshi markets returned, primary rules present, secondary rules present, and failures by reason.
- Polymarket candidates returned, descriptions present, resolution sources present, and failures by reason.
- Cases with usable Kalshi primary rules and descriptions for **all** candidates; also report coverage for labeled positive legs, partial candidate sets, and empty-label cases separately.
- ID mismatches, empty or generic text, inaccessible referenced documents, and evidence needing manual review. Presence is not proof of completeness: manually inspect a stratified sample of successful captures and define the usable-evidence criteria before scoring.

Treat API responses as evidence retrieved at a known time, not proof of the exact wording when the labels were created or when trading occurred. Record any available update timestamps, but do not infer a historical version solely from them. For gaps or disputed wording, investigate dated official documents or archived pages, retaining their source and timestamp; distinguish verified contemporary snapshots from later captures and unavailable evidence.

## 4. Adapt the benchmark without changing its meaning

- Build a frozen, venue-aware input fixture from the original candidate sets and normalized evidence. Include exact market IDs, titles, rules, missing-evidence flags, and source hashes; do not label international markets as `POLYUS`.
- Audit proposer input and output contracts and adapt them explicitly for one Kalshi market versus the entire supplied set of international candidates. Preserve multi-leg sets and relationship direction only where justified by the evidence. Do not infer YES/NO direction or settlement-risk tier from an ID list alone.
- The existing proposer evaluator expects venue-ordered event pairs and exact relationship/leg identities; the existing tier path contains Polymarket US assumptions. Reuse appropriate pieces only after checking actual code behavior, and add a separate adapter/scorer if necessary. Do not alter operational venue behavior merely to fit this dataset.
- Score exact equality of the complete predicted Polymarket ID set per Kalshi query, including empty sets. First reproduce the upstream stored-prediction baselines: GPT-4.1 210/300 (70.0%) and GPT-4o 179/300 (59.7%). Report case-level false positives, missed legs, exact-set accuracy, and failures/abstentions separately. Never treat a failed call or missing evidence as a correct empty prediction.
- Report all-case coverage and a clearly defined complete-evidence subset, including its denominator and class mix. If running title-only cases, report them separately. Pin model, prompt, code version, candidate inputs, settings, retries, timestamp, and cost; save outputs so labels can be rescored without new model calls. Avoid feeding actual settlement outcomes or later information beyond the documented rules into the matcher.

## 5. Verification and deliverables

Test joins and ID handling, historical endpoint fallback, missing rules, retries, deduplication, multi-leg exact-set scoring, empty labels, and abstention handling with offline fixtures. Verify the stored baselines and manually trace a few retrieved markets to the original source. Then produce:

1. A versioned ingestion and retrieval tool with documented commands and reproducible tests.
2. Frozen source inputs, evidence manifest and raw snapshots, subject to source license and repository storage policy.
3. A coverage report that separates missing data, incomplete evidence, and temporal uncertainty.
4. A benchmark adapter, saved predictions, and results with baselines, denominators, and limitations.

Complete the coverage report before deciding whether enough evidence exists for a rules-aware run. Human review is needed to establish any independent settlement-risk labels; these 300 set labels alone do not provide them.
