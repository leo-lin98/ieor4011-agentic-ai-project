"""Analyst agent loop (plan §3 "Investigation loop", §4 step 3): a scripted model drives tool calls, the loop
executes them via run_tool, stops at an answer or the budget, and returns the parsed Finding + checked ViewSpec."""
import json
from types import SimpleNamespace

import pytest

STORE = object()  # run_tool is faked, so the store is only passed through


def _answer(lane, tab, sel, run):
    from dashboard.analyst.view import AnalystAnswer, Claim, Finding, ViewSpec
    return AnalystAnswer(
        plan=["look at the trade", "break it down"],
        finding=Finding(summary="T1 lost to fees", findings=[Claim(claim="fees 3c", tool_call_ids=["c2"])],
                        open_questions=["resolution mismatch is not in the data"]),
        view_spec=ViewSpec(lane=lane, tab=tab, sel=sel, run=run),
        charts=[],
    )


def _call(call_id, name, args):
    from dashboard.analyst.agent import ToolCall
    return ToolCall(call_id=call_id, name=name, arguments=json.dumps(args))


def _calls_turn(*calls):
    from dashboard.analyst.agent import Turn
    return Turn(calls=list(calls), answer=None,
                items=[{"type": "function_call", "call_id": c.call_id, "name": c.name, "arguments": c.arguments}
                       for c in calls])


def _answer_turn(answer):
    from dashboard.analyst.agent import Turn
    return Turn(calls=[], answer=answer, items=[{"type": "message", "role": "assistant", "content": "answer"}])


class ScriptedModel:
    """Returns pre-built turns in order; records a copy of each (input_items, tools) it received."""

    def __init__(self, turns):
        self._turns = list(turns)
        self.received = []

    def respond(self, input_items, tools):
        self.received.append((list(input_items), list(tools)))
        return self._turns.pop(0)


class LoopingModel:
    """Calls two tools every turn while tools are offered; answers (or misbehaves) once tools=[]."""

    def __init__(self, final_turn):
        self._final = final_turn
        self._n = 0
        self.received = []

    def respond(self, input_items, tools):
        self.received.append((list(input_items), list(tools)))
        if not tools:
            return self._final
        self._n += 2
        return _calls_turn(_call(f"c{self._n - 1}", "metrics", {"lane": "sports"}),
                           _call(f"c{self._n}", "metrics", {"lane": "sports"}))


def _fake_run_tool(monkeypatch, results):
    """Patch the agent's run_tool with a recorder returning results[i] for the i-th call."""
    log = []

    def fake(name, args, store):
        log.append((name, args, store))
        return results[len(log) - 1]

    monkeypatch.setattr("dashboard.analyst.agent.run_tool", fake)
    return log


def _plain(x):
    return x.model_dump() if hasattr(x, "model_dump") else x


def _args(a):
    return json.loads(a) if isinstance(a, str) else a


