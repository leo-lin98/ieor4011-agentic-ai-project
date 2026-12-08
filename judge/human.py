"""Human decisions on sports template pairs: a person answers where the judge was not sure.

The sports lane reviews rules *templates* (one Kalshi wording x one Polymarket US wording, covering every market
pair that shares them), so one decision here settles dozens of pairs at once. A decision is written into the
league's template_approvals.json as an ordinary entry with reviewed_by "human:<name>": the candidates run then
marks the pairs auto_confirmed (or template_rejected), candidates.flag activates them, and `python -m judge` never
overwrites an entry a person made. The template_pair_id is a hash of both wordings, so a reworded rule is a new
template the judge reviews afresh: a person's decision can never outlive the text it was made on.

  approve             same payout in both directions (opposite_side_ok = True)
  approve_same_only   same payout for same-direction pairs only (opposite_side_ok = False)
  reject              pays differently; every pair on the template is template_rejected
  defer               hand the template back to the judge (the model's entry is restored, or the judge re-runs)

Who should decide: needs_person() marks the templates where the judge said "unsure", approved but could not say
whether the opposite direction is also fine, or reported low confidence. Clear verdicts need nobody.

Every decision is also appended to data/judge/human_decisions.jsonl (audit; never edited). Only people write here:
never fill it from a model's answer. The dashboard's Judge and Review tabs (dashboard/__main__.py, /api/judge/human)
record them.

The log is also the labelled set should anyone fine-tune or evaluate a judge model later: each row keeps the
model's full answer (verdict, confidence, reasoning, question, prompt version) next to the person's label, and
`python -m judge.human export` joins it with the prompt the model saw (data/judge/<set>/verdicts.jsonl) into one
JSONL of {messages, model_response, target, human} rows. Nothing is filled in: a template without a stored prompt is
exported with "messages": null.
"""
import json
import re
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

from collector.config import DATA, ROOT

from .core import write_approvals

PATH = DATA / "judge" / "human_decisions.jsonl"
CANDIDATES = ROOT / "candidates"                  # <CANDIDATES>/<source>/template_approvals.json
DECISIONS = ("approve", "approve_same_only", "reject", "defer")
MIN_CONFIDENCE = 0.9                              # below this a confident-looking verdict still gets a second look
MAX_NAME, MAX_NOTE = 60, 500
# the person's decision in the vocabulary the model answers in (judge/core.py OPP), for the log and the export
LABEL = {"approve": {"verdict": "identical", "opposite_side_ok": "yes"},
         "approve_same_only": {"verdict": "identical", "opposite_side_ok": "no"},
         "reject": {"verdict": "not_identical", "opposite_side_ok": "not_applicable"}}
_SOURCE = re.compile(r"^[a-z0-9_]+(/[a-z0-9_]+){1,3}$")   # e.g. sports/football/nfl
_TPID = re.compile(r"^[0-9a-f]{16}$")
_lock = threading.Lock()

VERDICT = {"approve": ("approved", "identical", True), "approve_same_only": ("approved", "identical", False),
           "reject": ("rejected", "not_identical", None)}


def is_human(entry):
    return bool(entry) and str(entry.get("reviewed_by") or "").startswith("human:")


def needs_person(entry, min_confidence=MIN_CONFIDENCE, blocked_pairs=False):
    """True when the judge's verdict on file asks for a person: unsure, low confidence, or (blocked_pairs) the
    candidates run left pairs on this template at needs_template_review (an approved template whose opposite
    direction the judge could not decide, while opposite-direction pairs exist). opposite_side_ok None alone is not
    a question: the judge also returns it for bet types with no opposite direction."""
    if not entry or not str(entry.get("reviewed_by") or "").startswith("llm:"):
        return False
    if entry.get("status") == "unsure" or blocked_pairs:
        return True
    confidence = entry.get("confidence")
    return confidence is not None and float(confidence) < min_confidence


def approvals_path(source, root=None):
    if not isinstance(source, str) or not _SOURCE.match(source):
        raise ValueError("unknown candidate set")
    return Path(root or CANDIDATES) / source / "template_approvals.json"


