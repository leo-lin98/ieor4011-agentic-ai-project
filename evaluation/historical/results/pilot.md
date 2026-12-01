# Retrieval pilot, 2026-12-01 UTC

The pilot selected five cases: one empty label, three one-leg labels and one multi-leg label, including two 39-candidate sets. It returned five Kalshi markets and 54 distinct Polymarket markets; all returned identifiers matched and all five primary rules and 54 descriptions passed the preliminary text-length screen. The Kalshi cutoff response placed the market settlement cutoff at 2026-10-02 UTC. This is a retrieval observation, not a historical wording guarantee.

Three spot traces, with response bodies and full request metadata retained locally in `work/raw`:

- `KX1SONGJUSTINBIEBER-DEC2726` came from the current Kalshi market endpoint. Its primary rule concerns a Billboard number-one song by December 2026. Candidate `588007` describes a different period in 2025, demonstrating why titles alone are insufficient. Kalshi SHA-256 `8295311ab85856e937c5d09d3509729be90840a92776893218b204a6cb388722`; candidate SHA-256 `de2ff43ed59e1a0754dddae381e2cee720aec72a61a9b21aa2a27849dfcefc62`.
- `KXAFDPERCENT-25-17.45` required the historical Kalshi endpoint after a current-endpoint 404. Its returned ticker and primary rule identify the German-election vote-share contract. Candidate `515874` is a different threshold in the same candidate set. Kalshi SHA-256 `98436438c9ceac55b6e645d4f443b000c0189f5c376341dcdceae6f3d6b69a77`; candidate SHA-256 `d0c7e03161d63dfd121fb41366566addb38d87123f143e46de8654f42fae7fa6`.
- Multi-leg case `KXEOCOUNTDAY1-25JAN20-16` also required the historical endpoint. Candidate `517888` describes a threshold for first-day executive orders. Kalshi SHA-256 `bbde53aa1273047aa141cb89646427c82570e589a7d511c9eb03bf0b58cff6cb`; candidate SHA-256 `60a1549fadb842d41743f5cbc3077fe9d2209eba8d7495621fb28f116671384a`.

These are technical spot checks, not independent human review of all settlement terms. Referenced official documents and archived contemporary versions have not been verified. A stratified human review remains necessary before a rules-aware model score is interpreted.
