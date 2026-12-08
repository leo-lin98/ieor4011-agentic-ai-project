"""nonsports.flag: eligible reviewed pairs become active lane flags; everything else stays out; re-runs deactivate."""
import json

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from arb import lane
from collector import flags as F
from collector.schemas import MATCH_FLAGS
from nonsports import flag as NF
from nonsports import human as HUMAN

NOW = 1_800_000_000_000
DAY = 86_400_000


def _row(pid, k, p, status="eligible", tier="Equivalent", source=NF.REVIEWED_SOURCE, rel="identical"):
    return {"pair_id": pid, "kalshi_market_uid": k, "polyus_market_uid": p, "market_identical": rel == "identical",
            "relationship": rel, "proposer_explanation": json.dumps({"summary": "same event"}), "judge_verdict": tier,
            "numeric_checks_passed": True, "rules_review_status": status, "human_review_status": None,
            "kalshi_rules_hash": "kh", "polyus_rules_hash": "ph", "flagged_ts": NOW, "updated_ts": NOW,
            "is_active": False, "source": source, "note": None}


def _write_run(root, name, rows, reviews):
    run = root / name
    run.mkdir(parents=True)
    pq.write_table(pa.Table.from_pylist(rows, schema=MATCH_FLAGS), run / "match_flags.parquet")
    (run / "reviews.json").write_text(json.dumps(reviews))
    return run


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "FLAGS_PATH", tmp_path / "flags" / "match_flags.parquet")
    monkeypatch.setattr(NF, "RUNS", tmp_path / "runs")
    monkeypatch.setattr(NF, "now_ms", lambda: NOW)
    monkeypatch.setattr(HUMAN, "PATH", tmp_path / "human_decisions.jsonl")
    info = {
        "KALSHI:A": {"rules_hash": "kh", "close_ms": NOW + 5 * DAY, "open": True, "category": "Economics", "title": "CPI"},
        "KALSHI:B": {"rules_hash": "kh", "close_ms": NOW + 5 * DAY, "open": True, "category": "Politics", "title": "Gov"},
        "KALSHI:LATE": {"rules_hash": "kh", "close_ms": NOW + 90 * DAY, "open": True, "category": "Politics", "title": "Late"},
        "KALSHI:CHG": {"rules_hash": "kh2", "close_ms": NOW + 5 * DAY, "open": True, "category": "Crypto", "title": "Chg"},
        "KALSHI:CLOSED": {"rules_hash": "kh", "close_ms": NOW + 5 * DAY, "open": False, "category": "Crypto", "title": "Cl"},
        "POLYUS:1": {"rules_hash": "ph", "close_ms": None, "open": True, "category": "economics", "title": "CPI poly"},
    }
    monkeypatch.setattr(NF, "catalog_info", lambda plat, uids: {u: v for u, v in info.items() if u in uids})
    return tmp_path


def test_only_eligible_open_fresh_near_pairs_become_active(env):
    rows = [
        _row("KALSHI:A__POLYUS:1", "KALSHI:A", "POLYUS:1"),                                  # eligible -> active
        _row("KALSHI:B__POLYUS:1", "KALSHI:B", "POLYUS:1", status="hold", tier="Material"),   # held
        _row("KALSHI:LATE__POLYUS:1", "KALSHI:LATE", "POLYUS:1"),                            # closes in 90 days
        _row("KALSHI:CHG__POLYUS:1", "KALSHI:CHG", "POLYUS:1"),                              # Kalshi rules changed
        _row("KALSHI:CLOSED__POLYUS:1", "KALSHI:CLOSED", "POLYUS:1"),                        # closed
        _row("KALSHI:A__POLYUS:9", "KALSHI:A", "POLYUS:9", source="proposer", status=None),  # never reviewed
    ]
    reviews = [{"pair_id": "KALSHI:A__POLYUS:1", "tier": "Equivalent", "eligibility": "eligible", "decided_by": "judge"}]
    _write_run(env / "runs", "run-one", rows, reviews)
    r = NF.run()
    assert r["added"] == 1 and r["active_lane"] == 1
    assert r["skipped"] == {"not_eligible:hold": 1, "closes_after_30d": 1, "kalshi_rules_changed": 1, "closed": 1, "not_reviewed": 1}
    [f] = F.active_flags()
    assert f["pair_id"] == "KALSHI:A__POLYUS:1" and f["source"] == "nonsports:tier" and f["relationship"] == "identical"
    assert f["note"].startswith("nonsports economics tier=Equivalent elig=eligible max_edge=5 mode=strict run=run-one")
    assert lane.lane_of(f) == "nonsports" and lane.active_flags("sports") == [] and lane.active_flags("nonsports") == [f]


