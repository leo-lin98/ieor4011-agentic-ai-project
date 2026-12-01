"""Settlement snapshot identity, coverage, and source behavior."""

import json
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import httpx

from verification import snapshots

EVENT = "KXNCAAMBGAME-26DEC01TEXLOU"
TEXAS = f"{EVENT}-TEX"
PAIR = {"pair_id": "US50-50", "kalshi_market_uid": f"KALSHI:{TEXAS}", "kalshi_event": EVENT,
        "polyus_market_uid": "POLYUS:2626633", "polyus_slug": "aec-cbb-tx-lou-2026-12-01"}
POLYUS_TERMS = "https://www.polymarketexchange.com/files/product-terms/AEC.pdf"


def archive():
    market = {
        "id": 2626633, "slug": PAIR["polyus_slug"], "gameStartTime": "2026-12-02T01:30:00Z",
        "description": "Winner of the game scheduled for December 1, 2026 at 9:00PM ET. Overtime is included.",
        "marketSides": [{"long": True, "description": "Texas", "price": "0.45", "team": {"name": "Texas"}}],
        "contractTermsUrl": POLYUS_TERMS,
    }
    return {
        "POLYUS:2626633": {"event": {"id": 279673}, "market": market, "series": {}, "recv_ms": 1795761788114,
                           "source": {"kind": "collector_archive", "url": "https://gateway.polymarket.us/v1/events"}},
    }


class SnapshotTests(unittest.TestCase):
    def test_missing_exact_kalshi_leg_does_not_select_sibling(self):
        observed = []

        def stub(request):
            observed.append((request.url.path, dict(request.url.params)))
            return httpx.Response(200, json={"event": {"event_ticker": EVENT}, "markets": [
                {"ticker": f"{EVENT}-LOU", "rules_primary": "Louisville must win."},
            ]})

        with httpx.Client(transport=httpx.MockTransport(stub)) as client:
            result = snapshots.freeze_pair(PAIR, archive=archive(), client=client, terms={
                POLYUS_TERMS: {"url": POLYUS_TERMS, "status": "terms_missing"},
            })
        self.assertEqual(observed, [(f"/trade-api/v2/events/{EVENT}", {"with_nested_markets": "true"})])
        self.assertIsNone(result["kalshi"])
        self.assertEqual(result["errors"]["kalshi"]["code"], "snapshot_missing")
        self.assertEqual(result["polyus"]["market_uid"], "POLYUS:2626633")

    def test_only_missing_kalshi_leg_fetched_and_terms_attached(self):
        kalshi_terms = "https://assets.kalshi.com/contract_terms/BASKETBALLGAMEWIN.pdf"
        requested = []

        def stub(request):
            requested.append(request.url.path)
            if request.url.path.endswith(f"/events/{EVENT}"):
                return httpx.Response(200, json={"event": {"event_ticker": EVENT, "series_ticker": "KXNCAAMBGAME"},
                    "markets": [{"ticker": TEXAS, "rules_primary": "Texas must win."}]})
            if request.url.path.endswith("/series/KXNCAAMBGAME"):
                return httpx.Response(200, json={"series": {"ticker": "KXNCAAMBGAME", "contract_terms_url": kalshi_terms}})
            raise AssertionError(f"Unexpected market request: {request.url}")

        def term(url, client):
            return {"url": url, "status": "retrieved", "final_url": url, "pages": [(1, "Overtime counts.")],
                    "content_sha256": "document-hash", "fetched_at": "2026-11-29T12:00:00Z"}

        terms = {}
        with (httpx.Client(transport=httpx.MockTransport(stub)) as client,
              patch.object(snapshots, "_published_terms", side_effect=term) as fetch):
            result = snapshots.freeze_pair(PAIR, archive=archive(), client=client, terms=terms)
            snapshots.freeze_pair(PAIR, archive=archive(), client=client, terms=terms)
        self.assertEqual(requested[:2], [f"/trade-api/v2/events/{EVENT}", "/trade-api/v2/series/KXNCAAMBGAME"])
        self.assertEqual(fetch.call_count, 2)
        self.assertEqual(result["errors"], {})
        self.assertEqual(result["kalshi"]["raw"]["market"]["ticker"], TEXAS)
        self.assertEqual(result["kalshi"]["documents"]["product_terms_1_page_1"], "Overtime counts.")
        self.assertFalse(result["polyus"]["terms_missing"])
        self.assertEqual(result["polyus"]["findings"][0]["code"], "scheduled_time_conflict")

    def test_identity_uses_rule_evidence_but_ignores_price_changes(self):
        evidence = archive()
        original = snapshots.freeze_pair(PAIR, archive=evidence)["polyus"]
        changed_record = deepcopy(evidence)
        changed_record["POLYUS:2626633"]["market"]["marketSides"][0]["price"] = "0.61"
        changed = snapshots.freeze_pair(PAIR, archive=changed_record)["polyus"]
        self.assertNotEqual(original["raw_sha256"], changed["raw_sha256"])
        self.assertEqual(original["snapshot_hash"], changed["snapshot_hash"])
        self.assertEqual(original["rules_hash"], changed["rules_hash"])
        for span in original["evidence_spans"].values():
            self.assertEqual(original["documents"][span["document_id"]][span["start"]:span["end"]], span["quote"])
        with TemporaryDirectory() as output:
            path = snapshots.write_snapshot(output, original)
            self.assertEqual(path, snapshots.write_snapshot(output, changed))
            self.assertEqual(json.loads((Path(output) / path).read_text())["raw_sha256"], original["raw_sha256"])

        changed_record["POLYUS:2626633"]["market"]["marketSides"][0]["long"] = False
        changed_side = snapshots.freeze_pair(PAIR, archive=changed_record)["polyus"]
        self.assertNotEqual(original["snapshot_hash"], changed_side["snapshot_hash"])
        self.assertEqual(original["rules_hash"], changed_side["rules_hash"])

    def test_terms_redirect_does_not_leave_official_hosts(self):
        observed = []

        def stub(request):
            observed.append(request.url.host)
            return httpx.Response(302, headers={"Location": "https://example.net/rules.pdf"})

        with httpx.Client(transport=httpx.MockTransport(stub), follow_redirects=True) as client:
            with self.assertRaisesRegex(ValueError, "outside the supported venue hosts"):
                snapshots._published_terms(POLYUS_TERMS, client)
        self.assertEqual(observed, ["www.polymarketexchange.com"])


