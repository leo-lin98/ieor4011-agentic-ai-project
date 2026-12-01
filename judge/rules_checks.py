"""Code checks on a verified extraction (spec A3): coverage, operator wording, and time math.

The quote check runs in tier_rules.validate_extraction and the double extraction in judge_pair;
source identity is in judge.authorities.
"""
import hashlib
import re
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from zoneinfo import ZoneInfo

from . import operator_words
from .extraction import quote_text

# Sentences with these words can change a payout, so some field must have read them.
PAYOUT_WORDS = re.compile(
    r"\b(?:resolv\w*|50-50|fifty-fifty|fair (?:market )?price|cancel\w*|postpon\w*|suspend\w*|ties?|tied|"
    r"void\w*|delay\w*|unavailable|revis\w*|clarification\w*)\b", re.I)
OTHER_OUTCOME = re.compile(r"\bOther\b")  # Capitalized: the "Other" outcome, not the ordinary word.
ZONES = {"ET": "America/New_York", "EST": "America/New_York", "EDT": "America/New_York",
         "EASTERN": "America/New_York", "CT": "America/Chicago", "CST": "America/Chicago",
         "CDT": "America/Chicago", "MT": "America/Denver", "PT": "America/Los_Angeles",
         "PST": "America/Los_Angeles", "PDT": "America/Los_Angeles", "UTC": "UTC", "GMT": "UTC"}
MONTHS = {name: number for number, names in enumerate((
    ("january", "jan"), ("february", "feb"), ("march", "mar"), ("april", "apr"), ("may",), ("june", "jun"),
    ("july", "jul"), ("august", "aug"), ("september", "sep", "sept"), ("october", "oct"),
    ("november", "nov"), ("december", "dec")), 1) for name in names}
DATE = re.compile(r"\b(" + "|".join(sorted(MONTHS, key=len, reverse=True)) + r")\.?\s+(\d{1,2}),?\s+(\d{4})\b", re.I)
CLOCK = re.compile(r"\b(\d{1,2})(?::(\d{2}))?(?::(\d{2}))?\s*([AP])\.?M\.?", re.I)
ZONE = re.compile(r"\b(" + "|".join(ZONES) + r")\b|\bEastern Time\b", re.I)
NUMBER_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
                "fourteen": 14, "thirty": 30, "twenty-four": 24, "forty-eight": 48, "seventy-two": 72}
DURATION = re.compile(r"\b(\d+|" + "|".join(NUMBER_WORDS) + r")\s*\(?\d*\)?\s*(hours?|days?|weeks?)\b", re.I)
UNIT_SECONDS = {"hour": 3600, "day": 86400, "week": 604800}
POSTPONEMENT = re.compile(r"\b(?:postpon\w*|delay\w*|reschedul\w*|suspend\w*)\b", re.I)


def passages(text):
    """Sentences of one document. Single line breaks are joined, because PDF text breaks
    sentences across lines; blank lines and sentence ends separate passages."""
    for paragraph in re.split(r"\n\s*\n", text):
        for sentence in re.split(r"(?<=[.!?])\s+(?=\S)", " ".join(paragraph.split())):
            if sentence.strip():
                yield sentence.strip()


def _passages(documents):
    for document_id, text in documents.items():
        for passage in passages(text):
            yield document_id, passage


def _quotes(fields):
    return [quote_text(q["quote"]) for item in fields.values() for q in item.get("quotes", [])]


def coverage(fields, documents, market_id):
    """Payout sentences that no extracted field quoted (A3.3)."""
    quoted = _quotes(fields)
    findings, seen = [], set()
    for document_id, passage in _passages(documents):
        if not (PAYOUT_WORDS.search(passage) or OTHER_OUTCOME.search(passage)):
            continue
        text = quote_text(passage)
        if text in seen or any(text in quote or quote in text for quote in quoted if quote):
            continue
        seen.add(text)
        # Keyed by the clause itself: one answer covers every market that shares these terms.
        digest = hashlib.sha256(text.encode()).hexdigest()[:12]
        findings.append({"check": "unread_clause", "tier": "Material", "key": f"unread|{digest}",
                         "reason": "A payout-relevant sentence is not quoted by any extracted field.",
                         "evidence": {"market": market_id, "document_id": document_id, "quote": passage}})
    return findings