def test_rerun_is_idempotent_and_deactivates_dropped_pairs(env):
    rows = [_row("KALSHI:A__POLYUS:1", "KALSHI:A", "POLYUS:1"), _row("KALSHI:B__POLYUS:1", "KALSHI:B", "POLYUS:1")]
    _write_run(env / "runs", "run-one", rows, [])
    assert NF.run()["added"] == 2
    assert NF.run()["unchanged"] == 2
    # a newer run (dashboard layout) holds B only; A drops out but is kept inactive, not deleted
    import time
    time.sleep(0.01)
    _write_run(env / "runs", "dashboard-x/run-two", [_row("KALSHI:B__POLYUS:1", "KALSHI:B", "POLYUS:1")], [])
    r = NF.run()
    assert r["run"].endswith("run-two") and r["deactivated"] == 1 and r["active_lane"] == 1
    a = next(f for f in F.load_flags() if f["pair_id"] == "KALSHI:A__POLYUS:1")
    assert a["is_active"] is False and "deactivated" in a["note"]


def test_a_note_change_alone_updates_the_flag(env):
    _write_run(env / "runs", "run-one", [_row("KALSHI:A__POLYUS:1", "KALSHI:A", "POLYUS:1")], [])
    assert NF.run()["added"] == 1
    old = F.load_flags()
    F.save_flags([{**f, "note": f["note"].replace(" max_edge=5", "")} for f in old])   # a flag written by older code
    r = NF.run()
    assert r["updated"] == 1 and r["unchanged"] == 0
    [f] = F.active_flags()
    assert " max_edge=5 " in f["note"] and f["flagged_ts"] == old[0]["flagged_ts"]
    # a person's approval on an already-eligible pair changes only the note: it must reach the trader too
    HUMAN.record("KALSHI:A__POLYUS:1", "approve", "Ann", "same rules", "kh", "ph")
    assert NF.run()["updated"] == 1 and "human=approve by=Ann" in F.active_flags()[0]["note"]
    assert NF.run()["unchanged"] == 1


def test_sports_flags_untouched_and_max_days_zero_disables_filter(env):
    F.save_flags([{**_row("KALSHI:S__POLYUS:s", "KALSHI:S", "POLYUS:s"), "source": "candidates:sports/football/nfl",
                   "is_active": True, "note": "nfl x"}])
    _write_run(env / "runs", "run-one", [_row("KALSHI:LATE__POLYUS:1", "KALSHI:LATE", "POLYUS:1")], [])
    r = NF.run(max_days=0)
    assert r["added"] == 1 and r["active_total"] == 2
    sports = next(f for f in F.load_flags() if f["source"].startswith("candidates:"))
    assert sports["is_active"] is True and lane.lane_of(sports) == "sports"


def test_accepted_risk_mode_takes_verifier_passed_non_blocking_pairs(env):
    rows = [
        _row("KALSHI:A__POLYUS:1", "KALSHI:A", "POLYUS:1", status="hold", tier="Material"),    # verifier passed -> active
        _row("KALSHI:B__POLYUS:1", "KALSHI:B", "POLYUS:1", status="hold", tier="Material"),    # verifier unverified -> out
        _row("KALSHI:CHG__POLYUS:1", "KALSHI:CHG", "POLYUS:1", status="excluded", tier="Blocking"),
    ]
    reviews = [
        {"pair_id": "KALSHI:A__POLYUS:1", "status": "reviewed", "tier": "Material", "eligibility": "hold",
         "outcome_verification": {"passed": True, "checks": [{"check": "operator", "status": "pass", "reason": "ok"}]},
         "findings": [{"check": "unread_clause", "tier": "Material", "reason": "x"}, {"check": "tie_rule", "tier": "Minor", "reason": "y"}],
         "markets": {"kalshi": {"documents": [{"text": "big" * 1000}]}}},
        {"pair_id": "KALSHI:B__POLYUS:1", "status": "reviewed", "tier": "Material", "eligibility": "hold",
         "outcome_verification": {"passed": None, "checks": []}, "findings": []},
        {"pair_id": "KALSHI:CHG__POLYUS:1", "status": "reviewed", "tier": "Blocking", "eligibility": "excluded",
         "outcome_verification": {"passed": True, "checks": []}, "findings": []},
    ]
    run = _write_run(env / "runs", "run-one", rows, reviews)
    assert NF.run()["wanted"] == 0                                   # strict: nothing
    r = NF.run(mode="accepted-risk")
    assert r["wanted"] == 1 and r["skipped"] == {"verifier_not_passed": 1, "blocking": 1}
    [f] = F.active_flags()
    assert f["pair_id"] == "KALSHI:A__POLYUS:1" and "mode=accepted-risk" in f["note"] and "accepted_risk=unread_clause" in f["note"]
    slim = json.loads((run / "reviews_slim.json").read_text())
    assert len(slim) == 3 and "markets" not in slim[0] and slim[0]["findings"]
    # switching back to strict deactivates it
    assert NF.run()["deactivated"] == 1


