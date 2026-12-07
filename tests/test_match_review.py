"""match_review: validation, decisions, the runner's run folder and the flag adapter reading it. No API calls."""
import asyncio
import unicodedata
import json
from pathlib import Path

import pyarrow.parquet as pq
import pytest

from collector.schemas import MATCH_FLAGS
from match_review import cache as cache_mod
from match_review.decide import decide
from match_review.evaluate import score_case
from match_review.policy import load as load_policy
from match_review.run import EventPair, run
from match_review.schema import (Answer, ChecklistAnswer, Divergence, Label, MarketReading, MatchReview, Operator,
                                 Payout, ReviewResponse, Scope, SentenceLabel, Topic)
from match_review.sentences import index, number
from match_review.validate import find_failures
from nonsports import flag as nonsports_flag
from proposer.contract import Event
from proposer.response import Relationship

K_UID, P_UID = 'KALSHI:KXBTCD-26DEC0317-T59999.99', 'POLYUS:3165075'
K_RULES = ('If the simple average of the sixty seconds of BRTI before 5 PM EST is above 59999.99 at 5 PM EST on Dec 3, '
           '2026, then the market resolves to Yes. The official and final value is the average of these prices.')
P_RULES = ('This market will settle to Yes if the price of Bitcoin is at or above $60,000 at 5:00PM ET on Dec 3, 2026. '
           'The official and final value is the simple average of these prices, rounded to the nearest 2 decimal places.')


def event(uid, market_uid, rules):
    return Event.model_validate({'event_uid': uid, 'title': 'BTC Dec 3', 'category': 'Crypto', 'markets': [
        {'market_uid': market_uid, 'market_title': 't', 'yes_means': 'y', 'rules': rules,
         'close_time_ms': 1_796_335_200_000, 'rules_hash': f'hash-{market_uid}'}]})


KALSHI = event('KALSHI:KXBTCD-26DEC0317', K_UID, K_RULES)
POLYUS = event('POLYUS:341050', P_UID, P_RULES)
SENT = index(number(KALSHI, 'K'), number(POLYUS, 'P'))


@pytest.fixture(scope='module')
def policy():
    return load_policy()


def reading(uid, op='>=', value='60000', day='2026-12-03', sids=None, whole=False, problem=None):
    return MarketReading(market_uid=uid, yes_condition='price at or above', subject='BTC', threshold_operator=Operator(op),
                         threshold_value=None if op == 'none' else value, unit='USD', observation_date=day,
                         observation_time='5 PM ET', source='CF Benchmarks BRTI', whole_numbers=whole, text_problem=problem,
                         sentence_ids=sids if sids is not None else (['K1.1'] if uid.startswith('KALSHI') else ['P1.1']))


def checklist(overrides=None):
    overrides = overrides or {}
    return [ChecklistAnswer(topic=t, answer=overrides.get(t, Answer.same), kalshi='k', polyus='p', sentence_ids=['K1.1', 'P1.1'])
            for t in Topic]


def divergence(scope=Scope.exceptional, situation='The average lands between 59999.99 and 59999.995 (rounding)',
               why='the price must land in a half-cent window', question=None, window_end=None):
    return Divergence(situation=situation, scope=scope, why_rare=why, kalshi_yes_pays=Payout.one, polyus_yes_pays=Payout.zero,
                      sentence_ids=['K1.1', 'P1.2'], fact_question=question, window_end=window_end)


def answer(divergences=(), k=None, p=None, relationship=Relationship.identical, check=None, labels=None):
    k = k or reading(K_UID, '>', '59999.99')
    p = p or reading(P_UID, '>=', '60000')
    match = MatchReview(kalshi_legs=[K_UID], polyus_legs=[P_UID], checklist=check or checklist(),
                        divergences=list(divergences), relationship=relationship, summary='same bet')
    labels = labels if labels is not None else [SentenceLabel(sentence_id=s, label=Label.field, note='') for s in SENT]
    return ReviewResponse(readings=[k, p], matches=[match], sentence_labels=labels)


def test_policy_and_sentence_ids(policy):
    assert policy['scopes']['ordinary'] == 'rejected'
    assert set(SENT) == {'K1.1', 'K1.2', 'P1.1', 'P1.2'}


def test_valid_answer_has_no_failures():
    assert find_failures(answer([divergence()]), KALSHI, POLYUS, SENT) == []


def test_validation_catches_omissions_and_bad_citations():
    bad = answer([divergence()], labels=[SentenceLabel(sentence_id='K1.1', label=Label.field, note='')])
    failures = find_failures(bad, KALSHI, POLYUS, SENT)
    assert any('K1.2 of leg' in f and 'no label' in f for f in failures)
    bad = answer(check=checklist()[1:])
    assert any('checklist is missing source' in f for f in find_failures(bad, KALSHI, POLYUS, SENT))
    bad = answer(k=reading(K_UID, '>', '59,999.99'))
    assert any('not a plain decimal' in f for f in find_failures(bad, KALSHI, POLYUS, SENT))
    bad = answer(k=reading(K_UID, '>', '59999.99', sids=['P1.1']))
    assert any('not one of its own sentences' in f for f in find_failures(bad, KALSHI, POLYUS, SENT))


