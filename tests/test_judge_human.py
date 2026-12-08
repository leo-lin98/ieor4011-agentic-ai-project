"""Human decisions on sports template pairs (judge/human.py) and the dashboard route that records them."""
import json

import pandas as pd
import pytest

from judge import human as HUMAN

SRC = "sports/football/nfl"
TPID = "a7d7d395b785e174"
LLM = {"status": "unsure", "opposite_side_ok": None, "verdict": "unsure", "confidence": 0.6,
       "reasoning": "Kalshi is silent on stat corrections.", "human_review_question": "Does Kalshi use the official book as of settlement?",
       "checklist": [{"dimension": "outcome_definition", "same": "yes"}], "map_key": "nfl_full_game_spread", "n_pairs": 32,
       "reviewed_by": "llm:gpt-6-luna", "prompt_version": "2026-11-25.4+sports.1", "date": "2026-11-26"}


@pytest.fixture
def env(tmp_path, monkeypatch):
    root = tmp_path / "candidates"
    (root / SRC).mkdir(parents=True)
    (root / SRC / "template_approvals.json").write_text(json.dumps({TPID: LLM}))
    monkeypatch.setattr(HUMAN, "CANDIDATES", root)
    monkeypatch.setattr(HUMAN, "PATH", tmp_path / "human_decisions.jsonl")
    return root


def _approvals(root):
    return json.loads((root / SRC / "template_approvals.json").read_text())


def test_needs_person_only_where_the_judge_asked():
    assert HUMAN.needs_person(LLM)                                                            # unsure
    approved = {**LLM, "status": "approved", "verdict": "identical", "confidence": 0.99}
    assert not HUMAN.needs_person(approved)                        # opposite_side_ok None alone: may be not applicable
    assert HUMAN.needs_person(approved, blocked_pairs=True)        # ... unless pairs on it wait at needs_template_review
    assert HUMAN.needs_person({**LLM, "status": "approved", "opposite_side_ok": True, "confidence": 0.7})  # low confidence
    assert not HUMAN.needs_person({**LLM, "status": "approved", "opposite_side_ok": True, "confidence": 0.98})
    assert not HUMAN.needs_person({**LLM, "status": "rejected", "confidence": 0.99})
    assert not HUMAN.needs_person({**LLM, "reviewed_by": "human:Ann"})                       # already decided
    assert not HUMAN.needs_person(None)                                                       # not judged yet: the judge's job


def test_record_writes_an_approval_the_candidates_run_and_the_judge_honour(env):
    row = HUMAN.record(SRC, TPID, "approve_same_only", "Ann", "Kalshi settles on the first official book too", now_ms=1_700_000_000_000)
    a = _approvals(env)[TPID]
    assert a["status"] == "approved" and a["verdict"] == "identical" and a["opposite_side_ok"] is False
    assert a["reviewed_by"] == "human:Ann" and a["reasoning"].startswith("Kalshi settles") and a["date"] == "2023-11-14"
    assert a["map_key"] == "nfl_full_game_spread" and a["n_pairs"] == 32 and a["checklist"] == LLM["checklist"]
    assert a["llm"]["verdict"] == "unsure" and a["human"]["llm_verdict"] == "unsure" and a["human"]["reviewer"] == "Ann"
    assert row["decision"] == "approve_same_only" and HUMAN.latest()[(SRC, TPID)] == row
    # a second decision replaces the first; the model's verdict is still kept underneath
    HUMAN.record(SRC, TPID, "reject", "Bob", "different stat source")
    a = _approvals(env)[TPID]
    assert a["status"] == "rejected" and a["verdict"] == "not_identical" and a["opposite_side_ok"] is None
    assert a["llm"] == LLM and HUMAN.latest()[(SRC, TPID)]["reviewer"] == "Bob"
    assert len((HUMAN.PATH).read_text().splitlines()) == 2
    # handing back restores the judge's entry
    HUMAN.record(SRC, TPID, "defer", "Bob", "let the judge re-read it")
    assert _approvals(env)[TPID] == LLM


