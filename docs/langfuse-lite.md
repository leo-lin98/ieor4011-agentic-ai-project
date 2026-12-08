# Local cost tracking and prompt experiments with Langfuse Lite

Use Langfuse Lite to answer two questions about the match proposer. How much does it cost to evaluate a pair, including validation retries? Does changing a prompt improve match quality enough to justify the change in cost? Lite runs as one local process, stores traces in SQLite, and includes a viewer and a CLI for comparing experiments. Prompts stay in Git. The existing OpenAI calls still use the provider and incur its usual charges. [Lite documentation](https://langfuse.com/docs/langfuse-lite)

## What to reuse

The `propose` and `stefan_edits` branches have no Langfuse integration. Commit `6ab0d2c` on `origin/feature/match-proposer` adds proposer tracing with the Python SDK dependency `langfuse>=5.2`. It groups event-pair traces by `run_id`, nests each model attempt under its pair, records outcomes, and flushes traces when the CLI exits. Its tests check token counts and retry grouping. Cost verification and the prompt experiment runner are still work to do. [Tracing commit and tests](https://github.com/leo-lin98/ieor4011-agentic-ai-project/commit/6ab0d2c)

1. Port the tracing wrapper and tests to the [current worker](../proposer/runner.py). Use its venue-ordered `pair.kalshi_event` and `pair.polyus_event` for both the model call and trace labels. The older wrapper assumes the retrieved candidate is always the PolyUS event. Cover both retrieval directions when adapting it.
2. Enable tracing in the proposer CLI when configured. Keep the existing audit files and match store. For pipeline-wide LLM costs, also trace the judge through its [shared model-call function](../judge/core.py), including its structured-output fallback. Proposer-only totals cover just the proposer.

## Run locally

After porting the SDK integration, start Lite from the repo root in one terminal. It creates `./.langfuse/lite.db` and serves the viewer at `http://localhost:3000`.

```sh
uvx langfuse-lite serve
```

In the terminal where you run the instrumented proposer, set the local endpoint and the SDK’s placeholder credentials. Keep the usual OpenAI configuration.

```sh
export LANGFUSE_BASE_URL=http://localhost:3000
export LANGFUSE_PUBLIC_KEY=pk-lf-local
export LANGFUSE_SECRET_KEY=sk-lf-local
```

## Verify cost before comparing runs

Open a trace from a small run using the [configured proposer model](../proposer/config.py), currently `gpt-6-luna`. Check the returned model name, input and output tokens, and estimated dollars for each generation. Lite uses its bundled model prices. Pricing coverage for this exact model is unverified. Report a missing price as **unknown** and keep the token counts visible. [Lite cost calculation and limits](https://github.com/langfuse/langfuse-lite#security-and-limits)

For a run total, sum each priced generation once, including validation retries on rejected pairs. Adding parent trace totals again would double-count those calls. Track how many generations have a price. With complete coverage, divide total estimated dollars by the number of evaluated pairs to get **cost per pair**. Lite provides read-only SQL over its local data for these summaries. [Lite CLI](https://github.com/langfuse/langfuse-lite#commands)

## First prompt experiment

1. Freeze a reviewed set of matching and nonmatching pairs, including similar markets with different settlement rules.
2. Compare the [current prompt](../proposer/prompt.py) with a variant that adds one settlement-rule example. Record the prompt revision, dataset revision, and model settings for each run.
3. Add a small experiment runner that calls the existing [per-pair logic](../proposer/propose.py) with each prompt variant. This exercises the same validation and retry behavior as the normal proposer while keeping experiment results out of the operational match store.
4. Score both runs against the reviewed labels. Compare **false matches, missed matches, invalid or rejected responses, retry rate, and estimated dollars per pair**. A valid empty match list is a different outcome from a response that failed validation twice.
5. From the directory containing the Lite database, use `uvx langfuse-lite runs` to find the two experiment IDs, then `uvx langfuse-lite compare <run-a> <run-b>` to inspect changed decisions pair by pair. [Local experiments and comparison](https://langfuse.com/docs/langfuse-lite#cli)

Lite fits this workflow when the team edits prompts in code and runs evaluations locally. Its beta feature set omits browser-based prompt management, server-run evaluators, and built-in cost dashboards. [Lite feature scope](https://langfuse.com/docs/langfuse-lite#scope)
