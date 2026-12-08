"""Compare cached dense vectors with a weighted BM25 + dense RRF ranking.

Run after run_frozen, using its top-only retrieval.json and the same vector cache.
The experiment uses event titles, BM25(k1=1.2, b=0.75), and RRF(k=60).
"""
import argparse
from collections import Counter, defaultdict
import json
import math
from pathlib import Path
import re

import numpy as np

from embeddings.cache import embed_events
from evaluation.retrieval.evaluate_event_sample import evaluate, load_cases, query_uid
from evaluation.retrieval.run_frozen import ROOT, checked_manifest

TOKEN = re.compile(r'[^\W_]+', re.UNICODE)


def tokens(text):
    return TOKEN.findall((text or '').casefold())


def bm25_index(candidates):
    postings = defaultdict(list)
    lengths = []
    for i, event in enumerate(candidates):
        counts = Counter(tokens(event.get('title')))
        lengths.append(sum(counts.values()))
        for word, count in counts.items():
            postings[word].append((i, count))
    return postings, np.asarray(lengths), float(np.mean(lengths))


def bm25_scores(query, index, n):
    postings, lengths, avg = index
    scores = np.zeros(n, dtype=np.float64)
    for term in set(tokens(query.get('title'))):
        hits = postings.get(term, ())
        if not hits:
            continue
        ids = np.fromiter((item[0] for item in hits), dtype=int)
        tf = np.fromiter((item[1] for item in hits), dtype=float)
        idf = math.log(1 + (n - len(hits) + .5) / (len(hits) + .5))
        scores[ids] += idf * tf * 2.2 / (tf + 1.2 * (0.25 + .75 * lengths[ids] / avg))
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', required=True, help='Top-only retrieval.json from run_frozen')
    parser.add_argument('--cache', default='data/embeddings/events.sqlite3')
    parser.add_argument('--output', required=True)
    parser.add_argument('--version', choices=('v3', 'v4'), default='v4')
    parser.add_argument('--keyword-weight', type=float, default=0.5,
                        help='Keyword share of reciprocal rank fusion (default: 0.5)')
    args = parser.parse_args()
    if not 0 <= args.keyword_weight <= 1:
        parser.error('--keyword-weight must be between 0 and 1')
    out = Path(args.output).resolve()
    frozen_root = (ROOT / 'evaluation/retrieval/frozen').resolve()
    if out == frozen_root or frozen_root in out.parents:
        raise ValueError('Experiment output must be outside the frozen evaluation')
    if out in {Path(args.baseline).resolve(), Path(args.cache).resolve()}:
        raise ValueError('Experiment output must differ from the baseline and cache')
    manifest = checked_manifest(args.version)
    cases = load_cases(ROOT / manifest['evaluation'])
    baseline = json.loads(Path(args.baseline).read_text())
    meta = baseline['metadata']
    required = {'scope': manifest['scope'], 'query_platform': 'POLYUS', 'candidate_platform': 'KALSHI',
                'model': manifest['baseline_model'], 'resolved_revision': manifest['baseline_revision'],
                'representation': 'title', 'mapping_sha256': manifest['mapping_sha256'], 'top_only': True}
    if any(meta.get(k) != v for k, v in required.items()) or meta['input_snapshot']['sha256'] != manifest['files_sha256'][manifest['profile_snapshot']]:
        raise ValueError('Baseline settings or snapshot do not match the frozen manifest')
    candidates = meta['candidate_events']
    if [e['event_uid'] for e in candidates] != meta['candidate_ids']:
        raise ValueError('Candidate events differ from the baseline pool')
    query_map = {r['query']['event_uid']: r['query'] for r in baseline['results']}
    if set(query_map) != {query_uid(row) for row in cases}:
        raise ValueError('Baseline queries differ from frozen reviews')
    queries = [query_map[query_uid(row)] for row in cases]
    class CacheOnly:
        def encode_query(self, *args, **kwargs):
            raise ValueError('Missing query vector; run the dense baseline first')
        def encode_document(self, *args, **kwargs):
            raise ValueError('Missing candidate vector; run the dense baseline first')
    cache = Path(args.cache)
    if not cache.is_file():
        raise ValueError('Embedding cache not found; run the dense baseline first')
    vectors = embed_events(candidates, CacheOnly(), meta['model'], meta['resolved_revision'], 'title', 'document', cache)
    qvectors = embed_events(queries, CacheOnly(), meta['model'], meta['resolved_revision'], 'title', 'query', cache)
    index = bm25_index(candidates)
    ids = [e['event_uid'] for e in candidates]
    pool = set(ids)
    dense, hybrid, details = {}, {}, []
    saved = {r['query']['event_uid']: r for r in baseline['results']}
    for row, query, vector in zip(cases, queries, qvectors):
        uid = query_uid(row)
        scores = vectors @ vector
        dorder = np.argsort(-scores, kind='stable')
        if [ids[i] for i in dorder[:10]] != [m['event_uid'] for m in saved[uid]['candidates'][:10]]:
            raise ValueError(f'Dense ranking does not reproduce baseline for {uid}')
        lexical = bm25_scores(query, index, len(candidates))
        lorder = np.argsort(-lexical, kind='stable')
        lorder = lorder[lexical[lorder] > 0]
        fusion = np.zeros(len(candidates))
        fusion[dorder] += (1 - args.keyword_weight) / (60 + np.arange(1, len(dorder) + 1))
        fusion[lorder] += args.keyword_weight / (60 + np.arange(1, len(lorder) + 1))
        horder = np.argsort(-fusion, kind='stable')
        dense[uid] = [{'candidate_uid': ids[i]} for i in dorder[:10]]
        hybrid[uid] = [{'candidate_uid': ids[i]} for i in horder[:10]]
        targets = {x['event_uid'] for x in row['related_events'] if x.get('judgment') == 'likely_exact'} & pool
        def best_rank(order):
            return next((rank for rank, i in enumerate(order, 1) if ids[i] in targets), None)
        def top(order):
            return [{'id': ids[i], 'title': candidates[i]['title']} for i in order[:3]]
        details.append({'query_uid': uid, 'query_title': query['title'], 'outcome': row['outcome'],
                        'case_origin': row.get('origin'), 'targets': sorted(targets),
                        'dense_rank': best_rank(dorder), 'hybrid_rank': best_rank(horder),
                        'dense_top3': top(dorder), 'hybrid_top3': top(horder)})
    result = {'method': {'dense': f"{meta['model']}@{meta['resolved_revision']}, title, cosine",
                         'hybrid': 'same dense ranking + BM25 title ranking, weighted reciprocal rank fusion',
                         'keyword_weight': args.keyword_weight, 'dense_weight': 1 - args.keyword_weight,
                         'bm25': {'k1': 1.2, 'b': .75, 'tokenizer': 'Unicode alphanumeric tokens, casefolded, no stopword removal'},
                         'rrf_k': 60, 'lexical_zero_scores_excluded': True,
                         'snapshot_sha256': meta['input_snapshot']['sha256'], 'candidate_count': len(candidates)},
              'dense': evaluate(cases, dense, pool), 'hybrid': evaluate(cases, hybrid, pool), 'cases': details}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(f'Wrote {out}')
    for name in ('dense', 'hybrid'):
        print(name, result[name]['metrics']['likely_exact'])

if __name__ == '__main__':
    main()
