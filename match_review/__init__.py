"""Combined match + rules review for non-sports pairs: one LLM call per event pair.

The call does what the proposer, the outcome verifier's LLM reading and the tier judge did separately:
it decides which markets match (the proposer's relationships) and how their payouts could differ
(divergences scoped ordinary / exceptional / informational, the sports judge's labels). Code then checks
the answer and decides approved / unsure / rejected from policy/match_review.yaml.

  sentences.py  website rules -> numbered sentences (no PDFs)
  schema.py     the structured answer
  prompt.py     system prompt and user document
  llm.py        one Responses API call (Leo's client pattern and error handling)
  validate.py   Leo's ID/shape checks + sentence coverage, citations and value formats
  decide.py     code checks and the decision
  cache.py      responses cached by input hash
  run.py        candidates in, run folder out (the layout nonsports/flag.py reads)
  evaluate.py   recall on known divergences
"""