def record(source, template_pair_id, decision, reviewer, note, *, map_key=None, n_pairs=None, root=None, path=None,
           now_ms=None):
    """Write one decision into the league's approvals file and append it to the log. Returns the log row.

    Raises ValueError on bad input or an unknown candidate set."""
    reviewer, note = str(reviewer or "").strip(), str(note or "").strip()
    if decision not in DECISIONS:
        raise ValueError(f"decision must be one of {', '.join(DECISIONS)}")
    if not reviewer or len(reviewer) > MAX_NAME:
        raise ValueError(f"give your name (at most {MAX_NAME} characters)")
    if not note:
        raise ValueError("say why in the note (what you checked)")
    if len(note) > MAX_NOTE:
        raise ValueError(f"the note is longer than {MAX_NOTE} characters")
    if not isinstance(template_pair_id, str) or not _TPID.match(template_pair_id):
        raise ValueError("unknown template pair")
    appr = approvals_path(source, root)
    if not appr.parent.is_dir():
        raise ValueError("unknown candidate set")
    ts = now_ms if now_ms is not None else int(time.time() * 1000)
    with _lock:
        approvals = json.loads(appr.read_text()) if appr.exists() else {}
        prev = approvals.get(template_pair_id) or {}
        llm = prev.get("llm") if is_human(prev) else (prev if str(prev.get("reviewed_by") or "").startswith("llm:") else None)
        if decision == "defer":
            if llm:
                approvals[template_pair_id] = llm
            else:
                approvals.pop(template_pair_id, None)
        else:
            status, verdict, opposite = VERDICT[decision]
            approvals[template_pair_id] = {
                "status": status, "opposite_side_ok": opposite, "verdict": verdict, "confidence": None,
                "reasoning": note, "human_review_question": None, "checklist": (llm or {}).get("checklist"),
                "map_key": prev.get("map_key") or map_key, "n_pairs": prev.get("n_pairs") if prev.get("n_pairs") is not None else n_pairs,
                "reviewed_by": f"human:{reviewer}", "prompt_version": None,
                "date": datetime.fromtimestamp(ts / 1000, timezone.utc).strftime("%Y-%m-%d"),
                "human": {"ts_ms": ts, "decision": decision, "reviewer": reviewer, "note": note,
                          "llm_verdict": (llm or {}).get("verdict")},
                "llm": llm,
            }
        write_approvals(appr, approvals)
        row = {"ts_ms": ts, "source": source, "template_pair_id": template_pair_id, "decision": decision,
               "reviewer": reviewer, "note": note, "llm_verdict": (llm or {}).get("verdict"),
               "map_key": prev.get("map_key") or map_key,
               # what the model answered, kept whole so the log stands on its own as a labelled set
               "llm": {k: llm.get(k) for k in ("verdict", "opposite_side_ok", "confidence", "reasoning",
                                               "human_review_question", "reviewed_by", "prompt_version", "date")} if llm else None,
               # the person's answer in the model's own vocabulary (None when handed back)
               "label": LABEL.get(decision)}
        log = Path(path or PATH)
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a") as f:
            f.write(json.dumps(row) + "\n")
    return row


def latest(path=None):
    """{(source, template_pair_id): the latest decision}."""
    out, path = {}, Path(path or PATH)
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if row.get("template_pair_id") and row.get("decision") in DECISIONS:
            out[(row.get("source"), row["template_pair_id"])] = row
    return out


def dataset(path=None, logs=None):
    """The latest decision per template joined with the prompt the model saw: one row per labelled template.

    Rows: source, template_pair_id, map_key, human {decision, label, reviewer, note, ts_ms}, model_response (the
    model's verdict as logged in verdicts.jsonl), prompt_version, model, messages (the request as sent, or None when
    no verdicts log holds the template) and target: model_response with verdict and opposite_side_ok replaced by
    the person's label. Deferrals carry no label and are left out."""
    logs = Path(logs or DATA / "judge")
    cache = {}

    def verdict_row(source, tpid):
        cat, _, sub = source.partition("/")
        f = logs / cat / sub / "verdicts.jsonl"
        if f not in cache:
            rows = {}
            if f.exists():
                for line in f.read_text().splitlines():
                    try:
                        r = json.loads(line)
                    except ValueError:
                        continue
                    if r.get("template_pair_id"):
                        rows[r["template_pair_id"]] = r               # the last call for a template wins
            cache[f] = rows
        return cache[f].get(tpid)
    out = []
    for (source, tpid), row in sorted(latest(path).items(), key=lambda kv: kv[1]["ts_ms"]):
        if row["decision"] == "defer" or not source:
            continue
        v = verdict_row(source, tpid) or {}
        response = v.get("response")
        label = row.get("label") or LABEL[row["decision"]]
        out.append({"source": source, "template_pair_id": tpid, "map_key": row.get("map_key") or v.get("map_key"),
                    "model": v.get("model") or ((row.get("llm") or {}).get("reviewed_by") or "llm:")[4:] or None,
                    "prompt_version": v.get("prompt_version") or (row.get("llm") or {}).get("prompt_version"),
                    "messages": v.get("request"), "model_response": response,
                    "target": {**response, **label} if response else label,
                    "human": {"decision": row["decision"], "label": label, "reviewer": row["reviewer"], "note": row["note"],
                              "ts_ms": row["ts_ms"]}})
    return out


def merge_human(path, approvals):
    """Before the judge writes its approvals back: take every entry a person wrote (or removed) since it read the file.

    The judge reads the file at the start of a run that can take minutes and writes the whole dict at the end; a
    decision saved in between would otherwise be lost (or a deferral undone)."""
    path = Path(path)
    disk = json.loads(path.read_text()) if path.exists() else {}
    merged = dict(approvals)
    for key in set(disk) | set(approvals):
        if is_human(disk.get(key)) or is_human(approvals.get(key)):
            if key in disk:
                merged[key] = disk[key]
            else:
                merged.pop(key, None)
    return merged


if __name__ == "__main__":
    import sys

    if sys.argv[1:2] != ["export"]:
        sys.exit("usage: python -m judge.human export [out.jsonl]   # labelled templates joined with the prompts the model saw")
    rows = dataset()
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    if out:
        out.write_text(text)
    else:
        sys.stdout.write(text)
    with_prompt = sum(1 for r in rows if r["messages"])
    print(f"{len(rows)} labelled templates, {with_prompt} with the model's prompt on file", file=sys.stderr)