def test_leos_checks_apply():
    bad = answer()
    bad.matches[0].kalshi_legs = ['KALSHI:NOT-IN-EVENT']
    assert any('is not in the Kalshi event' in f for f in find_failures(bad, KALSHI, POLYUS, SENT))


def _decide(a, policy):
    return decide(a.matches[0], {r.market_uid: r for r in a.readings}, SENT, policy)


def test_boundary_only_threshold_is_approved_with_exceptional(policy):
    d = _decide(answer([divergence()]), policy)
    assert (d.decision, d.tier, d.eligibility, d.size_cap) == ('approved_with_exceptional', 'Minor', 'eligible_capped', 1000)
    assert d.code_checks_passed and d.clause_keys and d.clause_keys[0].startswith('clause|')
    assert any(r['check'] == 'threshold_boundary' for r in d.reasons)


def test_no_divergence_is_approved(policy):
    d = _decide(answer(k=reading(K_UID, '>=', '60000')), policy)
    assert (d.decision, d.tier, d.eligibility, d.size_cap) == ('approved', 'Equivalent', 'eligible', None)


def test_ordinary_divergence_rejects(policy):
    hegseth = divergence(Scope.ordinary, 'Departure announced in December, he leaves in January', '')
    d = _decide(answer([hegseth]), policy)
    assert (d.decision, d.tier, d.eligibility) == ('rejected', 'Blocking', 'excluded')
    assert not d.code_checks_passed


def test_code_rejects_different_strike_and_date_even_if_the_model_does_not(policy):
    assert _decide(answer(p=reading(P_UID, '>=', '65000')), policy).decision == 'rejected'
    assert _decide(answer(p=reading(P_UID, '>=', '60000', day='2026-12-04')), policy).decision == 'rejected'


def test_checklist_different_must_be_explained(policy):
    assert _decide(answer(check=checklist({Topic.timing: Answer.different})), policy).decision == 'unsure'
    explained = answer([divergence()], check=checklist({Topic.threshold: Answer.different}))
    assert _decide(explained, policy).decision == 'approved_with_exceptional'


def test_complementary_thresholds(policy):
    a = answer(k=reading(K_UID, '>', '60000'), p=reading(P_UID, '<=', '60000'), relationship=Relationship.complementary)
    assert _decide(a, policy).decision == 'approved'
    a = answer(k=reading(K_UID, '>', '60000'), p=reading(P_UID, '>=', '60000'), relationship=Relationship.complementary)
    assert _decide(a, policy).decision == 'rejected'


def test_unsure_cases(policy):
    storm = divergence(situation='The game is postponed by a storm', why='a storm must hit on the day')
    assert _decide(answer([storm]), policy).decision == 'unsure'                # watch list
    assert _decide(answer(p=reading(P_UID, 'none'), check=checklist({Topic.threshold: Answer.not_stated})), policy).decision == 'unsure'
    assert _decide(answer(check=checklist({Topic.yes_side: Answer.not_stated})), policy).decision == 'unsure'
    unit = reading(P_UID, '>=', '60000')
    unit.unit = 'EUR'
    assert _decide(answer(p=unit), policy).decision == 'unsure'


def test_percent_and_percentage_points_match_for_a_margin_but_not_for_a_change(policy):
    k, p = reading(K_UID, '>=', '18'), reading(P_UID, '>=', '18')
    k.unit, p.unit = 'percentage points', '%'
    k.yes_condition = p.yes_condition = 'the Democratic candidate wins by at least 18'
    assert _decide(answer(k=k, p=p), policy).decision == 'approved'
    k.yes_condition = p.yes_condition = 'the unemployment rate rises by at least 18'
    assert _decide(answer(k=k, p=p), policy).decision == 'unsure'
    k.unit = 'bps'
    k.yes_condition = p.yes_condition = 'the Democratic candidate wins by at least 18'
    assert _decide(answer(k=k, p=p), policy).decision == 'unsure'


class FakeClient:
    """Returns the queued answers in order and counts calls."""

    name = 'fake'

    def __init__(self, *answers):
        self.answers, self.calls = list(answers), 0

    async def review(self, messages):
        self.calls += 1
        return self.answers.pop(0) if len(self.answers) > 1 else self.answers[0]


def _run(client, policy, tmp_path, cache=None, run_id='t'):
    pair = EventPair(KALSHI, POLYUS, 1, 0.9)
    return asyncio.run(run([pair], client, policy, tmp_path, cache, concurrency=2, run_id=run_id))