if __name__ == "__main__":
    unittest.main()


class CatalogComparisonTests(unittest.TestCase):
    def test_title_missing_from_single_market_endpoint_is_not_a_rule_change(self):
        from collector import polyus

        event = {"id": 7, "slug": "atl-mia", "title": "ATL Hawks vs. MIA Heat"}
        market = {"id": 70, "slug": "atl-mia-win", "title": "Atlanta Hawks vs Miami Heat",
                  "question": "Who will win?", "description": "Settles to the winner."}
        row = polyus.catalog_row(event, market, 0)
        live = {k: v for k, v in market.items() if k != "title"}
        record = {"event": event, "market": live, "source": {"kind": "venue_api"}}
        digest, findings = snapshots._catalog_comparison("polyus", record, row)
        self.assertEqual(digest, row["rules_hash"])
        self.assertEqual([f["code"] for f in findings], ["catalog_field_not_returned"])
        changed = {**record, "market": {**live, "description": "Settles to the loser."}}
        _, findings = snapshots._catalog_comparison("polyus", changed, row)
        self.assertIn("catalog_rules_changed", [f["code"] for f in findings])
        retitled = {**record, "market": {**market, "title": "Renamed"}}
        _, findings = snapshots._catalog_comparison("polyus", retitled, row)
        self.assertEqual(findings[-1]["fields"], ["market_title"])

    def test_new_catalog_comparison_of_same_evidence_gets_its_own_file(self):
        leg = {"market_uid": "POLYUS:70", "snapshot_hash": "abc", "findings": [{"code": "catalog_rules_changed"}],
               "catalog_rules_hash": "old", "expected_catalog_rules_hash": "new"}
        with TemporaryDirectory() as directory:
            first = snapshots.write_snapshot(directory, leg)
            self.assertEqual(snapshots.write_snapshot(directory, dict(leg)), first)
            second = snapshots.write_snapshot(directory, {**leg, "findings": [], "catalog_rules_hash": "new"})
            self.assertNotEqual(second, first)
            self.assertEqual(json.loads((Path(directory) / first).read_text())["findings"], leg["findings"])
            self.assertEqual(json.loads((Path(directory) / second).read_text())["findings"], [])
