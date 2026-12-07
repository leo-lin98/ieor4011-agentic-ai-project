"""Human decisions on non-sports pairs: a person reads a held (or any) pair and approves or rejects it.

One JSON line per decision in data/match_review/human_decisions.jsonl, appended, never edited; the latest line for a
pair wins. A decision records both venues' rules hashes at the time: it applies only while both are unchanged, so a
rule edit on either venue sends the pair back to the reviewer and to a person.

  approve          tradeable without the review's cap (the person found no difference)
  approve_capped   tradeable with the cap (DEFAULT_CAP dollars per pair unless the review set one)
  reject           never flagged, whatever the reviewer decides

nonsports.flag applies them; the dashboard (Non-sports -> Pairs & reviews) records them. Only people write here:
never fill it from a model's answer.
"""
import json
import threading
import time
from pathlib import Path

from collector.config import DATA

PATH = DATA / "match_review" / "human_decisions.jsonl"
DECISIONS = ("approve", "approve_capped", "reject")
DEFAULT_CAP = 1000
MAX_NAME, MAX_NOTE = 60, 500
_lock = threading.Lock()


def record(pair_id, decision, reviewer, note, kalshi_rules_hash, polyus_rules_hash, path=None, now_ms=None):
    """Append one decision and return it. Raises ValueError on bad input."""
    reviewer, note = str(reviewer or "").strip(), str(note or "").strip()
    if decision not in DECISIONS:
        raise ValueError(f"decision must be one of {', '.join(DECISIONS)}")
    if not reviewer or len(reviewer) > MAX_NAME:
        raise ValueError(f"give your name (at most {MAX_NAME} characters)")
    if len(note) > MAX_NOTE:
        raise ValueError(f"the note is longer than {MAX_NOTE} characters")
    if decision != "approve_capped" and not note:
        raise ValueError("say why in the note (what you checked)")
    if not pair_id or not kalshi_rules_hash or not polyus_rules_hash:
        raise ValueError("the pair or its rules hashes are missing")
    row = {"ts_ms": now_ms if now_ms is not None else int(time.time() * 1000), "pair_id": pair_id, "decision": decision,
           "reviewer": reviewer, "note": note, "kalshi_rules_hash": kalshi_rules_hash, "polyus_rules_hash": polyus_rules_hash}
    path = Path(path or PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    with _lock, path.open("a") as f:
        f.write(json.dumps(row) + "\n")
    return row


def latest(path=None):
    """{pair_id: the latest decision}."""
    out, path = {}, Path(path or PATH)
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if row.get("pair_id") and row.get("decision") in DECISIONS:
            out[row["pair_id"]] = row
    return out


def applies(decision, kalshi_rules_hash, polyus_rules_hash):
    """True while both venues' rules are the ones the person read."""
    return bool(decision) and decision.get("kalshi_rules_hash") == kalshi_rules_hash \
        and decision.get("polyus_rules_hash") == polyus_rules_hash
