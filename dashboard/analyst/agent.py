"""The analyst's investigation loop: the model calls read-only tools, then answers with a checked Finding and ViewSpec."""
import json
from dataclasses import dataclass
from typing import Protocol

from langfuse import Langfuse, propagate_attributes
from openai import OpenAI
from openai.types.shared_params import Reasoning
from pydantic import ValidationError

from dashboard.analyst.charts import build_charts
from dashboard.analyst.citations import checked_finding
from dashboard.analyst.tools import TOOL_SPECS, capped, full_result, seen_ids
from dashboard.analyst.view import TABS, AnalystAnswer, InvalidViewError, ViewSpec, validate_view
from dashboard.data import Store
from proposer.llm import InvalidResponseError, ReasoningEffortName

INSTRUCTIONS = f"""You are a read-only analyst for a prediction-market arbitrage dashboard. You answer the user's
question about paper trades, edges, costs and the pair pipeline by calling the tools; you cannot change anything.

Evidence:
- Every number you state must come from a tool result. Each claim lists the tool_call_ids that support it.
- The server checks every number in a claim against the results that claim cites (rounding and dollars/cents,
  ratio/percent, ms/s are fine) and marks any it cannot find as unverified. Cite every call a claim's numbers come
  from; a number you computed yourself (a sum, a difference, a count of rows) shows as unverified.
- Each tool result arrives as {{"tool_call_id": "t1", "result": ...}}. Cite and chart with that id exactly (t1, t2,
  ...); never invent an id or use the API's call ids.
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

Three paper books (DECISIONS.md D13). One detection stream feeds three execution models that differ only in how
orders fill, never in which edges are found:
- instant: both legs fill at the fire-time book with zero latency. This is an upper bound, not an estimate of real
  P&L: almost all of its trades are in play and snipe a stale Polymarket US quote right after Kalshi repriced.
- measured: each leg is an FOK order arriving after a measured latency (about 30 ms Kalshi, 40 ms Polymarket US) and
  fills against the book at arrival, or misses.
- hold3s: as measured, plus a 3,000 ms hold on the Polymarket US leg (Polymarket global's in-play sports rule).
  Expect little or nothing to survive.
In measured and hold3s a trade is filled (both legs), hedged (one leg missed, the filled leg bought back at a loss)
or naked (unhedged depth carried at its worst case). Break-even is about an 80% Polymarket fill rate.
paper_trades, trade_breakdown and metrics take `model`: the book to read. Each book numbers its own trades, so the
same id can name a trade in two books. trade_breakdown with model=null searches all three and returns the book that
holds the trade (or an error naming the books that share the id). It also explains the execution: legs (each leg's
fill, top vs average price as slippage_c, levels walked), missed_legs (which leg did not fill and why: fok means the
book was too thin at arrival), hedge_after_ms (how long after the fill the hedge executed) and same_fire (the same
fire's trades in the other books: the edge was the same, only the execution differed).
metrics also returns `books`: all three book cards of the lane, the same numbers as the card strip on the Metrics
tab. When the question is about performance or P&L and names no book, report all three: instant as the upper bound,
measured and hold3s as the realistic estimates.

Lanes: sports and nonsports are two separate paper books with separate cash. current_view is the page the user is
on: a hint, not a limit. A question that names a lane is about that lane. A question about the portfolio or overall
performance that names no lane covers both lanes: call metrics for each, report each lane's books separately, and
label any combined figure as the sum of two separate books, one execution model at a time.

view_spec points the dashboard at what supports your answer:
- lane is "sports" or "nonsports"; tab must be one of that lane's tab ids: {TABS}.
- sel is a pair_id or trade_id and run a non-sports run name, each exactly as it appeared in a tool result
  of this investigation; otherwise null.

charts (0 to 3) are drawn in the drawer from your tool results; you never supply numbers and never pick the chart
type. Add one only when the shape of the data matters to the answer; otherwise leave charts empty. Each chart names a
tool_call_id, an intent and fields of that call's rows (row tools: `rows`; funnel: `stages` with fields stage and
pairs). The server picks the chart from the intent and the kind of each field:
- trend: how something moves over time. by is a timestamp field (fired_ms, ts_ms, settled_ms). A money measure
  (P&L, fees, cost) is drawn as its running total; measure null counts rows per time bucket (a histogram over
  time); any other measure (edge_c, lived_ms) is averaged per time bucket.
- comparison: a measure across the values of a category field by (pair_id, kind, phase, stage). Money is summed,
  anything else averaged; measure null counts rows. Largest first; the smallest merge into one "other" bar.
- distribution: how one numeric field by spreads, as a histogram; measure null.
- relationship: numeric by (x) against numeric measure (y), one dot per row.
color splits a chart by a field with few values (at most 3 for trend and relationship lines and dots, 8 for bars
and histograms), or null.
Charts are drawn from every row of the tool call, not only the capped rows you were shown.
For a book's trade count and P&L, quote metrics `books`: they count every trade, degraded-confirm ones included,
and match the book cards on the Metrics tab. `totals` is the named model's book with the `degraded` trades left
out; when you quote a totals figure (fees, fee drag, ROI, turnover), say that it excludes them.
metrics returns totals only, with no rows to chart. For questions about trading performance, also call paper_trades
and chart from its rows: for example a trend of locked_pnl by fired_ms (the book's running P&L), or a
comparison of locked_pnl by pair_id.

Examples of good investigations. <angle brackets> stand for values from your own tool results; never reuse them.

Question: "How is my portfolio doing?" (current_view lane nonsports)
Tools: metrics(lane=sports, model=instant); metrics(lane=nonsports, model=instant).
Finding: for each lane, the three books from `books`: instant <locked_pnl> on <trades> trades as the upper bound,
measured <locked_pnl> and hold3s <locked_pnl> as the realistic range, with <open> still open. Then the combined
measured figure, labelled as the sum of the sports and nonsports measured books. Not the nonsports lane alone.

Question: "Why is the hold3s book losing money?" (current_view lane sports)
Tools: metrics(lane=sports, model=hold3s); paper_trades(lane=sports, model=hold3s, pair_id=null, status=null).
Finding: hold3s <locked_pnl> against instant <locked_pnl> from `books`; the Polymarket fill rate <fill_rate_p> from
fills against the roughly 80% break-even; <hedged> hedged trades losing <hedge_loss>. Chart: comparison of
locked_pnl by kind from the paper_trades call.

Question: "Break down trade <trade_id>." (current_view tab paper, no book named)
Tools: trade_breakdown(lane=<current lane>, model=null, trade_id=<trade_id>).
Finding: the book that holds the trade; edge, fees, rebate, expected against settled P&L and the gap. For a loss,
the cause from the legs: the missed leg and its reason, the hedge's delay and slippage, and the same fire's result
in the other books.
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
    """Calls the Responses API with function tools and AnalystAnswer as the structured output. No temperature.
    Each call is traced as a Langfuse generation (input, output, model, usage); a rejected response is level ERROR."""

    def __init__(self, client: OpenAI, model: str, reasoning_effort: ReasoningEffortName, max_output_tokens: int,
                 langfuse: Langfuse):
        self._client = client
        self._model = model
        self._effort: ReasoningEffortName = reasoning_effort
        self._max_output_tokens = max_output_tokens
        self._langfuse = langfuse

    def respond(self, input_items: list, tools: list[dict]) -> Turn:
        with self._langfuse.start_as_current_observation(
                as_type="generation", name="analyst-turn", model=self._model, input=input_items,
                model_parameters={"reasoning_effort": self._effort, "max_output_tokens": self._max_output_tokens},
                metadata={"tools_offered": [t["name"] for t in tools]}) as generation:
            try:
                return self._respond(input_items, tools, generation)
            except InvalidResponseError as exc:
                generation.update(level="ERROR", status_message=str(exc))
                raise

    def _respond(self, input_items: list, tools: list[dict], generation) -> Turn:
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
        usage = response.usage
        generation.update(output=response.output, usage_details={
            "input": usage.input_tokens, "output": usage.output_tokens, "total": usage.total_tokens,
            "output_reasoning": usage.output_tokens_details.reasoning_tokens})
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


def investigate(question: str, view: dict, model: AnalystModel, store: Store, max_tool_calls: int,
                langfuse: Langfuse) -> dict:
    """Let the model call tools until it answers; return its plan, the tool calls made, the finding (each claim
    checked against its cited results) and the view. Traced as one Langfuse agent observation with a tool observation
    per call (skipped calls are level WARNING); the root's metadata counts the unverified claims."""
    with langfuse.start_as_current_observation(as_type="agent", name="analyst-investigate",
                                               input={"question": question, "current_view": view}) as root, \
            propagate_attributes(trace_name="analyst-investigate", tags=["dashboard-analyst"]):
        out = _investigate(question, view, model, store, max_tool_calls, langfuse)
        unverified = sum(bool(c["unverified_numbers"] or c["unknown_citations"]) for c in out["finding"]["findings"])
        root.update(output=out, metadata={"stop_reason": out["stop_reason"], "unverified_claims": unverified})
        return out