def test_run_writes_the_folder_nonsports_flag_reads(policy, tmp_path):
    client = FakeClient(answer([divergence()]))
    summary = _run(client, policy, tmp_path)
    folder = Path(summary['folder'])
    assert summary['decisions'] == {'approved_with_exceptional': 1} and client.calls == 2       # first look + second look
    table = pq.read_table(folder / 'match_flags.parquet')
    assert table.schema.equals(MATCH_FLAGS)
    row = table.to_pylist()[0]
    assert row['pair_id'] == f'{K_UID}__{P_UID}' and row['rules_review_status'] == 'eligible_capped'
    assert row['kalshi_rules_hash'] == f'hash-{K_UID}' and row['is_active'] is False
    rows, reviews = nonsports_flag.read_run(folder)
    review = reviews[row['pair_id']]
    assert review['size_cap'] == 1000 and review['outcome_verification']['passed'] is True
    open_market = {'open': True, 'rules_hash': None, 'close_ms': 1_796_335_200_000, 'category': 'Crypto', 'title': 't'}
    now = 1_796_300_000_000
    for mode in ('strict', 'accepted-risk'):
        assert nonsports_flag.qualify(rows[0], review, open_market, open_market, now, 30, mode) is None


def test_run_into_the_pipeline_folder_and_the_cap_reaches_the_paper_trader(policy, tmp_path, monkeypatch):
    from arb import paper

    folder = tmp_path / 'run-abc'
    folder.mkdir()
    (folder / 'candidates.json').write_text('{}')            # the judge pipeline's files stay in place
    pair = EventPair(KALSHI, POLYUS, 1, 0.9)
    summary = asyncio.run(run([pair], FakeClient(answer([divergence()])), policy, tmp_path / 'unused', None,
                              concurrency=2, folder=folder))
    assert Path(summary['folder']) == folder and summary['run_id'] == 'abc'
    assert (folder / 'candidates.json').exists() and (folder / 'reviews.json').exists()
    assert not (tmp_path / 'unused').exists()
    rows, reviews = nonsports_flag.read_run(folder)
    info = {'open': True, 'rules_hash': None, 'close_ms': 1_796_335_200_000, 'category': 'Crypto', 'title': 't'}
    monkeypatch.setattr(nonsports_flag, 'catalog_info', lambda platform, uids: {u: info for u in uids})
    wanted, _ = nonsports_flag.wanted_rows(folder, rows, reviews, 1_796_300_000_000)
    assert [paper.note_cap(w['note']) for w in wanted.values()] == [1000]
    with pytest.raises(ValueError, match='already holds'):
        asyncio.run(run([pair], FakeClient(answer()), policy, tmp_path, None, concurrency=1, folder=folder))


def test_second_look_disagreement_holds_the_pair(policy, tmp_path):
    hegseth = divergence(Scope.ordinary, 'announcement before departure', '')
    summary = _run(FakeClient(answer(), answer([hegseth])), policy, tmp_path)
    reviews = json.loads((Path(summary['folder']) / 'reviews.json').read_text())
    assert reviews[0]['decision'] == 'unsure' and reviews[0]['second_look'] == 'rejected'


def test_rejected_pairs_make_one_call_and_retry_once_on_failed_checks(policy, tmp_path):
    invalid = answer(labels=[])
    client = FakeClient(invalid, answer([divergence(Scope.ordinary, 'different measure', '')]))
    summary = _run(client, policy, tmp_path)
    assert client.calls == 2 and summary['decisions'] == {'rejected': 1}       # retry, no second look for a rejection
    client = FakeClient(invalid)
    summary = _run(client, policy, tmp_path, run_id='t2')
    assert client.calls == 2 and summary['event_pairs_failed'] == 1 and summary['pairs'] == 0


def test_cache_means_a_rerun_makes_no_calls(policy, tmp_path):
    cache = tmp_path / 'cache.sqlite3'
    _run(FakeClient(answer()), policy, tmp_path, cache, run_id='a')
    again = FakeClient(answer())
    summary = _run(again, policy, tmp_path, cache, run_id='b')
    assert again.calls == 0 and summary['cache_hits'] == 2


def test_cache_key_changes_with_the_client_and_look():
    msgs = [{'role': 'user', 'content': 'x'}]
    assert len({cache_mod.key('a', msgs, 1), cache_mod.key('b', msgs, 1), cache_mod.key('a', msgs, 2)}) == 3


def test_evaluation_scoring():
    case = {'name': 'hegseth', 'pair_id': 'p', 'expected_decisions': ['rejected'],
            'must_find': [{'scope': 'ordinary', 'any_of': ['announc']}]}
    review = {'pair_id': 'p', 'decision': 'rejected',
              'findings': [{'check': 'ordinary_divergence', 'reason': 'Announced in December, leaves in January'}]}
    assert score_case(case, [review], None) | {} == {'case': 'hegseth', 'decision': 'rejected', 'expected': ['rejected'],
                                                     'decision_ok': True, 'must_find': 1, 'found': 1, 'unsafe': False, 'error': None}
    assert score_case(case, [{**review, 'decision': 'approved', 'findings': []}], None)['unsafe'] is True


