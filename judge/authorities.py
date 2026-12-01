"""Decide whether two settlement sources are the same authority before judging a difference.

Ported from settlement_rules/authorities.py (settlement_rules.zip), with Polymarket US wording
added and findings in the tier judge's format. Three situations are kept apart:

  1. Different names for one authority ("the Governing League" + an NBA game vs the NBA): same.
  2. One authority, different instruments (BRTI vs ERTI, KNYC vs KLGA) for a measured value: Blocking.
  3. Different authorities: Blocking for a measured value; Minor when both are official reporters
     of one official outcome; Material when one side settles on a call or by judgment.

A name nobody can resolve is a question for a human (Material), never Blocking or Equivalent.
Resolution order for one source: URL domain, then alias, then a name that needs the event's
league ("the governing body responsible for the game").
"""
import re
from urllib.parse import urlparse

AUTHORITIES = {
    "NBA": "league", "NFL": "league", "NCAA": "league", "NHL": "league", "MLB": "league",
    "NWS": "weather_agency", "TWC": "weather_relay",
    "CF_BENCHMARKS": "index_provider", "KAIKO": "index_provider", "BINANCE": "exchange",
    "CHAINLINK": "oracle", "PYTH": "oracle",
    "FED": "government", "BEA": "government", "BLS": "government", "NBER": "research_body",
    "US_GOV": "government",
    "AP": "media", "ESPN": "media", "FOX": "media", "NBC": "media",
    "TIME": "publisher", "AMPAS": "awards_body", "TGA": "awards_body", "LMARENA": "leaderboard",
    "DNC": "party", "RNC": "party",
    "CREDIBLE_REPORTING": "judgment", "UMA_ORACLE": "judgment",
}
# A relay republishes another authority's data; it counts as the origin only for the same measure.
RELAYS = {"TWC": "NWS"}
DOMAINS = {
    "nba.com": "NBA", "nfl.com": "NFL", "ncaa.com": "NCAA", "nhl.com": "NHL", "mlb.com": "MLB",
    "espn.com": "ESPN", "apnews.com": "AP", "foxsports.com": "FOX", "foxnews.com": "FOX", "nbcnews.com": "NBC",
    "federalreserve.gov": "FED", "bea.gov": "BEA", "bls.gov": "BLS", "nber.org": "NBER",
    "whitehouse.gov": "US_GOV",
    "cfbenchmarks.com": "CF_BENCHMARKS", "kaiko.com": "KAIKO", "binance.com": "BINANCE",
    "chain.link": "CHAINLINK", "pyth.network": "PYTH",
    "weather.com": "TWC", "aviationweather.gov": "NWS", "weather.gov": "NWS",
    "time.com": "TIME", "oscars.org": "AMPAS", "thegameawards.com": "TGA",
    "lmarena.ai": "LMARENA", "arena.ai": "LMARENA", "democrats.org": "DNC", "gop.com": "RNC",
}
ALIASES = {
    "nba": "NBA", "national basketball association": "NBA",
    "nfl": "NFL", "national football league": "NFL",
    "ncaa": "NCAA", "kalshi using information originating from the ncaa": "NCAA",
    "national weather service": "NWS", "nws": "NWS", "the weather company": "TWC",
    "cf benchmarks": "CF_BENCHMARKS", "cf benchmarks ltd": "CF_BENCHMARKS", "binance": "BINANCE",
    "kaiko": "KAIKO", "chainlink": "CHAINLINK", "pyth": "PYTH", "pyth network": "PYTH",
    "federal reserve": "FED", "the federal reserve": "FED", "federal reserve system": "FED",
    "federal reserve board": "FED", "board of governors of the federal reserve system": "FED",
    "fomc": "FED", "federal open market committee": "FED",
    "bureau of economic analysis": "BEA",
    "bureau of labor statistics": "BLS", "u.s. bureau of labor statistics": "BLS", "bls": "BLS",
    "national bureau of economic research": "NBER", "nber": "NBER",
    "associated press": "AP", "ap": "AP", "espn": "ESPN", "fox sports": "FOX", "fox news": "FOX", "nbc": "NBC",
    "time": "TIME", "academy of motion picture arts and sciences": "AMPAS", "ampas": "AMPAS",
    "game awards": "TGA", "the game awards": "TGA",
    "lm arena": "LMARENA", "chatbot arena": "LMARENA", "arena.ai": "LMARENA",
    "democratic party": "DNC", "republican party": "RNC",
    "office of the presidency": "US_GOV",
    "consensus of credible reporting": "CREDIBLE_REPORTING",
}
# Names that mean "the league of this event". Kalshi writes "the Governing League"; Polymarket US
# writes "the official governing body, sanctioning organization, or league office".
LEAGUE_WORDING = re.compile(
    r"\b(?:governing league|league or association governing|governing body|sanctioning organi[sz]ation|"
    r"league office)\b")