def test_defer_without_a_model_entry_removes_the_template_so_the_judge_runs_again(env):
    HUMAN.record(SRC, "0123456789abcdef", "approve", "Ann", "read both", map_key="nfl_total", n_pairs=4)
    assert _approvals(env)["0123456789abcdef"]["n_pairs"] == 4 and _approvals(env)["0123456789abcdef"]["llm"] is None
    HUMAN.record(SRC, "0123456789abcdef", "defer", "Ann", "not sure after all")
    assert "0123456789abcdef" not in _approvals(env)


def test_record_validates(env):
    with pytest.raises(ValueError):
        HUMAN.record(SRC, TPID, "maybe", "Ann", "x")
    with pytest.raises(ValueError):
        HUMAN.record(SRC, TPID, "approve", "", "x")
    with pytest.raises(ValueError):
        HUMAN.record(SRC, TPID, "approve", "Ann", "")                    # every decision says why
    with pytest.raises(ValueError):
        HUMAN.record("../../etc", TPID, "approve", "Ann", "x")           # the set is a path component
    with pytest.raises(ValueError):
        HUMAN.record("sports/football/xfl", TPID, "approve", "Ann", "x")  # no such league folder
    with pytest.raises(ValueError):
        HUMAN.record(SRC, "not-a-template", "approve", "Ann", "x")
    assert _approvals(env) == {TPID: LLM} and not HUMAN.PATH.exists()


def test_merge_human_keeps_what_a_person_did_while_the_judge_was_running(env):
    path = env / SRC / "template_approvals.json"
    in_memory = {TPID: LLM, "ffffffffffffffff": {**LLM, "map_key": "other"}}      # what the judge read at its start
    HUMAN.record(SRC, TPID, "approve", "Ann", "read both")                       # a person decides meanwhile
    merged = HUMAN.merge_human(path, in_memory)
    assert merged[TPID]["reviewed_by"] == "human:Ann" and merged["ffffffffffffffff"]["map_key"] == "other"
    # and a deferral made meanwhile is not undone by the judge's stale copy of the human entry
    stale = {TPID: merged[TPID]}
    HUMAN.record(SRC, TPID, "defer", "Ann", "let the judge decide")
    assert HUMAN.merge_human(path, stale)[TPID] == LLM
    HUMAN.record(SRC, "ffffffffffffffff", "approve", "Ann", "x", map_key="m", n_pairs=1)
    HUMAN.record(SRC, "ffffffffffffffff", "defer", "Ann", "x")                  # no model entry: removed
    assert "ffffffffffffffff" not in HUMAN.merge_human(path, {"ffffffffffffffff": merged[TPID]})


def test_log_rows_stand_on_their_own_as_a_labelled_set(env, tmp_path):
    row = HUMAN.record(SRC, TPID, "approve_same_only", "Ann", "first official book both sides")
    assert row["label"] == {"verdict": "identical", "opposite_side_ok": "no"} and row["map_key"] == "nfl_full_game_spread"
    assert row["llm"]["verdict"] == "unsure" and row["llm"]["confidence"] == 0.6 and row["llm"]["prompt_version"] == LLM["prompt_version"]
    assert row["llm"]["human_review_question"] == LLM["human_review_question"] and row["llm"]["reviewed_by"] == "llm:gpt-6-luna"
    # the export joins the latest label with the prompt the judge logged for the template
    logs = tmp_path / "judge"
    (logs / SRC).mkdir(parents=True)
    messages = [{"role": "system", "content": "audit"}, {"role": "user", "content": "{...both rulebooks...}"}]
    response = {"verdict": "unsure", "opposite_side_ok": "unsure", "confidence": 0.6, "reasoning": "silent on stat corrections",
                "checklist": LLM["checklist"]}
    (logs / SRC / "verdicts.jsonl").write_text(json.dumps({"template_pair_id": TPID, "map_key": "nfl_full_game_spread", "model": "gpt-6-luna",
                                                           "prompt_version": LLM["prompt_version"], "request": messages, "response": response}) + "\n")
    HUMAN.record(SRC, "ffffffffffffffff", "reject", "Bob", "different sources", map_key="nfl_total", n_pairs=2)   # no prompt on file
    HUMAN.record(SRC, "0123456789abcdef", "approve", "Bob", "x", map_key="m", n_pairs=1)
    HUMAN.record(SRC, "0123456789abcdef", "defer", "Bob", "not sure after all")                                   # no label: left out
    ds = HUMAN.dataset(logs=logs)
    assert [r["template_pair_id"] for r in ds] == [TPID, "ffffffffffffffff"]
    assert ds[0]["messages"] == messages and ds[0]["model_response"] == response and ds[0]["model"] == "gpt-6-luna"
    assert ds[0]["target"] == {**response, "verdict": "identical", "opposite_side_ok": "no"}
    assert ds[0]["human"]["reviewer"] == "Ann" and ds[0]["human"]["label"] == row["label"]
    assert ds[1]["messages"] is None and ds[1]["target"] == {"verdict": "not_identical", "opposite_side_ok": "not_applicable"}
    assert ds[1]["model"] is None and ds[1]["map_key"] == "nfl_total"


