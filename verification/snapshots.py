"""Capture exact Kalshi and Polymarket US legs and their settlement evidence."""

import argparse
import gzip
import hashlib
import io
import json
import os
import re
import tempfile
import unicodedata
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, urljoin, urlsplit
from xml.etree import ElementTree
from zoneinfo import ZoneInfo

import httpx

from collector import kalshi, polyus
from collector.config import KALSHI_BASE, POLYUS_BASE, USER_AGENT
from collector.util import iso_ms

KALSHI_PUBLIC = "https://api.elections.kalshi.com/trade-api/v2"
PLATFORMS = {"kalshi": "KALSHI", "polyus": "POLYUS"}
VENUES = {"kalshi": "kalshi", "polyus": "polymarket_us"}
TERMS_HOSTS = {
    "assets.kalshi.com", "kalshi.com", "www.kalshi.com", "polymarket.us",
    "www.polymarket.us", "polymarketexchange.com", "www.polymarketexchange.com",
}
URLS = re.compile(r"https://[^\s<>\]\)\"']+")
TERMS_REFERENCE = re.compile(r"\b(?:full rules|contract terms|product terms|fair (?:market )?price|contingenc\w*)\b", re.I)
SCHEDULED = re.compile(
    r"\bscheduled for ([A-Za-z]+ \d{1,2}, \d{4})\s+at\s+(\d{1,2}:\d{2})\s*(AM|PM)\s*"
    r"(ET|EST|EDT|CT|CST|CDT|MT|MST|MDT|PT|PST|PDT)\b", re.I,
)
TIMEZONES = {"E": "America/New_York", "C": "America/Chicago",
             "M": "America/Denver", "P": "America/Los_Angeles"}
OFFSETS = {"E": -5, "C": -6, "M": -7, "P": -8}
PASSAGE_BREAK = re.compile(r"\n+|(?<=[.!?])\s+")
KALSHI_FIELDS = (
    "ticker", "event_ticker", "title", "subtitle", "yes_sub_title", "no_sub_title",
    "market_type", "strike_type", "floor_strike", "cap_strike", "custom_strike",
    "open_time", "close_time", "expected_expiration_time", "latest_expiration_time",
    "occurrence_datetime", "can_close_early", "early_close_condition",
)
POLYUS_FIELDS = (
    "id", "slug", "title", "question", "marketSides", "line", "assetPriceTerms", "sportsMarketType",
    "sportsMarketTypeV2", "marketType", "category", "startDate", "endDate", "gameStartTime",
)
EVENT_FIELDS = {
    "kalshi": ("event_ticker", "series_ticker", "strike_date", "strike_period", "product_metadata", "collateral_return_type"),
    "polyus": ("id", "slug", "startDate", "endDate", "teams"),
}
TEAM_FIELDS = ("id", "name", "abbreviation", "displayAbbreviation", "league", "ordering")
SIDE_FIELDS = ("id", "identifier", "description", "marketSideType", "teamId", "long")
XLSX_NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def _stamp(ms=None):
    time = datetime.now(timezone.utc) if ms is None else datetime.fromtimestamp(ms / 1000, timezone.utc)
    return time.isoformat().replace("+00:00", "Z")


def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha(value):
    return hashlib.sha256(value).hexdigest()


def _text(value):
    return value if isinstance(value, str) else _json(value) if value else ""


def _selected(record, fields):
    return {field: record[field] for field in fields if field in record}


def _settlement_fields(side, market, event, row):
    market_fields = _selected(market, KALSHI_FIELDS if side == "kalshi" else POLYUS_FIELDS)
    event_fields = _selected(event, EVENT_FIELDS[side])
    if side == "kalshi" and row.get("game_start_ms"):
        market_fields["catalog_game_start_ms"] = row["game_start_ms"]
    if isinstance(market_fields.get("marketSides"), list):
        market_fields["marketSides"] = [
            _selected(item, SIDE_FIELDS) | {"team": _selected(item.get("team") or {}, TEAM_FIELDS)}
            for item in market_fields["marketSides"]
        ]
    if isinstance(event_fields.get("teams"), list):
        event_fields["teams"] = [_selected(team, TEAM_FIELDS) for team in event_fields["teams"]]
    return market_fields, event_fields


