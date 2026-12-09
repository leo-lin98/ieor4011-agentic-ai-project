"""Chart eval for the dashboard analyst: run a fixed set of questions through the real analyst and write a gallery
of the charts it draws, to review by eye whenever the prompt, the chart builder or the renderer changes.

    python -m evaluation.analyst_charts            # every question
    python -m evaluation.analyst_charts --only 0 3 # some of them

Writes evaluation/analyst_charts/results/<UTC time>/answers.json and gallery.html. Each question calls the OpenAI
model the dashboard uses (keys as for the dashboard), so a full run costs about as much as asking eight questions."""
import argparse
import json
import logging
import time
from pathlib import Path

import openai

from dashboard.__main__ import _analyst
from dashboard.data import Store
from proposer.llm import InvalidResponseError

HERE = Path(__file__).resolve().parent
INDEX = HERE.parents[1] / "dashboard" / "index.html"
VIEW = {"lane": "sports", "tab": 6}  # the Metrics tab: where a user asking about performance usually is
# One question per kind of chart a user needs: trend, comparison, distribution, relationship, funnel, composition.
QUESTIONS = [
    "How is our portfolio doing?",
    "Which pairs made the most money, and which lost?",
    "How big are the edges we see?",
    "How long do edges last before they vanish?",
    "Do bigger edges come with bigger locked P&L?",
    "Where do pairs drop out of the pipeline?",
    "How are trades split across leagues and directions?",
    "Why is the hold3s book losing money?",
]
START, END = "// analyst-chart:start", "// analyst-chart:end"
log = logging.getLogger("analyst_charts")


def chart_block(index_html: str) -> str:
    """The analyst's chart renderer, cut from dashboard/index.html, so the gallery draws exactly what the drawer does."""
    if index_html.count(START) != 1 or index_html.count(END) != 1:
        raise ValueError(f"dashboard/index.html must hold one {START!r} and one {END!r} around the analyst charts")
    return index_html[index_html.index(START):index_html.index(END) + len(END)]


def gallery_html(answers: list[dict], chart_js: str) -> str:
    """A standalone page: per question its summary, charts, chart errors and the specs the model asked for."""
    data = json.dumps(answers).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Analyst chart eval</title>
<style>
  :root {{ --bg: #0d1117; --panel: #161b22; --line: #30363d; --text: #e6e9ee; --muted: #8b949e; }}
  body {{ background: var(--bg); color: var(--text); font: 14px system-ui, sans-serif; margin: 0 auto; max-width: 1320px; padding: 16px; }}
  .q {{ border: 1px solid var(--line); border-radius: 10px; background: var(--panel); margin: 16px 0; padding: 12px 16px; }}
  .charts {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(600px, 1fr)); gap: 16px; }}
  .sub {{ color: var(--muted); font-size: 12px; }} .mono {{ font-family: ui-monospace, monospace; }}
  .err {{ color: #ff7b72; }} pre {{ white-space: pre-wrap; font-size: 11px; color: var(--muted); }}
  .anchart svg {{ width: 100%; height: auto; display: block; }} .anchart text {{ fill: var(--muted); font-size: 11px; }}
  .anchart .grid {{ stroke: var(--line); }} .anchart .zero, .anchart .tick {{ stroke: #4a5560; }} .anchart text.val {{ fill: var(--text); }}
  .anchart .key {{ display: inline-flex; align-items: center; gap: 4px; margin-right: 12px; }}
  .anchart .sw {{ width: 10px; height: 10px; border-radius: 2px; display: inline-block; }}
  table {{ border-collapse: collapse; font-size: 11px; }} td, th {{ border: 1px solid var(--line); padding: 2px 6px; }}
</style></head><body>
<h1>Analyst chart eval</h1>
<p class="sub">For each chart: does it answer the question? Is it the right kind of chart? Can you read the axes,
labels and units without the table? Note anything odd next to the question and fix the cause, not the case.</p>
<div id="out"></div>
<script>
const esc = s => (s == null ? "" : String(s)).replace(/[&<>"]/g, c => ({{"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}}[c]));
{chart_js}
const answers = {data};
document.getElementById("out").innerHTML = answers.map((a, i) => `<div class="q"><h2>${{i}}. ${{esc(a.question)}}</h2>` +
  (a.error ? `<p class="err">${{esc(a.error)}}</p>` :
    `<p>${{esc(a.finding.summary)}}</p><div class="charts">${{(a.charts || []).map(anChart).join("") || '<p class="sub">no charts</p>'}}</div>` +
    (a.chart_errors || []).map(e => `<p class="err">${{esc(e)}}</p>`).join("") +
    `<details><summary class="sub">chart specs and tool calls</summary><pre>${{esc(JSON.stringify({{charts: (a.charts || []).map(c => ({{asked: {{intent: c.intent, tool_call_id: c.tool_call_id, by: c.by, measure: c.measure, color: c.color}}, drawn: {{mark: c.mark, x: c.x, y: c.y, aggregate: c.aggregate}}}})), tool_calls: a.tool_calls.map(t => [t.id, t.name, t.arguments])}}, null, 1))}}</pre></details>`) +
  `</div>`).join("");
</script></body></html>
"""


def _ask(analyst, question: str) -> dict:
    """One question's answer, or its error: one failed question must not lose the rest of the run."""
    try:
        return {"question": question, **analyst(question, VIEW)}
    except (InvalidResponseError, openai.OpenAIError) as err:
        log.warning("question failed", extra={"question": question, "error": repr(err)})
        return {"question": question, "error": f"{type(err).__name__}: {err}"}


def main() -> None:
    ap = argparse.ArgumentParser(prog="python -m evaluation.analyst_charts")
    ap.add_argument("--only", type=int, nargs="+", help="question numbers to run (default: all)")
    a = ap.parse_args()
    picked = [QUESTIONS[i] for i in a.only] if a.only else QUESTIONS
    chart_js = chart_block(INDEX.read_text())  # before any paid call: fail fast if the markers are gone
    analyst = _analyst(Store())
    answers = []
    for q in picked:
        print(f"asking: {q}", flush=True)
        answers.append(_ask(analyst, q))
    out = HERE / "results" / time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    out.mkdir(parents=True)
    (out / "answers.json").write_text(json.dumps(answers, indent=1))
    (out / "gallery.html").write_text(gallery_html(answers, chart_js))
    print(f"wrote {out / 'gallery.html'}  ({sum(len(x.get('charts', [])) for x in answers)} charts, "
          f"{sum(1 for x in answers if 'error' in x)} failed questions)")


if __name__ == "__main__":
    main()