def _investigate(question: str, view: dict, model: AnalystModel, store: Store, max_tool_calls: int,
                 langfuse: Langfuse) -> dict:
    items: list = [{"role": "developer", "content": INSTRUCTIONS},
                   {"role": "user", "content": json.dumps({"question": question, "current_view": view})}]
    tool_calls: list[dict] = []
    charted: list[dict] = []  # the same calls with every row: charts are drawn from these, never shown to the model
    stop_reason = "answer"
    turn = model.respond(items, TOOL_SPECS)
    while turn.answer is None:
        if not turn.calls:
            raise InvalidResponseError("the model returned neither tool calls nor an answer")
        items = items + turn.items
        for call in turn.calls:
            # Calls past the budget still need an output: the API rejects a function_call echoed without one.
            # Models do not copy the API's long call ids back reliably, so results carry a short id to cite.
            arguments = json.loads(call.arguments)
            tool_id = f"t{len(tool_calls) + 1}"
            with langfuse.start_as_current_observation(as_type="tool", name=call.name, input=arguments,
                                                       metadata={"call_id": call.call_id}) as tool:
                output = SKIPPED
                if len(tool_calls) < max_tool_calls:
                    full = full_result(call.name, arguments, store)
                    result = capped(full)
                    charted.append({"id": tool_id, "result": full})
                    tool_calls.append({"id": tool_id, "name": call.name, "arguments": arguments, "result": result})
                    output = {"tool_call_id": tool_id, "result": result}
                tool.update(output=output, **({"level": "WARNING", "status_message": SKIPPED["error"]}
                                              if output is SKIPPED else {}))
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
    return {"plan": answer.plan, "tool_calls": tool_calls, "finding": checked_finding(answer.finding, tool_calls),
            "stop_reason": stop_reason, **_checked_view(answer.view_spec, tool_calls),
            **build_charts(answer.charts, charted)}


def _checked_view(spec: ViewSpec, tool_calls: list[dict]) -> dict:
    """{"view_spec": ...} if spec passes validate_view against ids seen in these tool results, else {"view_error": ...}."""
    seen = [seen_ids(t["result"]) for t in tool_calls]
    ids, runs = frozenset().union(*(i for i, _ in seen)), frozenset().union(*(r for _, r in seen))
    try:
        return {"view_spec": validate_view(spec, ids, runs).model_dump()}
    except InvalidViewError as err:
        return {"view_error": str(err)}