def _number(text):
    try:
        return Decimal(text.replace(",", ""))
    except InvalidOperation:
        return None


def operator_wording(fields, market_id):
    """The threshold operator must agree with comparison wording next to its number (A3.2)."""
    item = fields.get("threshold") or {}
    value = item.get("value")
    if not value:
        return []
    target = _number(value["value"])
    found = set()
    before = re.compile(rf"(?:{operator_words.BEFORE_PATTERN})\s*\$?\s*$", re.I)
    after = re.compile(rf"^\s*(?:%|percent|bps|basis points?|°F)?\s*,?\s*({operator_words.AFTER_PATTERN})", re.I)
    for quote in item.get("quotes", []):
        text = quote["quote"]
        for match in re.finditer(r"\d[\d,]*(?:\.\d+)?", text):
            if _number(match[0]) != target:
                continue
            head = before.search(text[:match.start()])
            if head and not operator_words.negated(text, head.start()):
                found.add(operator_words.before(head[0].strip().rstrip("$").strip()))
            tail = after.match(text[match.end():])
            if tail:
                found.add(operator_words.after(tail[1]))
    if not found or found == {value["op"]}:
        return []
    return [{"check": "operator_wording", "tier": "Material", "key": f"{market_id}|operator",
             "reason": f"The extracted operator {value['op']} disagrees with the quoted wording {sorted(found)}.",
             "evidence": {"market": market_id, "threshold": item}}]


def instant(text):
    """Parse a quoted date with an optional clock and one zone to UTC; None when ambiguous."""
    if not text:
        return None
    dates, zones = DATE.findall(text), {ZONES.get(z.upper(), "America/New_York") if z else "America/New_York"
                                        for z in ZONE.findall(text)}
    if len(dates) != 1 or len(zones) > 1:
        return None
    month, day, year = dates[0]
    clock = CLOCK.search(text)
    if clock and not zones:
        return None  # A clock time needs a zone.
    hour, minute, second = 0, 0, 0
    if clock:
        hour = int(clock[1]) % 12 + (12 if clock[4].upper() == "P" else 0)
        minute, second = int(clock[2] or 0), int(clock[3] or 0)
    zone = ZoneInfo(zones.pop()) if zones else timezone.utc
    try:
        local = datetime(int(year), MONTHS[month.lower()], int(day), hour, minute, second, tzinfo=zone)
    except ValueError:
        return None
    return {"utc": local.astimezone(timezone.utc).isoformat().replace("+00:00", "Z"), "date_only": not clock,
            "zone": None if zone is timezone.utc else str(zone)}


def duration_seconds(text):
    if not text:
        return None
    matches = DURATION.findall(text)
    if len(matches) != 1:
        return None
    amount, unit = matches[0]
    amount = int(amount) if amount.isdigit() else NUMBER_WORDS[amount.lower()]
    return amount * UNIT_SECONDS[unit.lower().rstrip("s")]


def time_math(left, right):
    """Normalize stated times to UTC and compare postponement windows across venues (A3.4)."""
    report, findings = {}, []
    for side, fields in (("kalshi", left), ("polymarket", right)):
        timing = (fields.get("timing") or {}).get("value") or {}
        fallbacks = (fields.get("fallbacks") or {}).get("value") or []
        report[side] = {
            "timing": {key: instant(timing.get(key)) for key in ("start", "end")},
            "fallbacks": [{"trigger": entry["trigger"], "payout": entry["payout"],
                           "deadline_utc": instant(entry.get("deadline")),
                           "window_seconds": duration_seconds(entry.get("deadline")) or duration_seconds(entry["trigger"])}
                          for entry in fallbacks],
        }
    windows = {side: {entry["window_seconds"] for entry in report[side]["fallbacks"]
                      if entry["window_seconds"] and POSTPONEMENT.search(entry["trigger"])}
               for side in report}
    if len(windows["kalshi"]) == 1 and len(windows["polymarket"]) == 1 and windows["kalshi"] != windows["polymarket"]:
        k, p = windows["kalshi"].pop(), windows["polymarket"].pop()
        findings.append({"check": "postponement_window", "tier": "Minor", "gap_seconds": abs(k - p),
                         "reason": f"Postponement windows differ ({timedelta(seconds=k)} vs {timedelta(seconds=p)}).",
                         "evidence": {"kalshi": k, "polymarket": p}})
    return report, findings
