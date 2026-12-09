"""Human decisions on non-sports pairs: a person reads a held (or any) pair and approves or rejects it.

One JSON line per decision in data/match_review/human_decisions.jsonl, appended, never edited; the latest line wins.
Since 2026-12-08 (DECISIONS D16) a decision is made on the pair's *template* (nonsports/templates.py: both rulebooks
with numbers, dates and month names replaced, plus the relationship), so it covers every pair of the run that shares
the two wordings and every later pair with the same wordings: a renewed strike ladder or next month's market needs
no second look. A reworded rule is a new template, so a decision cannot outlive the text it was made on. Older rows
(no template_key) bind to one pair through both venues' rules hashes, as before.

  approve          tradeable without the review's cap (the person found no difference)
  approve_capped   tradeable with the cap (DEFAULT_CAP dollars per pair unless the review set one)
  reject           never flagged, whatever the reviewer decides
  defer            hand the pair back to the reviewer: the earlier decision no longer applies

nonsports.flag applies them; the dashboard (Non-sports -> Review, and the per-pair form in Pairs & reviews) records
them. Only people write here: never fill it from a model's answer.

Each row also keeps the reviewer's answer at decision time under "llm" (decision, tier, findings, reasoning) and the
person's label in the reviewer's own vocabulary under "label", so the log doubles as a labelled set:
`python -m nonsports.human export [out.jsonl]` joins it with the run's frozen rulebooks and titles into one JSONL of
{input, model_response, target, human} rows for a later fine-tune or evaluation. The prompt the model saw is not
stored per pair (match_review caches responses by prompt hash), so "messages" is null; the rulebooks are the input.
"""
import json
import sys
import threading
import time
from pathlib import Path

from collector.config import DATA

from . import templates as T

PATH = DATA / "match_review" / "human_decisions.jsonl"
RUNS = DATA / "non_sports_runs"
DECISIONS = ("approve", "approve_capped", "reject", "defer")
DEFAULT_CAP = 1000
MAX_NAME, MAX_NOTE = 60, 500
# the person's decision in the vocabulary the reviewer answers in (match_review/decide.py, policy/match_review.yaml)
LABEL = {"approve": {"decision": "approved", "tier": "Equivalent", "eligibility": "eligible"},
         "approve_capped": {"decision": "approved_with_exceptional", "tier": "Minor", "eligibility": "eligible_capped"},
         "reject": {"decision": "rejected", "tier": "Blocking", "eligibility": "excluded"}}
LLM_KEYS = ("decision", "tier", "eligibility", "decision_reason", "findings", "exceptional_risks", "summary", "checklist",
            "second_look", "size_cap", "max_risk", "policy_version", "review_source", "decided_by")
_lock = threading.Lock()


