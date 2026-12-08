"""Rule templates for reusing a reviewed verdict across markets that share wording (spec A6).

A template is a market's frozen documents with only that market's own parameter values replaced:
team and player names, its event date and scheduled time, and its strikes, all read from the
venue's structured fields. Station, source, index and authority names, and rule terms such as
"48 hours", "$0.50" or "11:59 PM", are never replaced. Only whitespace, Unicode form and curly
quote characters are normalized. Two pairs share a template key only when every document matches
exactly after that substitution and the side mapping is the same; there is no similarity threshold.

Unlike candidates.common.rules_template (the matcher's grouping key, which replaces every number),
this key keeps every rule term, because a reused verdict must rest on identical rules.
"""
import hashlib
import json
import re
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from zoneinfo import ZoneInfo

from .extraction import quote_text

VERSION = "template-2"
EASTERN = ZoneInfo("America/New_York")
KALSHI_DATE = re.compile(r"-(\d{2})(JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)(\d{2})")
MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")
SIDE_WORDS = {"yes", "no", "over", "under", "tie", "draw"}
# The game's scheduled time in the rule's own "scheduled for <date> at <time> <zone>" slot. It is the
# market's parameter even when it disagrees with gameStartTime; that conflict is a per-pair finding.
SCHEDULED_TIME = re.compile(r"\bscheduled for [A-Za-z]+\.? \d{1,2}, \d{4},? at (\d{1,2}:\d{2} ?[AP]M(?: ?[ECMP][SD]?T)?)",
                            re.I)


def _names(*values):
    names = set()
    for value in values:
        if isinstance(value, str):
            value = value.strip()
            if len(value) >= 2 and value.lower() not in SIDE_WORDS and not re.fullmatch(r"[\d.,$%+-]+", value):
                names.add(value)
    return names


def _date_formats(day):
    month, short = day.strftime("%B"), day.strftime("%b")
    forms = {f"{month} {day.day}, {day.year}", f"{month} {day.day:02d}, {day.year}", f"{short} {day.day}, {day.year}",
             f"{short}. {day.day}, {day.year}", f"{short} {day.day:02d}, {day.year}", day.isoformat(),
             f"{month} {day.day}", f"{short} {day.day}"}
    if short == "Sep":
        forms |= {f"Sept {day.day}, {day.year}", f"Sept. {day.day}, {day.year}"}
    return forms


def _time_formats(moment):
    hour = moment.hour % 12 or 12
    clock = f"{hour}:{moment.minute:02d}"
    half = "AM" if moment.hour < 12 else "PM"
    return {f"{clock}{half} ET", f"{clock} {half} ET", f"{clock}{half}", f"{clock} {half}"}


def _strike_formats(value):
    try:
        number = Decimal(str(value))
    except InvalidOperation:
        return set()
    if not number.is_finite():
        return set()
    plain = format(number.normalize(), "f")
    whole = f"{number:,.0f}" if number == number.to_integral_value() else None
    forms = {plain, f"{number:,.2f}", f"{number:.2f}"}
    if whole:
        forms |= {whole, f"{int(number)}"}
    return forms | {f"${form}" for form in forms}


def parameters(snapshot):
    """The market's own values, from structured venue fields only."""
    raw = snapshot.get("raw") or {}
    market, event = raw.get("market") or {}, raw.get("event") or {}
    names, dates, times, strikes, short_names = set(), set(), set(), set(), set()
    if snapshot.get("venue") == "kalshi":
        names |= _names(market.get("yes_sub_title"), market.get("no_sub_title"))
        title = event.get("title") or ""
        names |= _names(*re.split(r"\s+vs\.?\s+", title)) if " vs" in title else set()
        sub_title = event.get("sub_title") or ""
        names |= _names(*re.split(r"\s+vs\.?\s+", re.sub(r"\s*\(.*\)$", "", sub_title))) if " vs" in sub_title else set()
        match = KALSHI_DATE.search(market.get("event_ticker") or market.get("ticker") or "")
        if match:
            dates.add(date(2000 + int(match[1]), MONTHS.index(match[2]) + 1, int(match[3])))
        for key in ("floor_strike", "cap_strike"):
            if market.get(key) is not None:
                strikes |= _strike_formats(market[key])
    else:
        for side in market.get("marketSides") or []:
            team = side.get("team") or {}
            abbreviation = (team.get("abbreviation") or "").upper()
            names |= _names(side.get("description"), team.get("name"), team.get("alias"), team.get("safeName"),
                            abbreviation)
            if abbreviation and team.get("safeName"):
                names.add(f"{abbreviation} {team['safeName']}")
            if team.get("safeName"):
                short_names.add(team["safeName"])
        start = market.get("gameStartTime")
        if start:
            moment = datetime.fromisoformat(start.replace("Z", "+00:00")).astimezone(EASTERN)
            dates.add(moment.date())
            times |= _time_formats(moment)
        for text in (snapshot.get("documents") or {}).values():
            times |= set(SCHEDULED_TIME.findall(text))
    return {"TEAM": names, "TEAM_SHORT": short_names,
            "DATE": {form for day in dates for form in _date_formats(day)}, "TIME": times, "STRIKE": strikes}


def template(text, params):
    text = quote_text(text)
    for short in sorted(params.get("TEAM_SHORT", ()), key=len, reverse=True):
        # "LA Clippers", "NY Knicks": a 2-3 letter city code before the team's short name.
        text = re.sub(rf"\b[A-Z]{{2,3}} {re.escape(short)}\b", "{TEAM}", text)
    for placeholder in ("DATE", "TIME", "STRIKE", "TEAM"):  # Dates before names: "Dec 1" contains no team.
        for value in sorted(params.get(placeholder, ()), key=len, reverse=True):
            text = re.sub(rf"(?<![\w$.,]){re.escape(value)}(?![\w]|[.,]\d)", f"{{{placeholder}}}", text)
    return text


def template_key(kalshi_snapshot, polyus_snapshot, direction):
    """Key and templates for a pair. Each venue's documents are templated with the parameters of
    both legs, since both describe the same game or strike."""
    params = {name: parameters(kalshi_snapshot)[name] | parameters(polyus_snapshot)[name]
              for name in ("TEAM", "TEAM_SHORT", "DATE", "TIME", "STRIKE")}
    # Product terms are shared documents, not market text: their worked examples name real teams,
    # so they are kept verbatim (normalized only) and match by content.
    templates = {venue: {doc: quote_text(text) if doc.startswith("product_terms") else template(text, params)
                         for doc, text in sorted(snapshot["documents"].items())}
                 for venue, snapshot in (("kalshi", kalshi_snapshot), ("polymarket", polyus_snapshot))}
    digest = hashlib.sha256(json.dumps([VERSION, direction, templates["kalshi"], templates["polymarket"]],
                                       sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    return digest, templates
