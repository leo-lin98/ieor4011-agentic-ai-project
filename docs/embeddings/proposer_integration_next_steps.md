# Integrate event retrieval with Leo’s contract proposer

The `embeddings` branch retrieves up to 10 distinct Kalshi events per Polymarket US event. The default scope excludes sports, and embeddings use the event title. Leo’s proposer compares individual contracts within each retrieved event pair. Its reader currently expects Kalshi-first retrieval output.

## 1. Create an integration branch

Start from `embeddings` and merge Leo’s `feature/match-proposer` into the new branch. Keep both source branches available for comparison.

```bash
git switch -c integration/embeddings-proposer embeddings
git merge feature/match-proposer
```

## 2. Adapt Leo’s proposer to the retrieval output

- In `proposer/adapter.py` and `proposer/contract.py`, read `query_platform` and `candidate_platform` from the retrieval metadata. Validate event venues against that direction and accept both inline candidates and the compact event-ID lookup. Treat historical files without direction metadata as Kalshi-first.
- In `proposer/runner.py`, pass every event pair to the proposer in Kalshi–Polymarket US order. Keep retrieval rank and score attached to the pair and check that contract IDs, rule hashes, and payout directions remain associated with the correct venue.
- Make the proposer’s candidate limit configurable. Start with its existing default of three and allow ten for comparison against the same retrieval file. Audit the full ranked list and record which candidates were sent, along with the query event ID and venue.

## 3. Verify the handoff before a full run

- Read a compact Polymarket-first result and an inline result. Include queries with ten, fewer than ten, and zero candidates. Check that the proposer handles each and preserves the original ranks and scores.
- Read a legacy Kalshi-first result without direction metadata and check that it still produces the expected venue order and contract IDs.
- Run the proposer on a small saved non-sports sample with known counterparts and events with no known counterpart. Compare runs with limits of three and ten using the same retrieval file. Check which candidates reach the model, which contract pairs it proposes, and how many additional event pairs the higher limit sends for review.

## 4. Connect the tested workflow to Stefan’s pipeline

Update `judge/pipeline.py` so its snapshot scope, query ID validation, and retrieval handoff support Polymarket US queries. Exercise retrieval, proposal, and settlement review on the same saved sample, then bring the tested code into `stefan_edits` so the pipeline can run from a single checkout. Keep deterministic matching for the sports Stefan’s matcher supports and use embeddings for non-sports by default.

See the [Polymarket-first integration plan](polymarket_first_integration_plan.md) for the full design.