def _normalize(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def _evidence_spans(documents):
    spans = {}
    for document, text in documents.items():
        offset = 0
        for passage in PASSAGE_BREAK.split(text):
            length = len(passage)
            excerpt = passage.strip()
            if excerpt:
                start = offset + length - len(passage.lstrip())
                spans[f"s{len(spans) + 1}"] = {
                    "document_id": document, "quote": excerpt, "start": start, "end": start + len(excerpt),
                }
            offset += length
            gap = PASSAGE_BREAK.match(text, offset)
            if gap:
                offset = gap.end()
    return spans


def load_workbook(path):
    """Read the supplied XLSX pair manifest, preserving model and human fields."""
    with zipfile.ZipFile(path) as workbook:
        book = ElementTree.fromstring(workbook.read("xl/workbook.xml"))
        sheet = next((s for s in book.findall(".//s:sheet", XLSX_NS) if s.get("name") == "US pairs"), None)
        if sheet is None:
            raise ValueError("Workbook must include a US pairs sheet")
        relation = next(v for k, v in sheet.attrib.items() if k.endswith("}id"))
        relations = ElementTree.fromstring(workbook.read("xl/_rels/workbook.xml.rels"))
        target = next(r.get("Target") for r in relations if r.get("Id") == relation)
        target = target.lstrip("/") if target.startswith("/") else f"xl/{target}"
        strings = []
        if "xl/sharedStrings.xml" in workbook.namelist():
            shared = ElementTree.fromstring(workbook.read("xl/sharedStrings.xml"))
            strings = ["".join(t.text or "" for t in item.findall(".//s:t", XLSX_NS)) for item in shared]
        contents = ElementTree.fromstring(workbook.read(target))

    rows = []
    for row in contents.findall(".//s:row", XLSX_NS):
        cells = {}
        for cell in row.findall("s:c", XLSX_NS):
            value = cell.findtext("s:v", "", XLSX_NS)
            if cell.get("t") == "s":
                value = strings[int(value)]
            elif cell.get("t") == "inlineStr":
                value = "".join(t.text or "" for t in cell.findall(".//s:t", XLSX_NS))
            column = cell.get("r").rstrip("0123456789")
            cells[column] = value.strip()
        if any(cells.values()):
            rows.append(cells)
    if not rows:
        raise ValueError("US pairs sheet is empty")
    header = {col: value.split(" (", 1)[0] for col, value in rows[0].items() if value}
    required = {
        "pair_id", "pair_no", "relationship", "split", "kalshi_event", "kalshi_market_ticker",
        "kalshi_market_uid", "polyus_slug", "polyus_id", "polyus_market_uid",
        "kalshi_api_url", "polyus_api_url",
    }
    if not required.issubset(header.values()):
        raise ValueError(f"Missing workbook columns: {sorted(required - set(header.values()))}")
    pairs = []
    seen = set()
    for row in rows[1:]:
        pair = {name: row.get(column) or None for column, name in header.items()}
        pair_id = pair["pair_id"]
        if any(pair[k] is None for k in required) or pair_id in seen:
            raise ValueError(f"Incomplete or duplicate workbook pair: {pair_id}")
        if pair["relationship"] not in ("identical", "complementary") or pair["split"] not in ("dev", "heldout"):
            raise ValueError(f"Invalid relationship or split for {pair_id}")
        if pair["kalshi_market_uid"] != kalshi.uid(pair["kalshi_market_ticker"]) or pair["polyus_market_uid"] != polyus.uid(pair["polyus_id"]):
            raise ValueError(f"Inconsistent market UID for {pair_id}")
        pair["pair_no"] = int(pair["pair_no"])
        pairs.append(pair)
        seen.add(pair_id)
    return pairs


def load_archive(archive_root, market_uids):
    """Index the latest exact records for these UIDs from collector catalog archives."""
    wanted = set(market_uids)
    root = Path(archive_root)
    captures = {}
    for side, platform in PLATFORMS.items():
        id_field = "ticker" if side == "kalshi" else "id"
        uids = {uid for uid in wanted if uid.startswith(f"{platform}:")}
        if not uids:
            continue
        for path in sorted((root / platform).glob("*/catalog_*.jsonl.gz")):
            with gzip.open(path, "rt", encoding="utf-8") as stream:
                for line_no, line in enumerate(stream, 1):
                    record = json.loads(line)
                    for event in record["data"]:
                        for market in event.get("markets") or []:
                            uid = f"{platform}:{market.get(id_field)}"
                            if uid not in uids or record["recv_ms"] < captures.get(uid, {}).get("recv_ms", 0):
                                continue
                            endpoint = record["endpoint"]
                            base = KALSHI_BASE if side == "kalshi" else POLYUS_BASE
                            event_data = {key: value for key, value in event.items() if key != "markets"}
                            captures[uid] = {
                                "event": event_data, "market": market, "series": {}, "recv_ms": record["recv_ms"],
                                "source": {"kind": "collector_archive", "url": base + endpoint.split(" ", 1)[1],
                                           "archive": path.relative_to(root).as_posix(), "line": line_no,
                                           "endpoint": endpoint, "sent_ms": record.get("sent_ms")},
                            }
    return captures


def _identity(pair, side, row):
    uid = pair[f"{side}_market_uid"]
    prefix, _, native_id = uid.partition(":")
    if prefix != PLATFORMS[side] or not native_id:
        raise ValueError(f"Unexpected market UID {uid}")
    if side == "kalshi":
        event = pair.get("kalshi_event") or pair.get("kalshi_event_ticker") or row.get("native_event_id")
        url = f"{KALSHI_PUBLIC}/events/{quote(event, safe='')}?with_nested_markets=true" if event else None
        return native_id, event, url
    slug = pair.get("polyus_slug") or pair.get("polymarket_market_slug") or row.get("market_slug")
    url = f"{POLYUS_BASE}/v1/market/slug/{quote(slug, safe='')}" if slug else None
    return native_id, slug, url


def _live_record(client, side, native_id, parent, url):
    response = client.get(url)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    payload = response.json()
    if side == "kalshi":
        event = payload["event"]
        if event.get("event_ticker") != parent:
            raise ValueError(f"Kalshi event did not match {parent}")
        markets = payload.get("markets") or event.get("markets") or []
        market = next((item for item in markets if item.get("ticker") == native_id), None)
    else:
        market = payload.get("market", payload)
        event = payload.get("event") or {}
        if market.get("slug") != parent or str(market.get("id")) != native_id:
            raise ValueError(f"Polymarket US response did not match {native_id}/{parent}")
    if market is None:
        return None
    return {"event": {k: v for k, v in event.items() if k != "markets"}, "market": market, "series": {},
            "source": {"kind": "venue_api", "url": url}, "fetched_at": _stamp()}


def _catalog_record(row, side):
    """Make a provenance-marked projection for a live T1 row without a raw archive."""
    if side == "kalshi":
        market_fields = {
            "ticker": "native_market_id", "event_ticker": "native_event_id", "title": "market_title",
            "yes_sub_title": "yes_title", "no_sub_title": "no_title", "market_type": "market_type",
            "rules_primary": "rules_primary", "rules_secondary": "rules_secondary", "strike_type": "strike_type",
            "floor_strike": "floor_strike", "cap_strike": "cap_strike", "custom_strike": "custom_strike",
            "early_close_condition": "early_close_condition", "can_close_early": "can_close_early",
        }
        event_fields = {"event_ticker": "native_event_id", "title": "event_title", "sub_title": "event_subtitle",
                        "settlement_sources": "settlement_sources", "series_ticker": "series_id"}
        time_fields = {"open_time": "open_time_ms", "close_time": "close_time_ms",
                       "expected_expiration_time": "expected_expiration_ms", "latest_expiration_time": "latest_expiration_ms",
                       "occurrence_datetime": "occurrence_ms"}
    else:
        market_fields = {
            "id": "native_market_id", "slug": "market_slug", "title": "market_title", "question": "market_question",
            "description": "description", "rulesDisclaimer": "rules_disclaimer", "marketType": "market_type",
            "sportsMarketType": "sports_market_type", "line": "line", "assetPriceTerms": "custom_strike",
        }
        event_fields = {"id": "native_event_id", "slug": "event_slug", "title": "event_title",
                        "subtitle": "event_subtitle", "description": "event_description", "resolutionSource": "resolution_source"}
        time_fields = {"startDate": "open_time_ms", "endDate": "close_time_ms", "gameStartTime": "game_start_ms"}
    market = {key: row.get(field) for key, field in market_fields.items() if row.get(field) is not None}
    market.update({key: _stamp(row[field]) for key, field in time_fields.items() if row.get(field) is not None})
    event = {key: row.get(field) for key, field in event_fields.items() if row.get(field) is not None}
    for payload, field in ((market, "custom_strike"), (market, "assetPriceTerms"), (event, "settlement_sources")):
        value = payload.get(field)
        if isinstance(value, str):
            payload[field] = json.loads(value)
    if side == "polyus":
        market["marketSides"] = [{"long": long, "description": row[field]}
                                 for long, field in ((True, "yes_side_label"), (False, "no_side_label")) if row.get(field)]
    return {"market": market, "event": event, "series": {}, "recv_ms": row.get("catalog_pulled_ms"),
            "source": {"kind": "collector_catalog_projection", "url": row.get("market_url")}}


def _terms_links(market, event, series, row):
    urls = {}
    seen = set()
    for parent, payload in (("market", market), ("event", event), ("series", series), ("catalog", row)):
        for key in ("contract_terms_url", "contractTermsUrl", "rulesUrl", "description", "rules_primary", "rules_secondary", "rulesDisclaimer"):
            value = payload.get(key)
            if not isinstance(value, str):
                continue
            for candidate in URLS.findall(value):
                url = candidate.rstrip(".,;:!?")
                parsed = urlsplit(url)
                if key in ("contract_terms_url", "contractTermsUrl", "rulesUrl") or "/product-terms/" in parsed.path or "/contract_terms/" in parsed.path:
                    identity = ((parsed.hostname or "").removeprefix("www."), parsed.path, parsed.query)
                    if identity not in seen:
                        urls[url] = f"{parent}.{key}"
                        seen.add(identity)
    return urls


def _published_terms(url, client):
    """Fetch and extract a PDF without following a redirect off the venue's hosts."""
    from pypdf import PdfReader
    from pypdf.errors import PyPdfError

    final = url
    for _ in range(5):
        address = urlsplit(final)
        if (address.scheme != "https" or address.hostname not in TERMS_HOSTS
                or address.username or address.password or address.port not in (None, 443)):
            raise ValueError("Linked terms URL is outside the supported venue hosts")
        with client.stream("GET", final, follow_redirects=False) as response:
            if response.is_redirect:
                final = urljoin(final, response.headers["location"])
                continue
            response.raise_for_status()
            content = bytearray()
            for chunk in response.iter_bytes():
                content.extend(chunk)
                if len(content) > 20_000_000:
                    raise ValueError("Linked terms PDF exceeds the size limit")
        if not content.startswith(b"%PDF-"):
            raise ValueError("Linked terms URL did not return a PDF")
        try:
            reader = PdfReader(io.BytesIO(content))
            pages = [(index, page.extract_text() or "") for index, page in enumerate(reader.pages, 1)]
        except PyPdfError as error:
            raise ValueError(f"Could not read linked terms PDF: {error}") from error
        if not any(text.strip() for _, text in pages):
            raise ValueError("No selectable text in linked terms PDF")
        return {"status": "retrieved", "url": url, "final_url": final,
                "fetched_at": _stamp(), "content_sha256": _sha(content), "pages": pages}
    raise ValueError("Too many redirects retrieving linked terms")


def _fetch_terms(links, client, cache):
    for url, field in links.items():
        if url not in cache:
            if client is None:
                cache[url] = {"status": "terms_missing", "url": url, "error": "Download disabled"}
            else:
                try:
                    cache[url] = _published_terms(url, client)
                except (httpx.HTTPError, ValueError, KeyError, ImportError) as error:
                    cache[url] = {"status": "terms_missing", "url": url, "error": str(error)}
        yield field, cache[url]


def _time_findings(market):
    description = market.get("description") or ""
    start_ms = iso_ms(market.get("gameStartTime"))
    match = SCHEDULED.search(description)
    if start_ms is None or match is None:
        return []
    date, time, meridiem, zone = match.groups()
    zone = zone.upper()
    tz = (ZoneInfo(TIMEZONES[zone[0]]) if len(zone) == 2 else
          timezone(timedelta(hours=OFFSETS[zone[0]] + (zone[1] == "D"))))
    fmt = "%B %d, %Y" if len(date.split()[0]) > 3 else "%b %d, %Y"
    try:
        scheduled = datetime.strptime(f"{date} {time}{meridiem}", f"{fmt} %I:%M%p").replace(tzinfo=tz)
    except ValueError:
        return []
    if int(scheduled.timestamp() * 1000) == start_ms:
        return []
    return [{"code": "scheduled_time_conflict", "document_id": "description", "quote": match.group(),
             "text_time_utc": _stamp(int(scheduled.timestamp() * 1000)),
             "structured_field": "market.gameStartTime", "structured_time_utc": _stamp(start_ms)}]


def _catalog_comparison(side, record, row):
    if not row:
        return None, []
    expected_hash = row.get("rules_hash")
    if record["source"]["kind"] == "collector_catalog_projection":
        return expected_hash, []
    event, market = record["event"], record["market"]
    not_returned = []
    if side == "polyus" and "title" not in market and row.get("market_title"):
        # GET /v1/market/slug omits the display title that the catalog's list endpoint returns.
        market, not_returned = {**market, "title": row["market_title"]}, ["market_title"]
    if side == "kalshi":
        stored_sources = row.get("settlement_sources")
        series = record["series"] or {"settlement_sources": json.loads(stored_sources)
                                      if isinstance(stored_sources, str) else stored_sources}
        current = kalshi.catalog_row(event, market, series, record.get("recv_ms"))
    else:
        if not event:
            event = {"title": row.get("event_title"), "subtitle": row.get("event_subtitle"),
                     "description": row.get("event_description"), "resolutionSource": row.get("resolution_source")}
        current = polyus.catalog_row(event, market, record.get("recv_ms"))
    actual_hash = current["rules_hash"]
    findings = [{"code": "catalog_field_not_returned", "fields": not_returned,
                 "detail": "The live response omits these fields; the catalog values were compared."}] if not_returned else []
    if not expected_hash or actual_hash == expected_hash:
        return actual_hash, findings
    differences = [field for field in kalshi.RULES_FIELDS if current.get(field) != row.get(field)]
    return actual_hash, findings + [{"code": "catalog_rules_changed", "fields": differences,
                                     "expected_catalog_rules_hash": expected_hash, "catalog_rules_hash": actual_hash}]


def _snapshot(side, uid, record, row, client, cache):
    raw = {key: record[key] for key in ("event", "market", "series")}
    event, market, series = raw["event"], raw["market"], raw["series"]
    source = record["source"]
    documents = {}
    provenance = {}

    def add(name, value, path, url=None, **details):
        text = _text(value)
        if text.strip():
            documents[name] = text
            provenance[name] = {"source_url": url or source["url"], "field": path,
                                "sha256": _sha(text.encode()), **details}

    if side == "kalshi":
        for key in ("rules_primary", "rules_secondary", "early_close_condition"):
            add(key, market.get(key), f"market.{key}")
        for name, fields in (("market", market), ("event", event), ("series", series), ("catalog", row)):
            if fields.get("settlement_sources"):
                add("settlement_sources", fields["settlement_sources"], f"{name}.settlement_sources")
                break
        core_fields = ("rules_primary", "rules_secondary")
    else:
        for key in ("description", "rulesDisclaimer"):
            add(key, market.get(key), f"market.{key}")
        add("resolutionSource", market.get("resolutionSource") or event.get("resolutionSource"),
            "market.resolutionSource" if market.get("resolutionSource") else "event.resolutionSource")
        add("eventDescription", event.get("description"), "event.description")
        core_fields = ("description",)
    if not any(field in documents for field in core_fields):
        raise ValueError("No settlement rule text in the exact venue record")

    normalized_rules = "\n".join(_normalize(documents[key]) for key in documents)
    rules_hash = _sha(normalized_rules.encode())
    found_links = _terms_links(market, event, series, row)
    terms_required = side == "kalshi" or bool(found_links) or bool(TERMS_REFERENCE.search(normalized_rules))
    terms = []
    for index, (field, term) in enumerate(_fetch_terms(found_links, client, cache), 1):
        terms.append({k: v for k, v in term.items() if k != "pages"} | {"source_field": field})
        for page, text in term.get("pages", []):
            add(f"product_terms_{index}_page_{page}", text, field, term["final_url"], page=page,
                fetched_at=term["fetched_at"], content_sha256=term["content_sha256"])
    terms_missing = terms_required and (not terms or any(term["status"] != "retrieved" for term in terms))
    if terms_missing and not terms:
        terms.append({"status": "terms_missing", "error": "No linked product terms URL in venue evidence"})

    catalog_hash, findings = _catalog_comparison(side, record, row)
    if side == "polyus":
        findings.extend(_time_findings(market))
    settlement_fields, event_fields = _settlement_fields(side, market, event, row)
    snapshot_hash = _sha(_json({
        "schema_version": 1, "market_uid": uid, "rules_hash": rules_hash,
        "documents": {key: item["sha256"] for key, item in provenance.items()}, "fields": settlement_fields,
        "event_fields": event_fields,
        "terms": [{key: term.get(key) for key in ("status", "url", "content_sha256")} for term in terms],
    }).encode())
    return {
        "schema_version": 1, "market_uid": uid, "venue": VENUES[side],
        "market_id": uid.split(":", 1)[1], "market_title": market.get("title") or market.get("question"),
        "trading_end": market.get("close_time" if side == "kalshi" else "endDate"),
        "fetched_at": record.get("fetched_at") or (_stamp(record["recv_ms"]) if record.get("recv_ms") else None),
        "source_url": source["url"], "source": source, "raw": raw, "raw_sha256": _sha(_json(raw).encode()),
        "settlement_fields": settlement_fields, "documents": documents, "document_provenance": provenance,
        "evidence_spans": _evidence_spans(documents),
        "normalized_rules": normalized_rules, "rules_hash": rules_hash, "snapshot_hash": snapshot_hash,
        "catalog_rules_hash": catalog_hash, "expected_catalog_rules_hash": row.get("rules_hash"),
        "terms": terms, "terms_missing": terms_missing, "findings": findings,
    }


def freeze_pair(pair, *, archive=None, catalogs=None, client=None, terms=None, allow_catalog_fallback=True):
    """Freeze both exact legs, reusing archived raw markets and a run-local terms cache."""
    archive = archive or {}
    catalogs = catalogs or {}
    terms = {} if terms is None else terms
    result = {"kalshi": None, "polyus": None, "errors": {}}
    for side in PLATFORMS:
        uid = pair[f"{side}_market_uid"]
        row = catalogs.get(uid, {})
        record = archive.get(uid)
        try:
            native_id, parent, url = _identity(pair, side, row)
            if record is None and client is not None and url:
                record = _live_record(client, side, native_id, parent, url)
            if record is None and allow_catalog_fallback and row:
                record = _catalog_record(row, side)
            if record is None:
                result["errors"][side] = {"code": "snapshot_missing", "detail": f"Exact market {uid} unavailable"}
                continue
            event, market = record["event"], record["market"]
            id_field = "ticker" if side == "kalshi" else "id"
            if str(market.get(id_field)) != native_id:
                raise ValueError(f"Archived market does not match {uid}")
            if side == "kalshi" and parent and (event.get("event_ticker") or market.get("event_ticker")) != parent:
                raise ValueError(f"Archived Kalshi event does not match {parent}")
            if side == "polyus" and parent and market.get("slug") != parent:
                raise ValueError(f"Archived Polymarket US slug does not match {parent}")
            if side == "kalshi" and client is not None and not _terms_links(market, event, record["series"], row):
                series_id = event.get("series_ticker")
                if series_id:
                    series_url = f"{KALSHI_PUBLIC}/series/{quote(series_id, safe='')}"
                    try:
                        response = client.get(series_url)
                        response.raise_for_status()
                        series = response.json().get("series") or {}
                        if series.get("ticker") == series_id:
                            record = {**record, "series": series}
                    except (httpx.HTTPError, ValueError):
                        pass  # An unavailable terms link is reported by _snapshot.
            result[side] = _snapshot(side, uid, record, row, client, terms)
        except httpx.HTTPError as error:
            result["errors"][side] = {"code": "request_failed", "detail": str(error)}
        except (ValueError, KeyError, TypeError) as error:
            result["errors"][side] = {"code": "invalid_market", "detail": str(error)}
    return result


def _write_json(path, data, *, replace=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            json.dump(data, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
            stream.close()
            if replace:
                os.replace(temp, path)
            else:
                try:
                    os.link(temp, path)
                except FileExistsError:
                    pass
        finally:
            temp.unlink(missing_ok=True)


def write_snapshot(output_dir, snapshot):
    """Write a content-addressed leg once and return its path relative to the run directory."""
    platform = snapshot["market_uid"].split(":", 1)[0]
    path = Path("snapshots") / f"{platform}-{snapshot['snapshot_hash']}.json"
    destination = Path(output_dir) / path
    if destination.exists():
        # The snapshot hash names the settlement evidence only. A later freeze can compare that same
        # evidence against a newer catalog, so a different comparison gets its own file.
        existing = json.loads(destination.read_text())
        compared = ("findings", "catalog_rules_hash", "expected_catalog_rules_hash")
        if all(existing.get(key) == snapshot.get(key) for key in compared):
            return path.as_posix()
        digest = _sha(_json({key: snapshot.get(key) for key in compared}).encode())[:12]
        path = path.with_name(f"{path.stem}-{digest}.json")
        destination = Path(output_dir) / path
    if not destination.exists():
        _write_json(destination, snapshot, replace=False)
    return path.as_posix()


def _catalogs(path, market_uids):
    import pyarrow.parquet as pq

    rows = {}
    for platform in PLATFORMS.values():
        file = path / f"{platform}.parquet"
        table = pq.read_table(file, filters=[("market_uid", "in", sorted(market_uids))])
        rows.update({row["market_uid"]: row for row in table.to_pylist()})
    return rows


def capture_workbook(workbook, output_dir, *, archive_root=None, catalog_dir=None, client=None):
    pairs = load_workbook(workbook)
    uids = {pair[f"{side}_market_uid"] for pair in pairs for side in PLATFORMS}
    archive = load_archive(archive_root, uids) if archive_root else {}
    catalogs = _catalogs(Path(catalog_dir), uids) if catalog_dir else {}
    terms = {}
    data = []
    for pair in pairs:
        frozen = freeze_pair(pair, archive=archive, catalogs=catalogs, client=client, terms=terms,
                             allow_catalog_fallback=False)
        errors = frozen["errors"]
        status = "frozen"
        if errors:
            status = "snapshot_error" if any(error["code"] != "snapshot_missing" for error in errors.values()) else "snapshot_missing"
        entry = {**pair, "status": status, "errors": errors}
        for side in PLATFORMS:
            snap = frozen[side]
            entry[f"{side}_snapshot"] = write_snapshot(output_dir, snap) if snap else None
            for key in ("rules_hash", "snapshot_hash", "terms_missing"):
                entry[f"{side}_{key}"] = snap[key] if snap else None
        data.append(entry)
    missing = [entry["pair_id"] for entry in data if entry["status"] == "snapshot_missing"]
    failed = [entry["pair_id"] for entry in data if entry["status"] == "snapshot_error"]
    report = {
        "schema_version": 1, "created_at": _stamp(), "workbook_sha256": _sha(Path(workbook).read_bytes()),
        "coverage": {"total_pairs": len(data), "frozen_pairs": len(data) - len(missing) - len(failed),
                     "snapshot_missing": missing, "snapshot_error": failed,
                     "pairs_with_terms_missing": sum(any(pair[f"{side}_terms_missing"] for side in PLATFORMS) for pair in data)},
        "pairs": data,
    }
    _write_json(Path(output_dir) / "manifest.json", report)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--archive-root", type=Path, help="Collector raw archive with KALSHI/ and POLYUS/ subdirectories")
    parser.add_argument("--catalog-dir", type=Path, help="Matching collector T1 directory for series links and metadata")
    parser.add_argument("--allow-live", action="store_true", help="Fetch missing exact legs and linked product terms")
    args = parser.parse_args(argv)
    options = {"archive_root": args.archive_root, "catalog_dir": args.catalog_dir}
    if args.allow_live:
        with httpx.Client(timeout=20, headers={"User-Agent": USER_AGENT}) as client:
            report = capture_workbook(args.workbook, args.output_dir, client=client, **options)
    else:
        report = capture_workbook(args.workbook, args.output_dir, **options)
    print(json.dumps(report["coverage"], indent=2))


if __name__ == "__main__":
    main()
