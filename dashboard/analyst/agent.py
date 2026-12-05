"""The analyst's investigation loop: the model calls read-only tools, then answers with a checked Finding and ViewSpec."""
import json
from dataclasses import dataclass
from typing import Protocol

from openai import OpenAI
from openai.types.shared_params import Reasoning
from pydantic import ValidationError

from dashboard.analyst.tools import TOOL_SPECS, run_tool, seen_ids
from dashboard.analyst.view import TABS, AnalystAnswer, InvalidViewError, ViewSpec, validate_view
from dashboard.data import Store
from proposer.llm import InvalidResponseError, ReasoningEffortName

INSTRUCTIONS = f"""You are a read-only analyst for a prediction-market arbitrage dashboard. You answer the user's
question about paper trades, edges, costs and the pair pipeline by calling the tools; you cannot change anything.

Evidence:
- Every number you state must come from a tool result. Each claim lists the tool_call_ids that support it.
- Row tools return rows newest first, capped, with `total` = the uncut row count. When `total` exceeds the rows
  returned, say that rows were cut and that your claim covers only the returned rows.
- Write `plan` as the steps you actually followed.

What the data cannot answer. Do not guess; put each one that bears on the question in open_questions:
- Resolution mismatch: both legs settle from Kalshi's result, so a pair that resolved differently on the two
  platforms never shows up in the data.
- Trends over time: there are few trades, and edges.jsonl only logs moments with a positive edge, so periods
  with no arbitrage leave no record.
- Rules for old markets: the catalog drops markets not seen for 2 days, so pair_detail may report
  "rules no longer in catalog" for a settled trade.

view_spec points the dashboard at what supports your answer:
- lane is "sports" or "nonsports"; tab must be one of that lane's tab ids: {TABS}.
- sel is a pair_id or trade_id and run a non-sports run name, each exactly as it appeared in a tool result
  of this investigation; otherwise null.
"""
SKIPPED = {"error": "not executed: tool-call budget spent"}
BUDGET_SPENT = ("The tool-call budget is spent; no more tools can be called. Answer now from the results above, "
                "and say in open_questions what you could not check.")


@dataclass(frozen=True)
class ToolCall:
    call_id: str
    name: str
    arguments: str  # JSON text, as the model sent it


@dataclass(frozen=True)
class Turn:
    """One model response: tool calls to run, or the final answer. items are echoed back as input next turn."""

    calls: list[ToolCall]
    answer: AnalystAnswer | None
    items: list


class AnalystModel(Protocol):
    def respond(self, input_items: list, tools: list[dict]) -> Turn:
        ...


class OpenAIAnalystModel:
    """Calls the Responses API with function tools and AnalystAnswer as the structured output. No temperature."""

    def __init__(self, client: OpenAI, model: str, reasoning_effort: ReasoningEffortName, max_output_tokens: int):
        self._client = client
        self._model = model
        self._effort: ReasoningEffortName = reasoning_effort
        self._max_output_tokens = max_output_tokens

    def respond(self, input_items: list, tools: list[dict]) -> Turn:
        try:
            response = self._client.responses.parse(
                model=self._model,
                input=input_items,
                tools=tools,
                text_format=AnalystAnswer,
                reasoning=Reasoning(effort=self._effort),
                max_output_tokens=self._max_output_tokens,
            )
        except ValidationError as exc:
            raise InvalidResponseError(f"the response does not match the schema: {exc}") from exc
        if response.status == "incomplete":
            reason = response.incomplete_details.reason if response.incomplete_details else None
            raise InvalidResponseError(f"the response is incomplete: {reason}")
        for item in response.output:
            if item.type == "message":
                for part in item.content:
                    if part.type == "refusal":
                        raise InvalidResponseError(f"the model refused: {part.refusal}")
        calls = [ToolCall(i.call_id, i.name, i.arguments) for i in response.output if i.type == "function_call"]
        if not calls and response.output_parsed is None:
            raise InvalidResponseError("the model returned neither tool calls nor parsed output")
        return Turn(calls=calls, answer=response.output_parsed, items=list(response.output))


def investigate(question: str, view: dict, model: AnalystModel, store: Store, max_tool_calls: int) -> dict:
    """Let the model call tools until it answers; return its plan, the tool calls made, the finding and the view."""
    items: list = [{"role": "developer", "content": INSTRUCTIONS},
                   {"role": "user", "content": json.dumps({"question": question, "current_view": view})}]
    tool_calls: list[dict] = []
    stop_reason = "answer"
    turn = model.respond(items, TOOL_SPECS)
    while turn.answer is None:
        if not turn.calls:
            raise InvalidResponseError("the model returned neither tool calls nor an answer")
        items = items + turn.items
        for call in turn.calls:
            # Calls past the budget still need an output: the API rejects a function_call echoed without one.
            output = SKIPPED
            if len(tool_calls) < max_tool_calls:
                arguments = json.loads(call.arguments)
                output = run_tool(call.name, arguments, store)
                tool_calls.append({"id": call.call_id, "name": call.name, "arguments": arguments, "result": output})
            items.append({"type": "function_call_output", "call_id": call.call_id, "output": json.dumps(output)})
        if len(tool_calls) >= max_tool_calls:
            items.append({"role": "user", "content": BUDGET_SPENT})
            turn = model.respond(items, [])
            if turn.calls or turn.answer is None:
                raise InvalidResponseError("the model gave no final answer after the tool-call budget was spent")
            stop_reason = "budget"
            break
        turn = model.respond(items, TOOL_SPECS)
    answer = turn.answer
    return {"plan": answer.plan, "tool_calls": tool_calls, "finding": answer.finding.model_dump(),
            "stop_reason": stop_reason, **_checked_view(answer.view_spec, tool_calls)}


def _checked_view(spec: ViewSpec, tool_calls: list[dict]) -> dict:
    """{"view_spec": ...} if spec passes validate_view against ids seen in these tool results, else {"view_error": ...}."""
    seen = [seen_ids(t["result"]) for t in tool_calls]
    ids, runs = frozenset().union(*(i for i, _ in seen)), frozenset().union(*(r for _, r in seen))
    try:
        return {"view_spec": validate_view(spec, ids, runs).model_dump()}
    except InvalidViewError as err:
        return {"view_error": str(err)}
