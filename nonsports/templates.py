"""Template keys for non-sports pairs (decided 2026-12-08, DECISIONS D16): one key per pair of rule wordings.

The sports lane reviews rule *templates* (one Kalshi wording x one Polymarket US wording) so one decision covers
every market pair that shares them. Non-sports markets recur the same way: a Bitcoin strike ladder, the weekly gas
price, the monthly Treasury yield, every award nominee, both parties of one race, all carry the same two rulebooks
with only numbers, dates and month names changed. The template key is a hash of both rulebooks with those parts
replaced (candidates.common.rules_template, the matcher's grouping key) plus the relationship, so a human decision
made on one pair applies to every pair with the same wordings, and a reworded rule is a new template.

Keys are computed from a run's frozen catalog (data/non_sports_runs/run-*/catalog/*.parquet), so runs reviewed before
this module existed get keys too, and cached next to the run in template_keys.json.
"""
import hashlib
import json
import re
from pathlib import Path

import pyarrow.parquet as pq

from candidates.common import rules_template

VERSION = "ns-template-2"
MONTH = re.compile(r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December|"
                   r"Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\b\.?", re.I)
WEEKDAY = re.compile(r"\b(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b", re.I)
SIDE_WORDS = {"yes", "no", "over", "under", "tie", "draw"}
RULES_COLS = ["market_uid", "rules_primary", "rules_secondary", "description", "rules_disclaimer"]
NAME_COLS = ["market_uid", "market_title", "yes_title", "no_title"]
TITLE_COLS = ["market_uid", "event_title", "market_title", "market_question", "yes_title", "yes_side_label", "close_time_ms",
              "category", "market_url"]


def names(row):
    """A market's own parameter names from the venue's structured fields (its outcome labels and title): the
    candidate, party, team or nominee the rules name, never read from the rules text itself."""
    out = set()
    for v in (row.get("yes_title"), row.get("no_title"), row.get("market_title")):
        if isinstance(v, str):
            v = v.strip()
            if len(v) >= 3 and v.lower() not in SIDE_WORDS and not re.fullmatch(r"[\d.,$%+\-\s]+", v):
                out.add(v)
    return out


def normalise(text, market_names=()):
    """Rules text with the market's own names, numbers, dates, clock times, month and weekday names replaced."""
    t = text or ""
    for n in sorted({x for x in market_names if x}, key=len, reverse=True):
        t = re.sub(r"(?:\bthe\s+)?" + re.escape(n), "{X}", t, flags=re.I)
    t = MONTH.sub("{MONTH}", WEEKDAY.sub("{DAY}", t))
    return rules_template(t, ()).lower()


def template_key(kalshi_rules, polyus_rules, relationship, kalshi_names=(), polyus_names=()):
    """16 hex characters identifying (normalised Kalshi rules, normalised Polymarket US rules, relationship)."""
    payload = json.dumps([VERSION, normalise(kalshi_rules, kalshi_names), normalise(polyus_rules, polyus_names), relationship or ""],
                         ensure_ascii=False)
    return hashlib.sha1(payload.encode("utf-8")).hexdigest()[:16]


def rules_text(row, platform):
    """One market's rulebook as the judge reads it: Kalshi primary + secondary, Polymarket US description + disclaimer."""
    parts = (row.get("rules_primary"), row.get("rules_secondary")) if platform == "KALSHI" else (row.get("description"), row.get("rules_disclaimer"))
    return "\n\n".join(x for x in parts if isinstance(x, str) and x.strip())


def run_catalog(run, uids, cols=RULES_COLS):
    """{market_uid: row} from a run's frozen catalog for these uids (both platforms)."""
    out = {}
    cat = Path(run) / "catalog"
    for plat in ("KALSHI", "POLYUS"):
        p = cat / f"{plat}.parquet"
        mine = sorted(u for u in uids if u.startswith(plat + ":"))
        if not p.exists() or not mine:
            continue
        have = set(pq.read_schema(p).names)
        t = pq.read_table(p, columns=[c for c in cols if c in have], filters=[("market_uid", "in", mine)])
        for r in t.to_pylist():
            out[r["market_uid"]] = r
    return out


def run_rules(run, uids):
    """{market_uid: rules text} from the run's frozen catalog."""
    return {u: rules_text(r, u.split(":", 1)[0]) for u, r in run_catalog(run, uids).items()}


def run_templates(run, rows=None):
    """{pair_id: template_key} for every pair of a run, from its frozen catalog; cached in <run>/template_keys.json
    (rebuilt when match_flags.parquet is newer). {} when the run has no catalog (nothing to key on)."""
    run = Path(run)
    flags, cache = run / "match_flags.parquet", run / "template_keys.json"
    if not (run / "catalog").is_dir() or not flags.exists():
        return {}
    if cache.exists() and cache.stat().st_mtime >= flags.stat().st_mtime:
        try:
            d = json.loads(cache.read_text())
            if d.get("version") == VERSION:
                return d["keys"]
        except (OSError, ValueError, KeyError):
            pass
    if rows is None:
        rows = pq.read_table(flags, columns=["pair_id", "kalshi_market_uid", "polyus_market_uid", "relationship"]).to_pylist()
    cat = run_catalog(run, {r["kalshi_market_uid"] for r in rows} | {r["polyus_market_uid"] for r in rows}, RULES_COLS + NAME_COLS[1:])
    keys = {}
    for r in rows:
        k, p = cat.get(r["kalshi_market_uid"]), cat.get(r["polyus_market_uid"])
        k_rules, p_rules = rules_text(k or {}, "KALSHI"), rules_text(p or {}, "POLYUS")
        if k_rules and p_rules:
            keys[r["pair_id"]] = template_key(k_rules, p_rules, r.get("relationship"), names(k), names(p))
    tmp = cache.with_suffix(".tmp")
    tmp.write_text(json.dumps({"version": VERSION, "keys": keys}))
    tmp.replace(cache)
    return keys