LEAGUES = {"nfl": "NFL", "nba": "NBA", "ncaaf": "NCAA", "ncaab": "NCAA", "nhl": "NHL", "mlb": "MLB"}
KALSHI_SERIES_LEAGUE = (("KXNFL", "nfl"), ("KXNBA", "nba"), ("KXNCAAF", "ncaaf"), ("KXNCAAMB", "ncaab"),
                        ("KXNCAAWB", "ncaab"), ("KXNHL", "nhl"), ("KXMLB", "mlb"))
CALL_KINDS = {"media"}  # Media outlets project or report; leagues, agencies and awards bodies certify.
# Instruments: an explicit code (BRTI, KLGA) or a registered name. Anything else stays unknown.
INSTRUMENT_NAMES = {
    "bitcoin real-time index": "BRTI", "bitcoin real time index": "BRTI", "cf bitcoin real time index": "BRTI",
    "ether real-time index": "ERTI", "ethereum real-time index": "ERTI", "ethereum real time index": "ERTI",
    "central park": "KNYC", "clinyc": "KNYC", "laguardia": "KLGA", "laguardia airport": "KLGA",
}
INSTRUMENT_CODE = re.compile(r"\b(?:BRTI|ERTI|[A-Z]{3,5}RTI|K[A-Z]{3}|CLI[A-Z]{3})\b")


def _norm(text):
    text = re.sub(r"\(.*?\)", " ", (text or "").lower())
    text = re.sub(r"\b(leaderboard|official|website|data|information)\b", " ", text)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9.& ]+", " ", text)).strip()


def league_of(market_id):
    """League for contextual names, from a Kalshi game ticker such as KALSHI:KXNBAGAME-..."""
    ticker = (market_id or "").split(":", 1)[-1].upper()
    return next((league for prefix, league in KALSHI_SERIES_LEAGUE if ticker.startswith(prefix)), None)


def resolve(source, league=None):
    """Return (authority or None, how)."""
    url = source.get("url") or ""
    if url:
        host = urlparse(url if "//" in url else "https://" + url).netloc.lower().removeprefix("www.")
        for domain, authority in DOMAINS.items():
            if host == domain or host.endswith("." + domain):
                return _relay(authority, "domain")
    name = _norm(source.get("name"))
    if name in ALIASES:
        return _relay(ALIASES[name], "alias")
    if LEAGUE_WORDING.search(name) and league in LEAGUES:
        return LEAGUES[league], "context"
    return None, "unresolved"


def _relay(authority, how):
    if authority in RELAYS:
        return RELAYS[authority], f"{how}+relay({authority}->{RELAYS[authority]})"
    return authority, how


def instrument_key(text):
    if not text:
        return None
    named = INSTRUMENT_NAMES.get(_norm(text)) or INSTRUMENT_NAMES.get(" ".join(text.lower().split()))
    if named:
        return named
    codes = {INSTRUMENT_NAMES.get(code.lower(), code) for code in INSTRUMENT_CODE.findall(text)}
    return codes.pop() if len(codes) == 1 else None


def value_kind(left, right):
    """measurement for a numeric reading, official_outcome for a declared result, else unknown."""
    kinds = set()
    for fields in (left, right):
        # What decides the fact comes first: a threshold on an official decision (a Fed rate move)
        # is still an official outcome, while a published data value is a measurement.
        standard = ((fields.get("evidence_standard") or {}).get("value") or {}).get("kind")
        if standard in ("official", "transcript", "credible_reporting", "oracle_vote"):
            kinds.add("official_outcome")
            continue
        if standard in ("data_release", "publisher_metric"):
            kinds.add("measurement")
            continue
        comparison = (fields.get("comparison") or {}).get("value") or {}
        kind = comparison.get("kind")
        if kind in ("threshold", "bucket", "vs_reference", "rank", "order"):
            kinds.add("measurement")
        elif kind in ("binary_event", "vs_entity"):
            kinds.add("official_outcome")
    return kinds.pop() if len(kinds) == 1 else "unknown"


def _finding(check, tier, reason, kalshi, polymarket, key=None):
    item = {"check": check, "tier": tier, "reason": reason,
            "evidence": {"kalshi": kalshi, "polymarket": polymarket}}
    if key:
        item["key"] = key
    return item