def test_known_cases_file_is_valid_and_has_no_held_out_rows():
    data = json.loads((Path(__file__).parents[1] / 'evaluation' / 'match_review' / 'known_divergences.json').read_text())
    held_out = {f'US50-{n:02d}' for n in (8, 9, 10, 15, 21, 22, 24, 26, 28, 29, 32, 33, 34, 48, 49, 50)}
    for case in data['cases']:
        Event.model_validate(case['kalshi_event'])
        Event.model_validate(case['polyus_event'])
        assert not any(h in case['source'] for h in held_out)


# ---------------------------------------------------------------- search agent
from match_review.search import Estimate, SearchAnswer, Source  # noqa: E402
from proposer.llm import ProposerCallError  # noqa: E402


class FakeSearch:
    name = 'fake-search'

    def __init__(self, p='0.005', estimate=Estimate.estimated, sources=True, fail=False, settled=None, questions=None,
                 period_start=None, current=None):
        self.p, self.est, self.sources, self.fail, self.calls, self.settled = p, estimate, sources, fail, 0, settled
        self.questions, self.period_start, self.current = list(questions or []), period_start, current

    async def search(self, messages):
        self.calls += 1
        if self.fail:
            raise ProposerCallError('down')
        # By default the agent asks about exactly the situation it was given; `questions` scripts other answers.
        question = self.questions.pop(0) if self.questions else json.loads(messages[1]['content'])['situation']
        return SearchAnswer(question=question, occurrences='2', out_of='380 meetings', period='1978-2026', settled_outcome=self.settled,
                            period_start=self.period_start, current_period_data=self.current,
                            probability_upper=self.p if self.est is Estimate.estimated else None, estimate=self.est,
                            reasoning='r', sources=[Source(title='Fed', url='https://www.federalreserve.gov/x')] if self.sources else [])


def _run_search(policy, tmp_path, search, run_id='s', pairs=1, cache=None, client=None):
    client = client or FakeClient(answer([divergence()]))
    batch = [EventPair(KALSHI, POLYUS, 1, 0.9)] * pairs
    summary = asyncio.run(run(batch, client, policy, tmp_path, cache, concurrency=2, run_id=run_id, search_client=search))
    reviews = json.loads((Path(summary['folder']) / 'reviews.json').read_text())
    return summary, reviews[0], client


def test_rare_risk_stays_approved_and_records_the_estimate(policy, tmp_path):
    summary, review, client = _run_search(policy, tmp_path, FakeSearch('0.005'))
    assert review['decision'] == 'approved_with_exceptional' and review['size_cap'] == 1000
    assert review['exceptional_risks'][0]['estimate']['probability_upper'] == '0.005'
    assert summary['search_calls'] == 1 and client.calls == 2            # first look + second look


def test_risk_between_one_and_ten_percent_is_approved_with_its_risk_recorded(policy, tmp_path):
    summary, review, client = _run_search(policy, tmp_path, FakeSearch('0.05'))
    assert review['decision'] == 'approved_with_exceptional' and review['max_risk'] == 0.05
    _, small, _ = _run_search(policy, tmp_path, FakeSearch('0.005'), run_id='small')
    assert small['max_risk'] is None                                    # at or below 1%: no edge condition


def test_risk_above_the_ceiling_holds_the_pair_without_a_second_look(policy, tmp_path):
    summary, review, client = _run_search(policy, tmp_path, FakeSearch('0.2'))
    assert review['decision'] == 'unsure' and any(f['check'] == 'search_not_rare' for f in review['findings'])
    assert review['max_risk'] is None and client.calls == 1


def test_fact_check_needs_a_trusted_source_and_is_keyed_by_the_rule():
    from match_review.factcheck import FactAnswer, Verdict, check, question_key, trusted

    assert trusted('https://www.bls.gov/cpi', []) and trusted('https://gasprices.aaa.com/x', ['aaa.com'])
    assert not trusted('https://someblog.com/aaa.com', ['aaa.com']) and not trusted('https://notaaa.com', ['aaa.com'])
    blog = FactAnswer(question='q', period_checked=None, verdict=Verdict.did_not_happen, reasoning='r',
                      sources=[Source(title='blog', url='https://someblog.com/gas')])
    assert check(blog, ['aaa.com'])['verdict'] == 'unknown'
    quotes = ['K1.1 rule text', 'P1.2 rule text']
    assert question_key('Did X happen?', '2026-10-26', quotes) == question_key('Was X ever seen?', '2026-10-26', quotes[::-1])


def test_cannot_estimate_follows_the_policy(policy, tmp_path):
    _, review, _ = _run_search(policy, tmp_path, FakeSearch(estimate=Estimate.cannot_estimate))
    assert review['decision'] == 'approved_with_exceptional'
    strict = {**policy, 'search': {**policy['search'], 'cannot_estimate': 'hold'}}
    _, review, _ = _run_search(strict, tmp_path, FakeSearch(estimate=Estimate.cannot_estimate), run_id='s2')
    assert review['decision'] == 'unsure'


