"""Command line: python -m match_review {run, prompt, evaluate}.

  python -m match_review run --candidates data/embeddings/candidates.json [--max-queries 20]
  python -m match_review prompt --candidates data/embeddings/candidates.json      # print the first prompt, no call
  python -m match_review evaluate [--model M] [--reasoning-effort high]           # recall on known divergences

A run writes data/match_review_runs/run-<id>/ in the layout nonsports/flag.py reads. It is not picked up
automatically; activate its approved pairs with: python -m nonsports.flag --run <folder>.
The OpenAI key is read the way the judge reads it (judge.core.openai_client: environment, then .env).
"""
import argparse
import asyncio
import itertools
import json
import sys
from pathlib import Path

from match_review import config
from match_review.policy import load as load_policy


def _clients(model, effort, max_tokens, search_model, search_effort, use_search, use_facts):
    from openai import AsyncOpenAI

    from judge.core import openai_client
    from match_review.factcheck import FactAnswer
    from match_review.llm import OpenAIReviewClient
    from match_review.search import OpenAISearchClient

    key = openai_client().api_key          # never printed or logged
    raw = AsyncOpenAI(api_key=key, max_retries=config.API_MAX_RETRIES, timeout=config.API_TIMEOUT_S)
    search = OpenAISearchClient(raw, search_model, search_effort, config.SEARCH_MAX_OUTPUT_TOKENS) if use_search else None
    facts = (OpenAISearchClient(raw, search_model, config.FACT_CHECK_REASONING_EFFORT, config.SEARCH_MAX_OUTPUT_TOKENS,
                                text_format=FactAnswer) if use_facts else None)
    return OpenAIReviewClient(raw, model, effort, max_tokens), search, facts


def _pairs(args):
    from proposer.adapter import iter_retrieval_results
    from match_review.run import event_pairs, kalshi_terms, with_terms

    results = iter_retrieval_results(Path(args.candidates))
    if args.max_queries:
        results = itertools.islice(results, args.max_queries)
    pairs = list(event_pairs(results, args.candidates_per_query, args.max_markets))
    return with_terms(pairs, kalshi_terms({m.market_uid for p in pairs for m in p.kalshi.markets}))


def main(argv=None):
    ap = argparse.ArgumentParser(prog='match_review')
    sub = ap.add_subparsers(dest='command', required=True)
    for name in ('run', 'prompt', 'evaluate'):
        p = sub.add_parser(name)
        p.add_argument('--policy', type=Path, default=config.POLICY_PATH)
        if name in ('run', 'prompt'):
            p.add_argument('--candidates', type=Path, required=True, help='retrieval output (embeddings candidates.json)')
            p.add_argument('--candidates-per-query', type=int, default=config.CANDIDATES_PER_QUERY)
            p.add_argument('--max-queries', type=int, help='only the first N query events')
            p.add_argument('--max-markets', type=int, default=config.MAX_MARKETS_PER_CALL, help='split larger events (0 = never)')
        if name in ('run', 'evaluate'):
            p.add_argument('--model', default=config.MODEL)
            p.add_argument('--reasoning-effort', default=config.REASONING_EFFORT)
            p.add_argument('--max-output-tokens', type=int, default=config.MAX_OUTPUT_TOKENS)
            p.add_argument('--cache', type=Path, default=config.CACHE_PATH)
            p.add_argument('--no-cache', action='store_true')
            p.add_argument('--search-model', default=config.MODEL)
            p.add_argument('--search-reasoning-effort', default=config.SEARCH_REASONING_EFFORT)
            p.add_argument('--no-search', action='store_true', help='skip the search agent and the fact check; exceptional risks stay approved and capped')
        if name == 'run':
            p.add_argument('--out', type=Path, default=config.RUNS_DIR)
            p.add_argument('--run-dir', type=Path, help='write into this existing folder (used by judge pipeline --engine combined)')
            p.add_argument('--concurrency', type=int, default=config.CONCURRENCY)
        if name == 'evaluate':
            p.add_argument('--cases', type=Path, default=config.CASES_PATH)
    args = ap.parse_args(argv)
    policy = load_policy(args.policy)

    if args.command == 'prompt':
        from match_review.prompt import build_messages
        from match_review.sentences import number

        pairs = _pairs(args)
        if not pairs:
            sys.exit('no event pairs in the candidates file')
        pair = pairs[0]
        for message in build_messages(pair.kalshi, pair.polyus, number(pair.kalshi, 'K'), number(pair.polyus, 'P')):
            print(f"--- {message['role']}\n{message['content']}\n")
        return

    use_search = policy['search']['enabled'] and not args.no_search
    use_facts = policy['fact_check']['enabled'] and not args.no_search
    client, search, facts = _clients(args.model, args.reasoning_effort, args.max_output_tokens,
                                     args.search_model, args.search_reasoning_effort, use_search, use_facts)
    cache_path = None if args.no_cache else args.cache
    if args.command == 'run':
        from match_review.run import run

        result = asyncio.run(run(_pairs(args), client, policy, args.out, cache_path, args.concurrency, search_client=search,
                                 folder=args.run_dir, fact_client=facts))
    else:
        from match_review.evaluate import evaluate

        result = asyncio.run(evaluate(args.cases, client, policy, cache_path, search))
    print(json.dumps(result, indent=1, default=str))


if __name__ == '__main__':
    main()