def test_human_decisions_override_the_reviewer_while_the_rules_are_unchanged(env):
    rows = [_row("KALSHI:A__POLYUS:1", "KALSHI:A", "POLYUS:1"),                                    # eligible
            _row("KALSHI:B__POLYUS:1", "KALSHI:B", "POLYUS:1", status="hold", tier="Material"),     # held
            _row("KALSHI:LATE__POLYUS:1", "KALSHI:LATE", "POLYUS:1", status="hold", tier="Material")]
    _write_run(env / "runs", "run-one", rows, [])
    HUMAN.record("KALSHI:B__POLYUS:1", "approve_capped", "Ann Lee", "", "kh", "ph")   # read the rules: fine, keep a cap
    HUMAN.record("KALSHI:A__POLYUS:1", "reject", "Ann Lee", "title says >25bps, rule says 25bps", "kh", "ph")
    HUMAN.record("KALSHI:LATE__POLYUS:1", "approve", "Ann Lee", "same rules", "kh", "ph")
    r = NF.run()
    assert r["skipped"] == {"human_rejected": 1, "closes_after_30d": 1}          # a person never lifts the 30-day window
    [f] = F.active_flags()
    assert f["pair_id"] == "KALSHI:B__POLYUS:1" and f["rules_review_status"] == "eligible_capped"
    assert " cap=1000 " in f["note"] and "human=approve_capped by=Ann_Lee" in f["note"] and f["human_review_status"] == "human"


def test_a_rules_change_makes_the_human_decision_stale(env):
    rows = [_row("KALSHI:B__POLYUS:1", "KALSHI:B", "POLYUS:1", status="hold", tier="Material")]
    _write_run(env / "runs", "run-one", rows, [])
    HUMAN.record("KALSHI:B__POLYUS:1", "approve", "Ann", "checked", "old-kalshi-hash", "ph")
    r = NF.run()
    assert r["skipped"] == {"human_decision_stale": 1, "not_eligible:hold": 1} and F.active_flags() == []


def test_human_record_validates_and_the_latest_line_wins(tmp_path):
    path = tmp_path / "h.jsonl"
    with pytest.raises(ValueError):
        HUMAN.record("p", "approve", "", "x", "k", "p", path=path)            # no name
    with pytest.raises(ValueError):
        HUMAN.record("p", "reject", "Ann", "", "k", "p", path=path)            # reject needs a reason
    with pytest.raises(ValueError):
        HUMAN.record("p", "maybe", "Ann", "x", "k", "p", path=path)
    HUMAN.record("p", "approve", "Ann", "x", "k", "h", path=path, now_ms=1)
    HUMAN.record("p", "reject", "Bo", "no", "k", "h", path=path, now_ms=2)
    assert HUMAN.latest(path)["p"]["decision"] == "reject"


def test_dashboard_records_a_human_decision_with_the_runs_rules_hashes(env):
    import http.client
    import threading
    from http.server import ThreadingHTTPServer

    from dashboard.__main__ import make_handler

    _write_run(env / "runs", "run-one", [_row("KALSHI:B__POLYUS:1", "KALSHI:B", "POLYUS:1", status="hold")], [])
    srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(None, None))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_port

    def post(body, host=f"localhost:{port}"):
        c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        c.request("POST", "/api/nonsports/human", json.dumps(body),
                  {"Content-Type": "application/json", "Host": host, "Origin": f"http://{host}"})
        r = c.getresponse()
        return r.status, json.loads(r.read())
    try:
        ok = {"run": "run-one", "pair_id": "KALSHI:B__POLYUS:1", "decision": "approve_capped", "reviewer": "Ann", "note": ""}
        assert post(ok, host="evil.example:80")[0] == 403                  # only through the local dashboard / tunnel
        assert post({**ok, "pair_id": "KALSHI:X__POLYUS:9"})[0] == 400
        assert post({**ok, "decision": "reject"})[0] == 400                  # a rejection needs a reason
        status, out = post(ok)
        assert status == 201 and out["decision"]["kalshi_rules_hash"] == "kh" and out["decision"]["polyus_rules_hash"] == "ph"
    finally:
        srv.shutdown()
    assert NF.run()["active_lane"] == 1