def test_scripted_sequence_executes_tools_in_order_and_returns_answer(monkeypatch):
    from dashboard.analyst.agent import investigate
    from dashboard.analyst.tools import TOOL_SPECS
    results = [{"rows": [{"trade_id": "T1", "pair_id": "P1"}], "total": 1},
               {"metrics": {"roi": 0.1}},
               {"trade_id": "T1", "fees": 3}]
    log = _fake_run_tool(monkeypatch, results)
    calls1 = [_call("c1", "paper_trades", {"lane": "sports", "pair_id": None, "status": None}),
              _call("c2", "metrics", {"lane": "sports"})]
    calls2 = [_call("c3", "trade_breakdown", {"lane": "sports", "trade_id": "T1"})]
    answer = _answer("sports", 1, "T1", None)
    t1, t2, t3 = _calls_turn(*calls1), _calls_turn(*calls2), _answer_turn(answer)
    model = ScriptedModel([t1, t2, t3])

    out = investigate("why did T1 lose?", {"lane": "sports", "tab": 1}, model, STORE, 8)

    assert log == [("paper_trades", {"lane": "sports", "pair_id": None, "status": None}, STORE),
                   ("metrics", {"lane": "sports"}, STORE),
                   ("trade_breakdown", {"lane": "sports", "trade_id": "T1"}, STORE)]
    assert len(model.received) == 3
    assert all(tools == TOOL_SPECS for _, tools in model.received)
    assert "why did T1 lose?" in str(model.received[0][0])
    # each turn's items are echoed, followed by one function_call_output per executed call
    for (inp, _), turn, calls, res in [(model.received[1], t1, calls1, results[:2]),
                                       (model.received[2], t2, calls2, results[2:])]:
        assert all(item in inp for item in turn.items)
        outputs = [i for i in inp if isinstance(i, dict) and i.get("type") == "function_call_output"]
        by_id = {o["call_id"]: o["output"] for o in outputs}
        for c, r in zip(calls, res):
            assert _args(by_id[c.call_id]) == r
    assert out["stop_reason"] == "answer"
    assert out["plan"] == answer.plan
    assert _plain(out["finding"]) == answer.finding.model_dump()
    assert _plain(out["view_spec"]) == answer.view_spec.model_dump()
    assert "view_error" not in out
    all_calls = calls1 + calls2
    assert [(t["id"], t["name"], _args(t["arguments"]), t["result"]) for t in out["tool_calls"]] == \
        [(c.call_id, c.name, json.loads(c.arguments), r) for c, r in zip(all_calls, results)]


def test_budget_stops_tool_execution_and_forces_final_answer(monkeypatch):
    from dashboard.analyst.agent import investigate
    log = _fake_run_tool(monkeypatch, [{"n": i} for i in range(10)])
    answer = _answer("sports", 2, None, None)
    model = LoopingModel(_answer_turn(answer))

    out = investigate("q", {"lane": "sports", "tab": 1}, model, STORE, 3)

    assert len(log) == 3  # turn 2's second call is beyond the budget and is not executed
    assert [t["id"] for t in out["tool_calls"]] == ["c1", "c2", "c3"]
    assert [tools for _, tools in model.received][-1] == []
    assert all(tools for _, tools in model.received[:-1])
    final_input, prev_input = model.received[-1][0], model.received[-2][0]
    new_items = [i for i in final_input if i not in prev_input]
    assert "budget" in str(new_items).lower()
    assert out["stop_reason"] == "budget"
    assert _plain(out["finding"]) == answer.finding.model_dump()
    assert _plain(out["view_spec"]) == answer.view_spec.model_dump()


@pytest.mark.parametrize("final", ["still_calls", "no_answer"])
def test_final_turn_without_answer_raises(monkeypatch, final):
    from dashboard.analyst.agent import Turn, investigate
    from proposer.llm import InvalidResponseError
    _fake_run_tool(monkeypatch, [{"n": i} for i in range(10)])
    bad = (_calls_turn(_call("x1", "metrics", {"lane": "sports"})) if final == "still_calls"
           else Turn(calls=[], answer=None, items=[]))
    with pytest.raises(InvalidResponseError):
        investigate("q", {"lane": "sports", "tab": 1}, LoopingModel(bad), STORE, 2)


@pytest.mark.parametrize("lane,tab,sel,run,ok", [
    ("sports", 3, "P9", None, True),           # P9 appears only in the second tool result
    ("nonsports", 9, None, "run-a", True),
    ("sports", 3, "P-made-up", None, False),   # never returned by a tool
    ("nonsports", 9, None, "run-zzz", False),
    ("sports", 8, None, None, False),          # tab 8 is not a sports tab
])
def test_view_spec_checked_against_tool_results(monkeypatch, lane, tab, sel, run, ok):
    from dashboard.analyst.agent import investigate
    _fake_run_tool(monkeypatch, [{"rows": [{"pair_id": "P1", "run": "run-a"}]},
                                 {"rows": [{"trade_id": "T1", "pair_id": "P9"}]}])
    answer = _answer(lane, tab, sel, run)
    model = ScriptedModel([_calls_turn(_call("c1", "pairs", {"lane": lane, "run": None, "status": None})),
                           _calls_turn(_call("c2", "paper_trades", {"lane": lane, "pair_id": None, "status": None})),
                           _answer_turn(answer)])

    out = investigate("q", {"lane": lane, "tab": tab}, model, STORE, 8)

    assert _plain(out["finding"]) == answer.finding.model_dump()
    if ok:
        assert _plain(out["view_spec"]) == answer.view_spec.model_dump()
        assert "view_error" not in out
    else:
        assert "view_spec" not in out
        assert isinstance(out["view_error"], str) and out["view_error"]


