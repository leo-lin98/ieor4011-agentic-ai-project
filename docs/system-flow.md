# From market data to paper trades

High-level flow based on the repository at commit `992c32e` (8 December 2026).

```mermaid
flowchart LR
    A["Kalshi + Polymarket US<br/>market data and rules"] --> B["Collect and normalize<br/>catalog and market profiles"]

    subgraph NS["Non-sports matching and review"]
        direction LR
        C["Rank candidate events<br/>using embeddings"] --> D["Combined match and rules review<br/>LLM + code checks"]
        D --> E["Assess exceptional risks<br/>search and second review as needed"]
        E --> F["Apply eligibility policy<br/>and current-market checks"]
    end
    subgraph SP["Sports matching and review"]
        direction LR
        G["Match games and contracts<br/>using structured fields"] --> H["Review rules templates<br/>reuse saved verdicts"]
        H --> I["Activate approved pairs"]
    end
    B --> C
    B --> G
    F --> J["Active non-sports pairs"]
    I --> K["Active sports pairs"]
    F -. "held or rejected;<br/>human decisions can override" .-> R["Human review"]
    H -. "uncertain templates" .-> R
    R -. "decision" .-> F
    R -. "template decision" .-> H

    subgraph PT["Paper trading — separate sports and non-sports lanes"]
        direction LR
        L["Stream both order books"] --> M["Find and confirm an edge<br/>after fees and limits"]
        M --> N["Simulate execution in parallel<br/>instant · measured · 3-second hold"]
        N --> O["Track fills, hedges,<br/>positions and P&L"]
        O --> P["Settle from Kalshi result"]
    end
    J --> L
    K --> L
    O --> Q["Dashboard and read-only analyst<br/>review pairs, trades and results"]
    P --> Q
    D --> Q
    H --> Q
```

- The default non-sports pipeline combines match and rules review in one model call per event pair, followed by code checks and additional risk review where needed. The older proposer and tier-judge pipeline remains available as an alternative.
- Non-sports eligibility is rechecked against open markets, rule changes and the default 30-day closing window. Eligible pairs can activate automatically; human decisions can override the review. Exceptional risks may be accepted with limits under the combined policy.
- The refresh script defaults to NFL and NBA full-game winners. Other leagues have been onboarded and can be configured; their inclusion in a particular deployment depends on its settings.
- Each lane has its own paper portfolio. Measured and hold models can miss a leg, leading to a hedge or an unhedged position. The 3-second hold is a modeled scenario, not a verified Polymarket US execution rule.
- The analyst is implemented and read-only. Its tools currently read the instant paper book; the dashboard's book selector displays the other models. Settlement uses the Kalshi result for both legs, so the simulation does not reveal cross-platform settlement mismatches.

Sources: [refresh loop](../scripts/refresh_loop.sh), [combined review](../match_review/README.md), [non-sports activation](../nonsports/flag.py), [paper trading](../arb/paper.py), [execution models](../arb/execution.py), and [dashboard analyst](../dashboard/analyst/agent.py).