def test_review_queue_lists_every_template_that_needs_a_person_in_full():
    import http.client
    import threading
    from http.server import ThreadingHTTPServer

    from dashboard.__main__ import make_handler

    class Stub:
        def filter_templates(self, needs_person=False, **kw):
            assert needs_person
            return pd.DataFrame([{"template_pair_id": TPID, "source": SRC, "n_pairs": 32},
                                 {"template_pair_id": "ffffffffffffffff", "source": SRC, "n_pairs": 4}])

        def template_detail(self, tpid, source):
            return {"template_pair_id": tpid, "source": source, "human": {"decision": "approve"} if tpid == TPID else None,
                    "examples": [], "reasoning": "r"}
    srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(Stub(), None))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        c = http.client.HTTPConnection("127.0.0.1", srv.server_port, timeout=5)
        c.request("GET", "/api/judge/review")
        r = c.getresponse()
        d = json.loads(r.read())
        assert r.status == 200 and d["total"] == 2 and d["open"] == 1
        assert [x["template_pair_id"] for x in d["rows"]] == [TPID, "ffffffffffffffff"]   # most pairs first
    finally:
        srv.shutdown()


def test_dashboard_records_a_decision_and_refreshes_the_judge_tab(env, monkeypatch):
    import http.client
    import threading
    from http.server import ThreadingHTTPServer

    import dashboard.__main__ as D

    class Stub:
        templates = pd.DataFrame([{"template_pair_id": TPID, "source": SRC, "map_key": "nfl_full_game_spread", "n_pairs": 32}])
    reloaded = []
    monkeypatch.setattr(D, "load_templates", lambda: reloaded.append(1) or Stub.templates)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), D.make_handler(Stub(), None))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_port

    def post(body, host=f"localhost:{port}"):
        c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        c.request("POST", "/api/judge/human", json.dumps(body),
                  {"Content-Type": "application/json", "Host": host, "Origin": f"http://{host}"})
        r = c.getresponse()
        return r.status, json.loads(r.read())
    try:
        ok = {"source": SRC, "template_pair_id": TPID, "decision": "approve", "reviewer": "Ann", "note": "read both rulebooks"}
        assert post(ok, host="evil.example:80")[0] == 403                     # only through the local dashboard / tunnel
        assert post({**ok, "template_pair_id": "0000000000000000"})[0] == 400  # not a template on file
        assert post({**ok, "note": ""})[0] == 400                              # a decision says why
        status, out = post(ok)
        assert status == 201 and out["decision"]["reviewer"] == "Ann" and reloaded == [1]
        assert _approvals(env)[TPID]["reviewed_by"] == "human:Ann" and _approvals(env)[TPID]["opposite_side_ok"] is True
    finally:
        srv.shutdown()
