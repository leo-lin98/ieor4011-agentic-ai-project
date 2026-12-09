"""Non-sports template keys (D16): one human decision covers every pair with the same two rule wordings, the Review
tab queues held templates, and the decision log exports as a labelled set."""
import json

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from collector import flags as F
from collector.schemas import MATCH_FLAGS
from nonsports import flag as NF
from nonsports import human as HUMAN
from nonsports import templates as T

NOW = 1_800_000_000_000
DAY = 86_400_000
K_RULES = "If the price of Bitcoin is above $60,000 at 12:00 PM ET on December 31, 2026, the market resolves to Yes."
P_RULES = "This market will resolve to Yes if Bitcoin is above $60,000 on Dec 31, 2026 at 12:00 PM ET.\n\nOutcome sourced from Coinbase."


def _row(pid, k, p, status="hold", tier="Material", rel="identical", kh="kh", ph="ph"):
    return {"pair_id": pid, "kalshi_market_uid": k, "polyus_market_uid": p, "market_identical": rel == "identical",
            "relationship": rel, "proposer_explanation": json.dumps({"summary": "same event"}), "judge_verdict": tier,
            "numeric_checks_passed": True, "rules_review_status": status, "human_review_status": None,
            "kalshi_rules_hash": kh, "polyus_rules_hash": ph, "flagged_ts": NOW, "updated_ts": NOW,
            "is_active": False, "source": NF.REVIEWED_SOURCE, "note": None}


def _catalog_row(uid, strike, plat, month="December"):
    rules_k = K_RULES.replace("60,000", strike).replace("December", month)
    rules_p = P_RULES.replace("60,000", strike).replace("Dec", month[:3])
    return {"market_uid": uid, "event_title": f"Bitcoin price at the end of {month}", "market_title": f"Above ${strike}",
            "market_question": f"Will Bitcoin be above ${strike}?", "yes_title": f"Above {strike}", "yes_side_label": None,
            "close_time_ms": NOW + 5 * DAY, "category": "Crypto", "market_url": None,
            "rules_primary": rules_k if plat == "KALSHI" else None, "rules_secondary": None,
            "description": rules_p if plat == "POLYUS" else None, "rules_disclaimer": None}


def _write_run(root, name, rows, reviews, catalog):
    run = root / name
    (run / "catalog").mkdir(parents=True)
    pq.write_table(pa.Table.from_pylist(rows, schema=MATCH_FLAGS), run / "match_flags.parquet")
    (run / "reviews.json").write_text(json.dumps(reviews))
    for plat in ("KALSHI", "POLYUS"):
        pq.write_table(pa.Table.from_pylist([c for c in catalog if c["market_uid"].startswith(plat)]), run / "catalog" / f"{plat}.parquet")
    return run