def test_estimates_without_sources_or_failed_searches_count_as_cannot_estimate(policy, tmp_path):
    _, review, _ = _run_search(policy, tmp_path, FakeSearch('0.001', sources=False))
    assert review['exceptional_risks'][0]['estimate']['estimate'] == 'cannot_estimate'
    _, review, _ = _run_search(policy, tmp_path, FakeSearch(fail=True), run_id='s2')
    assert review['exceptional_risks'][0]['estimate']['search_failed'] and review['decision'] == 'approved_with_exceptional'


def test_one_search_per_clause_across_pairs_and_runs(policy, tmp_path):
    search = FakeSearch('0.005')
    cache = tmp_path / 'c.sqlite3'
    summary, _, _ = _run_search(policy, tmp_path, search, pairs=3, cache=cache)
    assert search.calls == 1 and summary['search_calls'] == 1
    _run_search(policy, tmp_path, search, run_id='s2', cache=cache)
    assert search.calls == 1


def test_search_is_skipped_for_rejected_and_plain_approved_pairs(policy, tmp_path):
    search = FakeSearch('0.9')
    _run_search(policy, tmp_path, search, client=FakeClient(answer([divergence(Scope.ordinary, 'different measure', '')])))
    _run_search(policy, tmp_path, search, run_id='s2', client=FakeClient(answer(k=reading(K_UID, '>=', '60000'))))
    assert search.calls == 0


def test_event_pairs_run_concurrently(policy, tmp_path):
    class Slow:
        name, live, peak = 'slow', 0, 0

        async def review(self, messages):
            Slow.live += 1
            Slow.peak = max(Slow.peak, Slow.live)
            await asyncio.sleep(0.05)
            Slow.live -= 1
            return answer()

    pairs = [EventPair(KALSHI, POLYUS, 1, 0.9)] * 8
    asyncio.run(run(pairs, Slow(), policy, tmp_path, None, concurrency=4, run_id='c'))
    assert Slow.peak == 4


def test_date_on_one_side_is_a_note_a_hold_or_an_exceptional_risk(policy):
    k = reading(K_UID, '>', '59999.99')
    k.observation_date = None
    assert _decide(answer(k=k), policy).decision == 'approved'                                  # timing same
    held = _decide(answer(k=k, check=checklist({Topic.timing: Answer.different}), divergences=[divergence()]), policy)
    assert held.decision == 'unsure' and 'date_one_side' in [r['check'] for r in held.reasons]
    silent = _decide(answer(k=k, check=checklist({Topic.timing: Answer.not_stated})), policy)  # a venue is silent
    assert silent.decision == 'approved_with_exceptional' and silent.size_cap == 1000
    risk = silent.exceptional[0]
    assert risk['source'] == 'date_one_side' and '2026-12-03' in risk['situation'] and risk['polyus_yes_pays'] == '0'


def test_threshold_on_one_side_holds_only_when_the_threshold_is_not_the_same(policy):
    p = reading(P_UID, 'none')
    assert _decide(answer(p=p), policy).decision == 'approved'                                  # checklist: same
    held = _decide(answer(p=p, check=checklist({Topic.threshold: Answer.not_stated})), policy)
    assert held.decision == 'unsure' and 'threshold_one_side' in [r['check'] for r in held.reasons]


def test_accepted_risk_is_approved_with_the_cap_and_not_searched(policy, tmp_path):
    shutdown = divergence(situation='A government shutdown delays the CPI release past the deadline',
                          why='shutdowns that delay the data are rare')
    decision = _decide(answer([shutdown]), policy)
    assert decision.decision == 'approved_with_exceptional' and decision.size_cap == 1000
    assert decision.exceptional[0]['accepted'] == 'government_shutdown_data_delay'
    search = FakeSearch(p='0.5')                               # would hold the pair if it were asked
    pair = EventPair(KALSHI, POLYUS, 1, 0.9)
    summary = asyncio.run(run([pair], FakeClient(answer([shutdown])), policy, tmp_path, None, concurrency=1,
                              run_id='acc', search_client=search))
    assert search.calls == 0 and summary['decisions'] == {'approved_with_exceptional': 1}


def test_large_events_are_split_and_every_market_pair_is_still_covered():
    from match_review.run import _chunks

    big = KALSHI.model_copy(update={'markets': tuple(KALSHI.markets[0].model_copy(update={'market_uid': f'KALSHI:K-{i}'})
                                                     for i in range(23))})
    parts = _chunks(big, 10)
    assert [len(p.markets) for p in parts] == [10, 10, 3]
    assert [m.market_uid for p in parts for m in p.markets] == [m.market_uid for m in big.markets]
    assert _chunks(big, 0) == [big] and _chunks(KALSHI, 10) == [KALSHI]