def test_instructions_carry_plan_limits():
    from dashboard.analyst.agent import INSTRUCTIONS
    text = INSTRUCTIONS.lower()
    assert "resolution" in text            # resolution mismatch between platforms
    assert "trend" in text                 # trends over time
    assert "no longer in catalog" in text  # rules for old markets
    assert "open_questions" in text


# --- OpenAIAnalystModel against a fake client shaped like openai's ParsedResponse ---

def _fake_client(response):
    sent = []

    def parse(**kwargs):
        sent.append(kwargs)
        return response

    return SimpleNamespace(responses=SimpleNamespace(parse=parse)), sent


def _response(output, parsed, status, incomplete):
    return SimpleNamespace(status=status, incomplete_details=incomplete, output=output, output_parsed=parsed)


def _fc(call_id, name, arguments):
    return SimpleNamespace(type="function_call", id=f"fc_{call_id}", call_id=call_id, name=name,
                           arguments=arguments, status="completed")


def _msg(part):
    return SimpleNamespace(type="message", id="msg_1", role="assistant", status="completed", content=[part])


def test_openai_model_maps_calls_and_answer_and_sends_expected_params():
    from dashboard.analyst.agent import OpenAIAnalystModel, ToolCall
    from dashboard.analyst.view import AnalystAnswer
    tools = [{"type": "function", "name": "metrics"}]
    items = [{"role": "user", "content": "q"}]

    client, sent = _fake_client(_response([_fc("c1", "metrics", '{"lane": "sports"}'),
                                           _fc("c2", "funnel", '{"lane": "nonsports", "run": null}')], None, "completed", None))
    turn = OpenAIAnalystModel(client, "m-1", "low", 123).respond(items, tools)
    assert turn.calls == [ToolCall("c1", "metrics", '{"lane": "sports"}'),
                          ToolCall("c2", "funnel", '{"lane": "nonsports", "run": null}')]
    assert turn.answer is None

    answer = _answer("sports", 1, None, None)
    client2, sent2 = _fake_client(_response([_msg(SimpleNamespace(type="output_text", text="{}"))], answer, "completed", None))
    turn2 = OpenAIAnalystModel(client2, "m-1", "low", 123).respond(items, [])
    assert turn2.calls == [] and turn2.answer == answer

    kw = sent[0]
    assert "temperature" not in kw and "temperature" not in sent2[0]
    assert kw["text_format"] is AnalystAnswer
    assert kw["model"] == "m-1" and kw["max_output_tokens"] == 123
    assert kw["input"] == items and kw["tools"] == tools
    assert kw["reasoning"]["effort"] == "low"


@pytest.mark.parametrize("case", ["refusal", "incomplete", "empty"])
def test_openai_model_rejects_unusable_response(case):
    from dashboard.analyst.agent import OpenAIAnalystModel
    from proposer.llm import InvalidResponseError
    response = {
        "refusal": _response([_msg(SimpleNamespace(type="refusal", refusal="no"))], None, "completed", None),
        "incomplete": _response([], None, status="incomplete",
                                incomplete=SimpleNamespace(reason="max_output_tokens")),
        "empty": _response([_msg(SimpleNamespace(type="output_text", text=""))], None, "completed", None),
    }[case]
    client, _ = _fake_client(response)
    with pytest.raises(InvalidResponseError):
        OpenAIAnalystModel(client, "m-1", "low", 123).respond([{"role": "user", "content": "q"}], [])


# --- developer tests (implementer-owned, T3b correction round 1) ---

