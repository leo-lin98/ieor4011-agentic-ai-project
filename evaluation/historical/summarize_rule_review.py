"""Summarize the saved pair-review run against human and historical GPT-4.1 labels."""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

WORK = Path(__file__).resolve().parent / 'work'
SOURCE = Path(__file__).resolve().parent / 'source'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    run = json.loads(args.run.read_text())
    review_bytes = (WORK / 'risk-label-reviews.json').read_bytes()
    if hashlib.sha256(review_bytes).hexdigest() != run['metadata']['reviews_sha256']:
        raise ValueError('Human reviews changed since this run; restore the original snapshot to score it')
    humans = json.loads(review_bytes)['reviews']
    original = json.loads((SOURCE / 'OpenAIResponses_gpt-4.1.json').read_text())
    gpt = {r['ticker_kalshi']: {str(m['id']) for m in r['polymarket_markets']} for r in original}
    grouped = defaultdict(dict)
    for row in run['cases']:
        grouped[row['ticker']][row['candidate_id']] = row
    lines = ['# Settlement rule reviewer: historical cases', '',
             'Each selected candidate is reviewed as a one-to-one pair. A case is excluded only if all selected candidates are excluded. An error, missing result, or hold leaves it unresolved unless another candidate is eligible. GPT-4.1 labels came from a different run with a different candidate pool; capped cases have no direct old-label equivalent.', '',
             'The saved captures are later evidence, not verified historical rule versions. International Polymarket uses an internal US schema alias. Every pair is tested under a same-side hypothesis only, so an exclusion does not rule out a complementary relationship. Missing linked product terms and unset cap thresholds can produce holds.', '']
    counts = Counter()
    details = []
    for ticker, human in humans.items():
        rows = [grouped[ticker].get(i) for i in human['ids']]
        decisions = [r['result']['eligibility'] for r in rows if r and r.get('status') == 'reviewed']
        incomplete = len(decisions) != len(rows)
        if 'eligible' in decisions:
            result = 'match'
        elif 'eligible_capped' in decisions:
            result = 'capped'
        elif incomplete:
            result = 'incomplete'
        elif 'hold' in decisions:
            result = 'unsure'
        elif decisions and all(d == 'excluded' for d in decisions):
            result = 'rejected'
        else:
            result = 'unsure'
        counts[(human['decision'], result)] += 1
        old = gpt.get(ticker)
        if old is None:
            old_status = 'missing'
        elif human['decision'] == 'rejected':
            old_status = 'selected candidate(s) present' if old & set(human['ids']) else 'no selected candidate'
        else:
            old_status = 'selected set matched' if old == set(human['ids']) else 'different set or empty'
        details.append((ticker, human['decision'], result, len(rows), len(decisions), old_status))
    lines.extend(['## Case-level comparison', '', '| Your label | Reviewer match | Reviewer capped | Reviewer rejected | Reviewer unsure | Incomplete |', '|---|---:|---:|---:|---:|---:|'])
    for actual in ('match', 'capped', 'rejected', 'unsure'):
        lines.append('| ' + actual + ' | ' + ' | '.join(str(counts[(actual, result)]) for result in ('match', 'capped', 'rejected', 'unsure', 'incomplete')) + ' |')
    lines.extend(['', '## Historical GPT-4.1', '', 'The old run selected candidate sets rather than assigning settlement-risk tiers. For your rejected cases, overlap identifies whether it selected any candidate you rejected; no overlap is not proof it rejected every possible candidate. For your match cases, the whole selected set is compared. Capped cases are shown individually but excluded from these counts.', ''])
    for actual in ('match', 'rejected'):
        subset = [d for d in details if d[1] == actual]
        old_counts = Counter(d[5] for d in subset)
        lines.append(f'- {actual}: {dict(old_counts)} (n={len(subset)})')
    lines.extend(['', '## Cases', '', '| Contract | Your label | Reviewer | Pairs completed | Historical GPT-4.1 |', '|---|---|---|---:|---|'])
    for ticker, actual, pred, total, complete, old in details:
        lines.append(f'| {ticker} | {actual} | {pred} | {complete}/{total} | {old} |')
    lines.extend(['', '## Pair findings', ''])
    for ticker, human in humans.items():
        lines.extend([f'### {ticker} — your decision: {human["decision"]}', ''])
        for candidate in human['ids']:
            row = grouped[ticker].get(candidate)
            if not row:
                lines.append(f'- **{candidate}:** pending.')
                continue
            if row.get('status') != 'reviewed':
                lines.append(f'- **{candidate}:** {row.get("status")}: {row.get("error", "review incomplete")}')
                continue
            result = row['result']
            lines.append(f'- **{candidate}:** {result.get("eligibility")} (tier: {result.get("tier")}).')
            for judge in result.get('judge_runs', []):
                lines.append('  - Model proposed ' + str(judge.get('proposed_tier')) + ': ' + ' '.join(judge.get('rationale', '').split()))
            for finding in result.get('findings', []):
                if finding.get('tier') in ('Material', 'Blocking'):
                    lines.append('  - ' + str(finding.get('check')) + ': ' + ' '.join(str(finding.get('reason', '')).split()))
        lines.append('')
    args.output.write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines[:13]))


if __name__ == '__main__':
    main()