class FakeFacts:
    name = 'fake-facts'

    def __init__(self, verdict='did_not_happen', sources=True):
        from match_review.factcheck import Verdict
        self.verdict, self.sources, self.calls = Verdict(verdict), sources, 0

    async def search(self, messages):
        from match_review.factcheck import FactAnswer
        self.calls += 1
        return FactAnswer(question='q', period_checked='2026-01-01 to 2026-10-26', verdict=self.verdict, reasoning='daily AAA history',
                          sources=[Source(title='AAA', url='https://gasprices.aaa.com/x')] if self.sources else [])


GAS = dict(scope=Scope.ordinary, situation='The price is above $4.20 before Oct 27 only', why='',
           question='Did the AAA Texas average exceed $4.20 on any day from 2026-01-01 to 2026-10-26?', window_end='2026-10-26')


def _run_facts(policy, tmp_path, facts, divergences, run_id='f'):
    summary = asyncio.run(run([EventPair(KALSHI, POLYUS, 1, 0.9)], FakeClient(answer(divergences)), policy, tmp_path, None,
                              concurrency=1, run_id=run_id, fact_client=facts))
    return summary, json.loads((Path(summary['folder']) / 'reviews.json').read_text())[0]


def test_fact_check_clears_a_past_only_divergence_and_caps_the_pair(policy, tmp_path):
    facts = FakeFacts('did_not_happen')
    summary, review = _run_facts(policy, tmp_path, facts, [divergence(**GAS)])
    assert review['decision'] == 'approved_with_exceptional' and review['size_cap'] == 1000
    assert review['exceptional_risks'][0]['accepted'] == 'fact_checked_did_not_happen'
    assert facts.calls == 1 and summary['fact_check_calls'] == 1          # second look reuses the answer


@pytest.mark.parametrize('verdict, sources', [('happened', True), ('unknown', True), ('still_open', True), ('did_not_happen', False)])
def test_fact_check_leaves_the_pair_rejected_otherwise(policy, tmp_path, verdict, sources):
    _, review = _run_facts(policy, tmp_path, FakeFacts(verdict, sources), [divergence(**GAS)], run_id=f'{verdict}{sources}')
    assert review['decision'] == 'rejected'


def test_fact_check_is_not_asked_when_it_cannot_help(policy, tmp_path):
    facts = FakeFacts('did_not_happen')
    no_question = {**GAS, 'question': None, 'window_end': None}
    _, review = _run_facts(policy, tmp_path, facts, [divergence(**GAS), divergence(**no_question)], run_id='a')
    assert review['decision'] == 'rejected'                               # one divergence cannot be checked
    future = {**GAS, 'window_end': '2999-01-01'}
    _, review = _run_facts(policy, tmp_path, facts, [divergence(**future)], run_id='b')
    assert review['decision'] == 'rejected'                               # period not over: no call
    assert facts.calls == 0


def test_second_look_unsure_or_missing_is_recorded_not_a_veto(policy, tmp_path):
    storm = divergence(situation='The game is postponed by a storm', why='a storm must hit on the day')   # watch list -> unsure
    summary = _run(FakeClient(answer(), answer([storm])), policy, tmp_path, run_id='u')
    review = json.loads((Path(summary['folder']) / 'reviews.json').read_text())[0]
    assert review['decision'] == 'approved' and review['second_look'] == 'unsure'
    assert any(f['check'] == 'second_look' and f['tier'] == 'Equivalent' for f in review['findings'])
    empty = ReviewResponse(readings=[], matches=[], sentence_labels=[])
    summary = _run(FakeClient(answer(), empty), policy, tmp_path, run_id='m')
    review = json.loads((Path(summary['folder']) / 'reviews.json').read_text())[0]
    assert review['decision'] == 'approved' and review['second_look'] == 'missing'



def _event(uid, labels, platform='KALSHI'):
    base = (KALSHI if platform == 'KALSHI' else POLYUS).markets[0]
    markets = tuple(base.model_copy(update={'market_uid': f'{uid}-{i}', 'market_title': f'Thing ({label})' if platform == 'POLYUS' else 'Thing',
                                            'yes_means': label}) for i, label in enumerate(labels))
    return (KALSHI if platform == 'KALSHI' else POLYUS).model_copy(update={'event_uid': uid, 'markets': markets})


def test_two_large_ladders_are_matched_by_strike_range_not_crossed():
    from match_review.run import _crossed, _parts

    k = _event('KALSHI:L', [f'${v:,} or above' for v in range(50_000, 70_000, 250)])          # 80 strikes
    p = _event('POLYUS:9', [f'${v:,} to ${v + 99.99:,}' for v in range(66_000, 68_400, 100)], 'POLYUS')   # 24
    parts = _parts(k, p, 10)
    assert len(parts) < len(_crossed(k, p, 10)) / 3
    assert all(len(a.markets) <= 10 and len(b.markets) <= 10 for a, b in parts)
    covered = {(x.market_uid, y.market_uid) for a, b in parts for x in a.markets for y in b.markets}
    near = {(x.market_uid, y.market_uid) for x in k.markets for y in p.markets
            if abs(float(x.yes_means[1:].split()[0].replace(',', '')) - float(y.yes_means[1:].split()[0].replace(',', ''))) <= 250}
    assert near <= covered                                                               # every nearby strike pair shares a call