def record(pair_id, decision, reviewer, note, kalshi_rules_hash, polyus_rules_hash, path=None, now_ms=None,
           template_key=None, n_pairs=None, run=None, review=None):
    """Append one decision and return it. Raises ValueError on bad input.

    template_key: the decision covers every pair with this key (nonsports/templates.py); None binds it to this pair
    through the rules hashes. review: the reviewer's record for the pair (reviews_slim row), kept under "llm"."""
    reviewer, note = str(reviewer or "").strip(), str(note or "").strip()
    if decision not in DECISIONS:
        raise ValueError(f"decision must be one of {', '.join(DECISIONS)}")
    if not reviewer or len(reviewer) > MAX_NAME:
        raise ValueError(f"give your name (at most {MAX_NAME} characters)")
    if len(note) > MAX_NOTE:
        raise ValueError(f"the note is longer than {MAX_NOTE} characters")
    if decision in ("approve", "reject") and not note:
        raise ValueError("say why in the note (what you checked)")
    if not pair_id or not kalshi_rules_hash or not polyus_rules_hash:
        raise ValueError("the pair or its rules hashes are missing")
    row = {"ts_ms": now_ms if now_ms is not None else int(time.time() * 1000), "pair_id": pair_id, "decision": decision,
           "reviewer": reviewer, "note": note, "kalshi_rules_hash": kalshi_rules_hash, "polyus_rules_hash": polyus_rules_hash,
           "template_key": template_key or None, "n_pairs": n_pairs, "run": run,
           "llm": {k: review.get(k) for k in LLM_KEYS if k in review} if isinstance(review, dict) else None,
           "label": LABEL.get(decision)}
    path = Path(path or PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    with _lock, path.open("a") as f:
        f.write(json.dumps(row) + "\n")
    return row


def _rows(path=None):
    path = Path(path or PATH)
    if not path.exists():
        return []
    out = []
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if row.get("pair_id") and row.get("decision") in DECISIONS:
            out.append(row)
    return out


def latest(path=None):
    """{pair_id: the latest decision made on that pair} (a deferral is a row too: see decision_for)."""
    return {r["pair_id"]: r for r in _rows(path)}


def by_template(path=None):
    """{template_key: the latest decision made on any pair of that template}."""
    return {r["template_key"]: r for r in _rows(path) if r.get("template_key")}


def decision_for(pair_id, template_key, pair_decisions, template_decisions):
    """The decision that applies to a pair: the newest of the one made on the pair itself and the one made on its
    template; None when there is none or the newest is a deferral."""
    cands = [d for d in (pair_decisions.get(pair_id), template_decisions.get(template_key) if template_key else None) if d]
    if not cands:
        return None
    d = max(cands, key=lambda x: x.get("ts_ms") or 0)
    return None if d["decision"] == "defer" else d


def applies(decision, kalshi_rules_hash, polyus_rules_hash, template_key=None):
    """True while the pair's rules are the ones the person read: the same template (both wordings unchanged up to
    numbers and dates), or for a pair-bound decision both venues' rules hashes."""
    if not decision:
        return False
    if decision.get("template_key"):
        return bool(template_key) and decision["template_key"] == template_key
    return decision.get("kalshi_rules_hash") == kalshi_rules_hash and decision.get("polyus_rules_hash") == polyus_rules_hash


# ---------------------------------------------------------------- labelled set

def dataset(path=None, runs_root=None):
    """The decisions in force joined with the run each was made on: one row per pair the decision covers.

    Rows: source "nonsports", run, pair_id, template_key, via ("pair": the pair the person read; "template": a sibling
    with the same wordings), category, relationship, input {kalshi/polyus title, market, yes label, rules}, messages
    (None: the prompt is not stored per pair), model_response (the reviewer's record at decision time, or the run's),
    target (model_response with decision, tier and eligibility replaced by the person's label), human {decision,
    label, reviewer, note, ts_ms}. Deferrals carry no label and are left out."""
    from nonsports.flag import completed_runs, read_run

    runs_root = Path(runs_root or RUNS)
    rows = _rows(path)
    current = {}
    for r in rows:                                   # the row in force per pair / per template
        current[("pair", r["pair_id"])] = r
        if r.get("template_key"):
            current[("template", r["template_key"])] = r
    out, cache = [], {}

    def run_data(run):
        if run not in cache:
            flags, reviews = read_run(run)
            keys = T.run_templates(run, flags)
            uids = {f["kalshi_market_uid"] for f in flags} | {f["polyus_market_uid"] for f in flags}
            cat = T.run_catalog(run, uids, sorted(set(T.RULES_COLS) | set(T.TITLE_COLS)))
            cache[run] = (flags, reviews, keys, cat)
        return cache[run]

    def run_of(d):
        """The run a decision was made on; for a row from before runs were recorded, the newest run holding the pair."""
        runs = completed_runs(runs_root)
        if d.get("run"):
            return next((r for r in runs if r.name == d["run"]), None)
        return next((r for r in reversed(runs) if any(f["pair_id"] == d["pair_id"] for f in read_run(r)[0])), None)

    def market(cat, uid):
        r = cat.get(uid) or {}
        return {"market_uid": uid, "event_title": r.get("event_title"), "market": r.get("market_question") or r.get("market_title"),
                "yes": r.get("yes_title") or r.get("yes_side_label"), "close_time_ms": r.get("close_time_ms"),
                "rules": T.rules_text(r, uid.split(":", 1)[0]) if r else None}

    seen = set()
    for key, d in sorted(current.items(), key=lambda kv: kv[1]["ts_ms"]):
        if d["decision"] == "defer":
            continue
        run = run_of(d)
        if run is None:
            continue
        flags, reviews, keys, cat = run_data(run)
        covered = [f for f in flags if (key[0] == "template" and keys.get(f["pair_id"]) == key[1]) or f["pair_id"] == d["pair_id"]]
        label = d.get("label") or LABEL[d["decision"]]
        for f in covered:
            if (d["ts_ms"], f["pair_id"]) in seen:
                continue
            seen.add((d["ts_ms"], f["pair_id"]))
            response = (d.get("llm") if f["pair_id"] == d["pair_id"] and d.get("llm") else None) or \
                {k: v for k, v in reviews.get(f["pair_id"], {}).items() if k in LLM_KEYS} or None
            out.append({"source": "nonsports", "run": run.name, "pair_id": f["pair_id"], "template_key": keys.get(f["pair_id"]),
                        "via": "pair" if f["pair_id"] == d["pair_id"] else "template",
                        "category": reviews.get(f["pair_id"], {}).get("category"), "relationship": f.get("relationship"),
                        "input": {"kalshi": market(cat, f["kalshi_market_uid"]), "polyus": market(cat, f["polyus_market_uid"]),
                                  "relationship": f.get("relationship")},
                        "messages": None, "model_response": response,
                        "target": {**response, **label} if response else label,
                        "human": {"decision": d["decision"], "label": label, "reviewer": d["reviewer"], "note": d["note"],
                                  "ts_ms": d["ts_ms"]}})
    out.sort(key=lambda r: (r["human"]["ts_ms"], r["pair_id"]))
    return out


if __name__ == "__main__":
    if sys.argv[1:2] != ["export"]:
        sys.exit("usage: python -m nonsports.human export [out.jsonl]   # labelled pairs joined with the rulebooks the reviewer saw")
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else DATA / "match_review" / "labelled.jsonl"
    rows = dataset()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(f"{len(rows)} labelled pairs ({sum(1 for r in rows if r['via'] == 'pair')} read by a person, "
          f"{sum(1 for r in rows if r['via'] == 'template')} via their template) -> {out}")
