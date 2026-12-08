i# Embedding retrieval findings

1. **Contract-level matching:** We started by matching one Kalshi contract against ten Polymarket contracts. Reviewing the results took too long, and similarly named contracts made accurate matching difficult.
2. **Kalshi-to-Polymarket events:** We switched to event-level matching, comparing one Kalshi event with ten Polymarket events. Because the collection contained more Kalshi events, many queries had no matching Polymarket event in the top ten.
3. **Polymarket-to-Kalshi events:** Reversing the direction produced better results. Of 75 reviewed queries, 67 had a labeled match in the frozen Kalshi pool. The other eight were recorded as missing from the collection or having no match on Kalshi. Dense embeddings found **65 of 67 matches in the top three (97.0%)**.
4. **Hybrid retrieval:** We combined dense rankings with keyword-based BM25 rankings, using a 5% keyword weight. This moved one additional match into the top three: **66 of 67 (98.5%)**. Keywords may help when exact terms distinguish semantically similar events.

At **hit@1**, dense retrieval performed better: **61 of 67 (91.0%)**, compared with **41 of 67 (61.2%)** for the hybrid. The hybrid moved 20 dense first-place matches down to second or third place, all House election margin-of-victory cases.

The hybrid weight was explored on this small, selected evaluation set. More independently reviewed cases are needed to assess whether the improvement generalizes. The eight missing-match cases are excluded from hit@3; they do not measure whether the system correctly rejects unmatched events.