def test_two_large_name_lists_are_matched_by_name_and_accents_do_not_matter():
    from match_review.run import _parts

    names = ['Ana Brnabić', 'Aleksandar Vučić', 'Miloš Vučević', 'Siniša Mali', 'Dragan Đilas', 'Nebojša Zelenović',
             'Zdravko Ponoš', 'Savo Manojlović', 'Branimir Nestorović', 'Miroslav Aleksić', 'Vladimir Đukanović', 'Ivica Dačić']
    k = _event('KALSHI:N', names)
    p = _event('POLYUS:7', [unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode() for n in reversed(names)], 'POLYUS')
    parts = _parts(k, p, 10)
    covered = {(x.yes_means, unicodedata.normalize('NFKD', y.yes_means)) for a, b in parts for x in a.markets for y in b.markets}
    for n in names:
        assert any(x == n for x, _ in covered)
    pairs = {(a_m.market_uid, b_m.market_uid) for a, b in parts for a_m in a.markets for b_m in b.markets}
    by_name = {m.yes_means: m.market_uid for m in p.markets}
    for m in k.markets:
        plain = unicodedata.normalize('NFKD', m.yes_means).encode('ascii', 'ignore').decode()
        assert (m.market_uid, by_name[plain]) in pairs


def test_unreadable_large_events_fall_back_to_crossing_every_part():
    from match_review.run import _crossed, _parts

    k = _event('KALSHI:X', ['Yes'] * 12)
    p = _event('POLYUS:8', ['42'] * 11, 'POLYUS')
    assert len(_parts(k, p, 10)) == len(_crossed(k, p, 10)) == 4


def test_search_budget_holds_the_pairs_it_cannot_cover(policy, tmp_path):
    policy = {**policy, 'search': {**policy['search'], 'max_calls_per_run': 0}}
    summary, review, _ = _run_search(policy, tmp_path, FakeSearch('0.005'), run_id='budget')
    assert review['decision'] == 'unsure' and any(f['check'] == 'search_budget' for f in review['findings'])
    assert summary['search_calls'] == 0 and summary['search_budget_refused'] == 1


def test_fact_check_budget_leaves_the_pair_rejected(policy, tmp_path):
    policy = {**policy, 'fact_check': {**policy['fact_check'], 'max_calls_per_run': 0}}
    facts = FakeFacts('did_not_happen')
    summary, review = _run_facts(policy, tmp_path, facts, [divergence(**GAS)], run_id='fbudget')
    assert review['decision'] == 'rejected' and facts.calls == 0 and summary['fact_check_budget_refused'] == 1


def test_zero_needs_the_settled_outcome(policy, tmp_path):
    _, review, _ = _run_search(policy, tmp_path, FakeSearch('0'), run_id='z0')
    est = review['exceptional_risks'][0]['estimate']
    assert est['estimate'] == 'cannot_estimate' and est['downgraded'] == 'zero without the settled outcome'
    _, review, _ = _run_search(policy, tmp_path, FakeSearch('0', settled='CF Benchmarks settled at $61.42'), run_id='z1')
    assert review['exceptional_risks'][0]['estimate']['probability_upper'] == '0'


def test_the_ceiling_applies_to_the_total_risk(policy):
    from match_review.decide import Decision, apply_estimates

    d = Decision(decision='approved_with_exceptional', tier='Minor', eligibility='eligible_capped', reasons=[],
                 exceptional=[{'situation': s, 'key': s, 'estimate': {'estimate': 'estimated', 'probability_upper': '0.06'}}
                              for s in ('a', 'b')], size_cap=1000)
    apply_estimates(d, policy)
    assert d.decision == 'unsure' and any(r['check'] == 'risk_total' for r in d.reasons)


def test_closed_markets_are_not_reviewed():
    from match_review.run import _open

    closes = KALSHI.markets[0].close_time_ms
    assert _open(KALSHI, closes - 1) is KALSHI
    assert _open(KALSHI, closes) is None
    mixed = KALSHI.model_copy(update={'markets': (KALSHI.markets[0], KALSHI.markets[0].model_copy(
        update={'market_uid': 'KALSHI:LATER', 'close_time_ms': closes + 10}))})
    assert [m.market_uid for m in _open(mixed, closes).markets] == ['KALSHI:LATER']



# ---------------------------------------------------------------- 2026-12-06 fixes: text problems, whole numbers,
# search question check, periods underway

def test_a_text_problem_holds_the_pair(policy):
    bad = reading(K_UID, '>', '59999.99', problem='The title says ">25bps" but the rule says "25bps"')
    d = decide(answer(k=bad).matches[0], {r.market_uid: r for r in answer(k=bad).readings}, SENT, policy)
    assert d.decision == 'unsure' and any(r['check'] == 'text_problem' for r in d.reasons)