def test_template_key_ignores_numbers_dates_and_months_but_not_wording_or_relationship():
    base = T.template_key(K_RULES, P_RULES, "identical")
    assert len(base) == 16
    assert T.template_key(K_RULES.replace("60,000", "75,000"), P_RULES.replace("60,000", "75,000"), "identical") == base
    assert T.template_key(K_RULES.replace("December 31, 2026", "January 15, 2027"), P_RULES.replace("Dec 31, 2026", "Jan 15, 2027"), "identical") == base
    assert T.template_key(K_RULES.replace("December", "June"), P_RULES, "identical") == base          # a bare month name
    assert T.template_key(K_RULES, P_RULES, "complementary") != base                                   # the direction is part of it
    assert T.template_key(K_RULES.replace("above", "at or above"), P_RULES, "identical") != base       # a reworded rule is a new template
    assert T.template_key(K_RULES, P_RULES.replace("Coinbase", "Binance"), "identical") != base       # so is a new source
    # the markets' own names (outcome labels, title) are parameters too: both candidates of one race share a template
    k = "If {} wins the 2028 Iowa Republican presidential caucus, then the market resolves to Yes."
    p = "This market will settle to Yes if {} receives the most valid votes of any candidate in the Iowa Republican primary."
    kemp = T.template_key(k.format("Brian Kemp"), p.format("Brian Kemp"), "identical", {"Brian Kemp"}, {"Brian Kemp"})
    trump = T.template_key(k.format("Donald J. Trump Jr."), p.format("Donald Trump Jr."), "identical",
                           T.names({"yes_title": "Donald J. Trump Jr.", "no_title": "Donald J. Trump Jr.", "market_title": "Will Donald J. Trump Jr. win?"}),
                           T.names({"market_title": "Donald Trump Jr.", "yes_title": "2028 Iowa Republican Presidential Caucus Winner"}))
    assert kemp == trump
    assert T.template_key(k.format("the Democratic Party"), p.format("the Democratic Party nominee"), "identical", {"Democratic party"}, {"Democratic Party"}) \
        == T.template_key(k.format("the Republican Party"), p.format("the Republican Party nominee"), "identical", {"Republican party"}, {"Republican Party"})
    assert T.names({"yes_title": "Yes", "no_title": "No", "market_title": "$60,000"}) == set()


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "FLAGS_PATH", tmp_path / "flags" / "match_flags.parquet")
    monkeypatch.setattr(NF, "RUNS", tmp_path / "runs")
    monkeypatch.setattr(NF, "now_ms", lambda: NOW)
    monkeypatch.setattr(HUMAN, "PATH", tmp_path / "human_decisions.jsonl")
    monkeypatch.setattr(HUMAN, "RUNS", tmp_path / "runs")
    open_ = {"rules_hash": "kh", "close_ms": NOW + 5 * DAY, "open": True, "category": "Crypto", "title": "BTC"}
    monkeypatch.setattr(NF, "catalog_info", lambda plat, uids: {u: {**open_, "rules_hash": "kh" if plat == "KALSHI" else "ph"} for u in uids})
    rows = [_row("KALSHI:BTC-60__POLYUS:1", "KALSHI:BTC-60", "POLYUS:1"),
            _row("KALSHI:BTC-70__POLYUS:2", "KALSHI:BTC-70", "POLYUS:2"),
            _row("KALSHI:BTC-80__POLYUS:3", "KALSHI:BTC-80", "POLYUS:3"),
            _row("KALSHI:ETH-5__POLYUS:4", "KALSHI:ETH-5", "POLYUS:4")]                        # a different wording
    catalog = [_catalog_row("KALSHI:BTC-60", "60,000", "KALSHI"), _catalog_row("POLYUS:1", "60,000", "POLYUS"),
               _catalog_row("KALSHI:BTC-70", "70,000", "KALSHI"), _catalog_row("POLYUS:2", "70,000", "POLYUS"),
               _catalog_row("KALSHI:BTC-80", "80,000", "KALSHI", month="January"), _catalog_row("POLYUS:3", "80,000", "POLYUS", month="January"),
               {**_catalog_row("KALSHI:ETH-5", "5,000", "KALSHI"), "rules_primary": K_RULES.replace("above", "at or above")},
               _catalog_row("POLYUS:4", "5,000", "POLYUS")]
    reviews = [{"pair_id": r["pair_id"], "tier": "Material", "eligibility": "hold", "decision": "unsure", "decided_by": "match_review",
                "category": "Crypto", "decision_reason": "date_one_side: only one venue states the time",
                "findings": [{"check": "date_one_side", "tier": "Material", "reason": "only one venue states the time"}],
                "summary": "Both markets ask whether Bitcoin trades above the strike.", "policy_version": "p1"} for r in rows]
    run = _write_run(tmp_path / "runs", "run-one", rows, reviews, catalog)
    return tmp_path, run, rows


def test_run_templates_groups_a_ladder_and_caches(env):
    tmp, run, rows = env
    keys = T.run_templates(run)
    assert keys["KALSHI:BTC-60__POLYUS:1"] == keys["KALSHI:BTC-70__POLYUS:2"] == keys["KALSHI:BTC-80__POLYUS:3"]
    assert keys["KALSHI:ETH-5__POLYUS:4"] != keys["KALSHI:BTC-60__POLYUS:1"]
    assert (run / "template_keys.json").exists() and T.run_templates(run) == keys
    assert T.run_templates(tmp / "runs" / "nowhere") == {}


def test_one_decision_on_a_template_activates_every_pair_with_the_same_wordings(env):
    tmp, run, rows = env
    assert NF.run()["skipped"] == {"not_eligible:hold": 4}
    from dashboard import nonsports as NS
    NS.record_human("run-one", "KALSHI:BTC-70__POLYUS:2", {"decision": "approve_capped", "reviewer": "Riddhi", "note": "same source and time"})
    [d] = HUMAN._rows()
    assert d["template_key"] == T.run_templates(run)["KALSHI:BTC-70__POLYUS:2"] and d["n_pairs"] == 3 and d["run"] == "run-one"
    assert d["llm"]["decision"] == "unsure" and d["label"] == {"decision": "approved_with_exceptional", "tier": "Minor", "eligibility": "eligible_capped"}
    r = NF.run()
    assert r["added"] == 3 and r["skipped"] == {"not_eligible:hold": 1}
    for f in F.active_flags():
        assert f["pair_id"].startswith("KALSHI:BTC") and " cap=1000 " in f["note"] and f" template={d['template_key']} " in f["note"]
        assert "human=approve_capped by=Riddhi" in f["note"] and f["human_review_status"] == "human"
    # a deferral hands the whole template back; a pair-only decision binds one pair
    NS.record_human("run-one", "KALSHI:BTC-60__POLYUS:1", {"decision": "defer", "reviewer": "Riddhi", "note": ""})
    r = NF.run()
    assert r["deactivated"] == 3 and r["skipped"] == {"not_eligible:hold": 4}
    NS.record_human("run-one", "KALSHI:ETH-5__POLYUS:4", {"decision": "approve", "reviewer": "Riddhi", "note": "read both", "scope": "pair"})
    r = NF.run()
    assert r["added"] == 1 and [f["pair_id"] for f in F.active_flags()] == ["KALSHI:ETH-5__POLYUS:4"]
    assert HUMAN._rows()[-1]["template_key"] is None