def compare_sources(kalshi, polymarket, *, kind="unknown", league=None, event_id=""):
    """Compare two lists of source dicts (name, url, role, instrument, measure, stage)."""
    rk = [(source, *resolve(source, league)) for source in kalshi]
    rp = [(source, *resolve(source, league)) for source in polymarket]
    findings = []

    def names(resolved):
        return [{"name": s.get("name"), "url": s.get("url"), "authority": a, "how": how} for s, a, how in resolved]

    unresolved = sorted({s.get("name") or s.get("url") for s, a, _ in rk + rp if a is None and s.get("role") == "primary"})
    if unresolved or not rk or not rp:
        asked = unresolved or ["(missing source)"]
        findings.append(_finding(
            "source_unresolved", "Material",
            f"Cannot tell whether {', '.join(asked)} is the same authority as the other venue's source.",
            names(rk), names(rp), key=f"{event_id}|source|{'|'.join(asked)}"))
        return {"relation": "unresolved", "findings": findings, "kalshi": names(rk), "polymarket": names(rp)}

    kp = {a for s, a, _ in rk if s.get("role") == "primary"}
    pp = {a for s, a, _ in rp if s.get("role") == "primary"}
    relation = "same"
    if kp & pp:
        shared = kp & pp
        relayed = [how for s, a, how in rk + rp if a in shared and "relay" in how]
        if relayed:
            km = {s.get("measure") for s, a, _ in rk if a in shared}
            pm = {s.get("measure") for s, a, _ in rp if a in shared}
            if None in km or None in pm or not km & pm:
                findings.append(_finding(
                    "relay_measure", "Material",
                    "The shared origin is reached through a relay; it counts as the origin only for the same measure.",
                    names(rk), names(rp), key=f"{event_id}|relay"))
        if kind == "measurement":
            ki = {instrument_key(s.get("instrument")) for s, a, _ in rk if a in shared}
            pi = {instrument_key(s.get("instrument")) for s, a, _ in rp if a in shared}
            if None in ki or None in pi:
                relation = "unresolved"
                findings.append(_finding(
                    "instrument_unknown", "Material",
                    "Same authority, but an instrument (station, index or pair) is not identified on both venues.",
                    names(rk), names(rp), key=f"{event_id}|instrument"))
            elif not ki & pi:
                relation = "same_authority_different_instrument"
                findings.append(_finding(
                    "instrument_mismatch", "Blocking",
                    f"Same authority ({', '.join(sorted(shared))}) but different instruments: "
                    f"{sorted(ki)} vs {sorted(pi)}.", names(rk), names(rp)))
        extra = (kp ^ pp) - {"CREDIBLE_REPORTING"}
        if extra:
            findings.append(_finding("extra_primary_source", "Minor",
                                     f"One venue also names {sorted(extra)} as a primary source.", names(rk), names(rp)))
    else:
        relation = "different"
        if kind == "measurement":
            findings.append(_finding(
                "authority_mismatch", "Blocking",
                f"Different authorities measure the value ({sorted(kp)} vs {sorted(pp)}).", names(rk), names(rp)))
        elif kind == "official_outcome":
            def stages(resolved):
                return {s.get("stage") if s.get("stage") in ("official", "call")
                        else "call" if AUTHORITIES.get(a) in CALL_KINDS else "official"
                        for s, a, _ in resolved if s.get("role") == "primary"}
            ks, ps = stages(rk), stages(rp)
            if ks == ps == {"official"}:
                findings.append(_finding(
                    "reporter_mismatch", "Minor",
                    f"Different official reporters ({sorted(kp)} vs {sorted(pp)}) of one official outcome.",
                    names(rk), names(rp)))
            else:
                findings.append(_finding(
                    "settlement_stage", "Material",
                    f"Different reporters at different stages ({sorted(ks)} vs {sorted(ps)}); a call can precede "
                    "or contradict the official result.", names(rk), names(rp), key=f"{event_id}|stage"))
        else:
            findings.append(_finding(
                "authority_mismatch_unclassified", "Material",
                f"Different authorities ({sorted(kp)} vs {sorted(pp)}) and the kind of fact is unknown.",
                names(rk), names(rp), key=f"{event_id}|authority"))
    for resolved, venue in ((rk, "Kalshi"), (rp, "Polymarket US")):
        for source, authority, _ in resolved:
            if AUTHORITIES.get(authority) == "judgment":
                findings.append(_finding(
                    "judgment_source", "Minor" if source.get("role") == "secondary" else "Material",
                    f"{source.get('name')} lets {venue} settle by judgment ({source.get('role')}).",
                    names(rk), names(rp)))
    return {"relation": relation, "findings": findings, "kalshi": names(rk), "polymarket": names(rp)}