def test_whole_numbers_make_more_than_5_and_at_least_6_the_same(policy):
    def run_case(whole, relationship=Relationship.identical, p_op='>=', p_value='6'):
        a = answer(k=reading(K_UID, '>', '5', whole=whole), p=reading(P_UID, p_op, p_value, whole=whole), relationship=relationship)
        return decide(a.matches[0], {r.market_uid: r for r in a.readings}, SENT, policy)
    assert run_case(True).decision == 'approved'
    assert run_case(False).decision == 'rejected'                       # prices: 5.5 pays on Kalshi only
    assert run_case(True, Relationship.complementary, '<', '6').decision == 'approved'   # NO of "< 6" is ">= 6"
    assert run_case(True, p_value='7').decision == 'rejected'


def test_search_question_with_other_numbers_is_asked_again_then_held(policy, tmp_path):
    wrong = 'Will the average land between 59999.98 and 59999.985?'
    search = FakeSearch('0.005', questions=[wrong, wrong])
    _, review, _ = _run_search(policy, tmp_path, search)
    assert search.calls == 2 and review['decision'] == 'unsure'
    assert any(f['check'] == 'search_mismatch' for f in review['findings'])
    fixed = FakeSearch('0.005', questions=[wrong])                     # the retry names the right numbers
    _, review, _ = _run_search(policy, tmp_path, fixed, run_id='s2')
    assert fixed.calls == 2 and review['decision'] == 'approved_with_exceptional'


def test_each_strike_gets_its_own_search():
    from match_review.search import risk_key, situation_numbers
    a = {'key': 'clause|x', 'situation': 'The total is exactly 200 transit calls for Nov 30-Dec 6, 2026.'}
    b = {**a, 'situation': 'The total is exactly 180 transit calls for Nov 30-Dec 6, 2026.'}
    assert situation_numbers(a['situation']) == ['200']                 # days and years are not compared
    assert risk_key(a, '<=7d', 'c') != risk_key(b, '<=7d', 'c')
    assert risk_key(a, '<=7d', 'c') == risk_key(dict(a), '<=7d', 'c')


def test_a_period_underway_needs_its_data_so_far(policy, tmp_path):
    from match_review import search as search_mod
    started = FakeSearch('0.005', period_start='2020-01-01')
    _, review, _ = _run_search(policy, tmp_path, started)
    assert review['decision'] == 'unsure' and any(f['check'] == 'search_period_underway' for f in review['findings'])
    with_data = FakeSearch('0.002', period_start='2020-01-01', current='140 counted with one day left: 200 is out of reach')
    _, review, _ = _run_search(policy, tmp_path, with_data, run_id='s2')
    assert review['decision'] == 'approved_with_exceptional'
    later = FakeSearch('0.005', period_start='2999-01-01')             # not started: past periods are enough
    _, review, _ = _run_search(policy, tmp_path, later, run_id='s3')
    assert review['decision'] == 'approved_with_exceptional'
    # A cached answer from before its period started is not reused once the period is underway.
    assert search_mod._usable({'period_start': '2999-01-01'}, '2026-12-06')
    assert not search_mod._usable({'period_start': '2026-12-01'}, '2026-12-06')


def test_whole_numbers_keep_a_boundary_difference_a_boundary(policy):
    a = answer(k=reading(K_UID, '>', '200', whole=True), p=reading(P_UID, '>=', '200', whole=True),
               divergences=[divergence(situation='The total is exactly 200')])
    d = decide(a.matches[0], {r.market_uid: r for r in a.readings}, SENT, policy)
    assert d.decision == 'approved_with_exceptional'
    assert any(r['check'] == 'threshold_boundary' for r in d.reasons)


def test_kalshi_contract_terms_are_added_as_their_own_sentence():
    from match_review.run import contract_terms, with_terms
    assert contract_terms('custom', None, None, '{"Hike": ">25"}') == 'Hike >25'
    assert contract_terms('between', 61000.0, 61999.99, None) == 'strike type between, strike 61000 to 61999.99'
    assert contract_terms('greater', 200.0, float('nan'), None) == 'strike type greater, strike 200'
    assert contract_terms('custom', None, None, 'not json') is None and contract_terms(None, None, None, None) is None
    k = event('KALSHI:KXFED', 'KALSHI:KXFED-H26', 'If the Federal Reserve does a Hike of   25bps on December 08, 2027, then the market resolves to Yes.')
    p = event('POLYUS:9', 'POLYUS:1', 'Resolves Yes on a hike of 50 bps or more.')
    [pair] = with_terms([EventPair(k, p, 1, 1.0)], {'KALSHI:KXFED-H26': 'Hike >25'})
    sentences = [t for _, t in number(pair.kalshi, 'K')['KALSHI:KXFED-H26']]
    assert sentences[0].startswith("Contract terms (Kalshi's structured data for this market): Hike >25")
    assert len(sentences) == 2 and pair.polyus == p                       # the rule sentence is kept as is; Polymarket untouched
    assert with_terms([EventPair(k, p, 1, 1.0)], {})[0].kalshi == k