def test_older_pair_bound_decisions_still_apply_only_through_the_rules_hashes(env):
    tmp, run, rows = env
    HUMAN.record("KALSHI:BTC-60__POLYUS:1", "approve", "Ann", "checked", "kh", "ph")        # pre-D16 row: no template
    r = NF.run()
    assert r["added"] == 1 and r["skipped"] == {"not_eligible:hold": 3}
    HUMAN.record("KALSHI:BTC-70__POLYUS:2", "approve", "Ann", "checked", "old", "ph")
    assert NF.run()["skipped"] == {"human_decision_stale": 1, "not_eligible:hold": 3}


def test_review_queue_has_one_card_per_held_template_with_rules_and_siblings(env):
    tmp, run, rows = env
    from dashboard import nonsports as NS
    q = NS.queue()
    assert q["run"] == "run-one" and q["total"] == 2 and q["open"] == 2
    btc, eth = q["rows"]
    assert btc["n_pairs"] == 3 and btc["pair_id"] == "KALSHI:BTC-60__POLYUS:1" and len(btc["others"]) == 2
    assert btc["kalshi"]["rules"].startswith("If the price of Bitcoin") and btc["polyus"]["rules"].startswith("This market will resolve")
    assert btc["findings"] == [{"check": "date_one_side", "tier": "Material", "reason": "only one venue states the time"}]
    assert btc["kalshi"]["yes"] == "Above 60,000" and btc["category"] == "Crypto" and btc["direction"] == "same" and btc["human"] is None
    assert eth["n_pairs"] == 1 and eth["others"] == []
    NS.record_human("run-one", "KALSHI:BTC-80__POLYUS:3", {"decision": "reject", "reviewer": "Riddhi", "note": "time differs"})
    q = NS.queue()
    assert q["open"] == 1 and q["rows"][0]["human"]["decision"] == "reject" and q["rows"][0]["human"]["scope"] == "template"
    p = NS.pairs()
    byid = {r["pair_id"]: r for r in p["rows"]}
    assert byid["KALSHI:BTC-60__POLYUS:1"]["human"]["reviewer"] == "Riddhi" and byid["KALSHI:BTC-60__POLYUS:1"]["n_template"] == 3
    assert byid["KALSHI:ETH-5__POLYUS:4"]["human"] is None


def test_export_joins_decisions_with_the_rulebooks_as_a_labelled_set(env):
    tmp, run, rows = env
    from dashboard import nonsports as NS
    NS.record_human("run-one", "KALSHI:BTC-70__POLYUS:2", {"decision": "approve_capped", "reviewer": "Riddhi", "note": ""})
    NS.record_human("run-one", "KALSHI:ETH-5__POLYUS:4", {"decision": "defer", "reviewer": "Riddhi", "note": ""})
    rows_out = HUMAN.dataset()
    assert [(r["pair_id"], r["via"]) for r in rows_out] == [("KALSHI:BTC-60__POLYUS:1", "template"), ("KALSHI:BTC-70__POLYUS:2", "pair"),
                                                            ("KALSHI:BTC-80__POLYUS:3", "template")]
    r = rows_out[1]
    assert r["source"] == "nonsports" and r["messages"] is None and r["input"]["kalshi"]["rules"].startswith("If the price")
    assert r["input"]["polyus"]["yes"] == "Above 70,000" and r["model_response"]["decision"] == "unsure"
    assert r["target"]["decision"] == "approved_with_exceptional" and r["target"]["findings"] == r["model_response"]["findings"]
    assert r["human"] == {"decision": "approve_capped", "label": HUMAN.LABEL["approve_capped"], "reviewer": "Riddhi", "note": "", "ts_ms": r["human"]["ts_ms"]}
    assert all(x["template_key"] == r["template_key"] for x in rows_out)