def test_dev_openai_model_maps_schema_mismatch_to_invalid_response():
    from pydantic import ValidationError
    from dashboard.analyst.agent import OpenAIAnalystModel
    from dashboard.analyst.view import AnalystAnswer
    from proposer.llm import InvalidResponseError

    def parse(**kwargs):
        AnalystAnswer.model_validate_json('{"plan": ["cut off')  # what the SDK does with truncated text

    client = SimpleNamespace(responses=SimpleNamespace(parse=parse))
    with pytest.raises(InvalidResponseError, match="schema") as info:
        OpenAIAnalystModel(client, "m-1", "low", 123).respond([{"role": "user", "content": "q"}], [])
    assert isinstance(info.value.__cause__, ValidationError)


def test_dev_tool_phase_turn_with_no_calls_and_no_answer_raises(monkeypatch):
    from dashboard.analyst.agent import Turn, investigate
    from proposer.llm import InvalidResponseError
    _fake_run_tool(monkeypatch, [])
    empty = Turn(calls=[], answer=None, items=[])
    model = ScriptedModel([empty, empty, _answer_turn(_answer("sports", 1, None, None))])
    with pytest.raises(InvalidResponseError):
        investigate("q", {"lane": "sports", "tab": 1}, model, STORE, 8)
    assert len(model.received) == 1


def test_dev_over_budget_call_gets_skipped_output_and_is_not_listed(monkeypatch):
    from dashboard.analyst.agent import SKIPPED, investigate
    log = _fake_run_tool(monkeypatch, [{"n": 0}])
    model = ScriptedModel([_calls_turn(_call("c1", "metrics", {"lane": "sports"}),
                                       _call("c2", "metrics", {"lane": "sports"})),
                           _answer_turn(_answer("sports", 1, None, None))])

    out = investigate("q", {"lane": "sports", "tab": 1}, model, STORE, 1)

    assert len(log) == 1
    assert [t["id"] for t in out["tool_calls"]] == ["c1"]
    final_input = model.received[-1][0]
    c2_outputs = [i for i in final_input if isinstance(i, dict) and i.get("type") == "function_call_output"
                  and i["call_id"] == "c2"]
    assert len(c2_outputs) == 1 and json.loads(c2_outputs[0]["output"]) == SKIPPED


def test_instructions_cover_the_three_paper_books():
    """D13 (arb/REALISTIC_ARBITRAGE_SCENERIOS.md): instant / measured / hold3s, and the tools read only instant."""
    from dashboard.analyst.agent import INSTRUCTIONS
    text = INSTRUCTIONS.lower()
    for book in ("instant", "measured", "hold3s"):
        assert book in text, book
    assert "upper bound" in text          # instant is not an estimate of real P&L
    assert "hedged" in text and "naked" in text
    assert "only the instant book" in text  # tools cannot read measured/hold3s on this branch


def test_investigate_builds_charts_from_tool_results(monkeypatch):
    from dashboard.analyst.agent import investigate
    from dashboard.analyst.view import ChartSpec
    rows = {"rows": [{"stage": "before_confirm", "lived_ms": 12}, {"stage": "at_confirm", "lived_ms": 40}], "total": 2}
    _fake_run_tool(monkeypatch, [rows])
    good = ChartSpec(mark="bar", tool_call_id="c1", x="stage", y=None, aggregate="count", color=None,
                     title="By stage", caption="c")
    bad = good.model_copy(update={"x": "nope", "title": "Bad"})
    answer = _answer("sports", 5, None, None).model_copy(update={"charts": [good, bad]})
    model = ScriptedModel([_calls_turn(_call("c1", "vanished", {"lane": "sports", "pair_id": None})),
                           _answer_turn(answer)])
    out = investigate("why do edges vanish?", {}, model, object(), 8)
    assert [c["title"] for c in out["charts"]] == ["By stage"]
    assert out["charts"][0]["categories"] == ["before_confirm", "at_confirm"]
    assert len(out["chart_errors"]) == 1 and "Bad" in out["chart_errors"][0]


def test_instructions_explain_charts():
    from dashboard.analyst.agent import INSTRUCTIONS
    text = INSTRUCTIONS.lower()
    assert "charts" in text and "tool_call_id" in text and "histogram" in text
