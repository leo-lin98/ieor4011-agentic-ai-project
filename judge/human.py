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
never fill it from a model's answer. The dashboard's Judge tab (dashboard/__main__.py, /api/judge/human) records them.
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
               "reviewer": reviewer, "note": note, "llm_verdict": (llm or {}).get("verdict")}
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
