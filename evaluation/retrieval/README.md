# Retrieval evaluation

Create a set in the local [review browser](../../embeddings/README.md#review-the-results). For each event, label the suggestions or search the candidate venue's collection for a missed match. Save each review, then choose **Test current run** to score the loaded report or **Download evaluation CSV** to save the labels.

## Score another run

Use the downloaded CSV with a retrieval run in the same direction. Include the reviewed queries in the run.

```bash
python -m evaluation.retrieval.evaluate_event_sample path/to/evaluation.csv \
  --results data/embeddings/polyus-to-kalshi.json
```

The report gives hit rates for likely exact and possible matches and counts reviewed queries missing from the run and targets outside the candidate pool. Omit `--results` to score the suggestions stored in the CSV. Searching independently for missed events reduces the bias from labeling only displayed suggestions.

## Inspect full rankings

```bash
python -m evaluation.retrieval.run_expanded_sample --reviews path/to/evaluation.csv \
  --scope non-sports --output data/embeddings/expanded-sample-results.json
```

This uses the local pinned model and compares ranks before and after per-pair category and sport checks within the selected scope. Use `--profiles` to point to the snapshot that contains the reviewed queries.


## Frozen benchmark

`frozen/v4/evaluation.csv` contains 75 unique reviewed non-sports Polymarket US event queries, including 15 newly reviewed cases and excluding two skipped cases. Of the 75, 67 have an in-pool likely-exact target; two are marked missing from the collection and six are marked not on Kalshi. The 14 reversed queries were selected from previously found pairs; interpret those results separately. The new cases come from three uniform samples of the report's 1,264 queries, with skipped cases excluded; neither the full set nor the reviewed subset is necessarily representative. Labels are event-level and do not establish contract settlement equivalence. `review_verified_date` records the review date; `reviewed_at` retains the original timestamp when available.

The frozen profile snapshot contains both venues' contracts, deduplicated by platform and market ID. V4 references the unchanged v3 snapshot and mapping files without duplicating them. Its collection timestamp predates the review date. The manifest records hashes, provenance, counts, scope and baseline configuration. Keep frozen versions unchanged and create a new version to change labels or the pool.

Run the baseline or an experiment with:

```bash
python -m evaluation.retrieval.run_frozen --output-dir data/embeddings/evaluation-runs/my-experiment
```

The command verifies the frozen inputs and current mappings, runs all 75 queries against 13,643 eligible Kalshi events, and saves results and metrics to the output directory. It reuses cached vectors for identical event text, model revision, representation and query/document role. Use `--version v3` for the original 60-case benchmark; use `--model` with a pinned `--revision`, or `--representation`, to test a different configuration. Record the code version and dependency environment alongside results. Baseline metrics are saved with each frozen version.

The reviewed outcomes include one known match missed from the top 10, two recorded as outside the collection, and six recorded as not on Kalshi. Recall at K uses queries with a labeled likely-exact target in the candidate pool; no-match cases do not measure precision automatically. Retrieval suggestions do not establish contract equivalence.

To review the benchmark, run the local report browser described in the [event matching guide](../../embeddings/README.md) and select **Open combined non-sports reviews**. Edits are saved in browser-local storage; download the evaluation CSV to keep them. Edits do not modify the frozen benchmark. The displayed suggestions are the saved baseline suggestions; **Test current run** compares the labels with the loaded report.
