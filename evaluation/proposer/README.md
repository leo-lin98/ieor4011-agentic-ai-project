# Proposer prompt experiments

Start the [local Lite server](../../README.md#local-proposer-costs) and export the
three Lite variables and `OPENAI_API_KEY`. From the repository root, run:

```bash
python -m evaluation.proposer run
uvx langfuse-lite==0.1.1 runs
uvx langfuse-lite==0.1.1 compare <baseline-id> <settlement-example-id>
```

The command checks that Lite can write and read an experiment before requesting
model output. It compares the current proposer prompt with a variant that adds one
settlement-rule example. Both prompts use the operational model settings and
validation retry policy. For the three bundled cases, expect six initial
application calls and up to six validation retries. OpenAI's HTTP retries occur
inside those application calls.

Lite links generations to each dataset item and stores the prompts and model
outputs. The comparison uses normalized match IDs, so leg order and explanation
wording have no effect on the decision. Open the item trace to see validation
retries and inspect usage. The terminal prints both experiment IDs and run costs.
Two JSON files under `.langfuse/proposer-experiments/` record the fixture and
prompt hashes, model settings, case outcomes, matches and coverage. Use
`--output-dir <new-directory>` to choose a destination or `--fixture <path>` to
supply another fixture.

## Review and rescore

Use the local report browser to build a fixture without editing JSON by hand.
Start it from the repository root with a report and, optionally, a saved proposer
match store.

```bash
python -m embeddings.reporting.browser data/embeddings/polyus-to-kalshi-report.sqlite3 \
  --proposal-store data/proposals/matches.sqlite3
```

Open `http://127.0.0.1:8765/`, find an event, choose **Review suggestions**, and
follow **Review contracts** for a candidate. Compare the exact contract rules
on both venues. Select contract legs, choose a relationship, and add each valid
match. Check the whole event pair before saving. Use **Save as reviewed no
match** when none qualifies, or **Save as unreviewed** to come back later.

**Show saved proposer suggestions** reveals optional model proposals whose
market IDs and rules hashes match the case. You can add a correct suggestion,
skip a wrong one, and add matches the proposer missed. Review a few pairs with
suggestions closed to check for omissions. The browser reads existing model
output and makes zero new model calls.

Open **Proposer evaluation** to resume a saved pair, add the starter cases,
open a previous fixture, or use **Download fixture JSON**. The downloaded file
works with `python -m evaluation.proposer run --fixture`. Keep the same case
inputs and order when rescoring a saved run.

[The starter fixture](cases.json) freezes three venue-ordered pairs from the
saved POLYUS-to-Kalshi political-dates retrieval output. It includes a multi-market
Fed decision pair, a look-alike temperature pair for different years, and an
election-margin pair. Its cases start unreviewed.

Check each venue's settlement rules and add an `expected` list to a case. Each
entry has a `relationship`, `kalshi_legs`, and `polyus_legs`, with the exact
market UIDs. Use `[]` for a reviewed no-match and omit the field for unreviewed
cases. The scorer uses the same match identity as the proposer. A wrong leg
counts as one false match and one missed match. Review coverage and reviewed
cases with unusable responses appear alongside the error counts.

Apply new labels to existing outputs using the same frozen inputs:

```bash
python -m evaluation.proposer score --fixture evaluation/proposer/cases.json \
  <output-dir>/baseline.json <output-dir>/settlement-example.json
```

Rescoring reads the fixture and saved JSON locally and makes zero model calls.

## Integration tests

Install the pinned SDK from `requirements.txt` and the Lite test server, then run
the tests with loopback networking enabled:

```bash
python -m pip install langfuse-lite==0.1.1
python -m unittest discover -s tests -p test_proposer_langfuse_lite.py
```
