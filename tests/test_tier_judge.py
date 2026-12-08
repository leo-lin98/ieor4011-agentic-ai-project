"""Regression coverage for tier floors, exact excerpts, and human scoring."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from judge import tier, tier_rules

from tests import review_helpers


def record(**fields):
    # A named, resolvable source by default, so each test checks only the fields it is about.
    fields = {"source_entity": "Federal Reserve", **fields}
    documents = {key: f"Written rule for {key}." for key in fields}
    raw = {
        key: {"value": fields.get(key), "quotes": (
            [{"document_id": key, "quote": documents[key]}] if key in fields else []
        )}
        for key in tier_rules.FIELD_SCHEMAS
    }
    return documents, raw


def extraction(**fields):
    documents, raw = record(**fields)
    return tier_rules.validate_extraction(raw, documents)


def cite_spans(raw, payload):
    by_document = {span["document_id"]: identifier for identifier, span in payload["evidence_spans"].items()}
    return {key: {"value": field["value"],
                  "span_ids": [by_document[quote["document_id"]] for quote in field["quotes"]]}
            for key, field in raw.items()}


class TierJudgeTests(unittest.TestCase):
    def test_selected_span_recovers_verbatim_punctuation(self):
        documents = {"rule": "First clause. If above $59,999.99, it resolves YES.\nNo rounding."}
        spans = tier_rules.evidence_spans(documents)
        quote = tier_rules._resolve_spans({"span_ids": ["s2"]}, spans)["quotes"]
        self.assertEqual(quote, [{"document_id": "rule", "quote": "If above $59,999.99, it resolves YES."}])
        with self.assertRaisesRegex(ValueError, "valid evidence span IDs"):
            tier_rules._resolve_spans({"span_ids": ["invented"]}, spans)

    def test_station_alias_and_explicit_time_comparison(self):
        nws = {"source_entity": "National Weather Service", "comparison": {"kind": "threshold"}}
        left = extraction(source_instrument="CLINYC", observation={
            "kind": "point_in_time", "time_utc": "2026-11-27T17:00:00-05:00",
        }, **nws)
        right = extraction(source_instrument="Central Park", observation={
            "kind": "point_in_time", "time_utc": "2026-11-27T22:00:00Z",
        }, **nws)
        self.assertEqual(tier_rules.compare(left, right), [])
        right["source_instrument"]["value"] = "KLGA"
        right["observation"]["value"]["time_utc"] = "2026-11-27T17:00:00Z"
        findings = tier_rules.compare(left, right)
        self.assertEqual({item["check"]: item["tier"] for item in findings},
                         {"instrument_mismatch": "Blocking", "observation": "Blocking"})

    def test_deadlines_within_one_minute_match(self):
        left = extraction(deadline_utc="2026-12-01T04:59:00Z")
        self.assertEqual(tier_rules.compare(left, extraction(deadline_utc="2026-12-01T05:00:00Z")), [])
        found = tier_rules.compare(left, extraction(deadline_utc="2026-12-01T05:00:01Z"))
        self.assertEqual([(f["check"], f["tier"]) for f in found], [("deadline_utc", "Minor")])

    def test_threshold_operator_and_complement_are_handled(self):
        left = extraction(threshold={"op": ">", "value": "3.5000", "unit": "$"})
        right = extraction(threshold={"op": ">=", "value": "3.50", "unit": "USD"})
        self.assertEqual(tier_rules.compare(left, right)[0]["tier"], "Blocking")
        right["threshold"]["value"]["op"] = "<="
        self.assertEqual(tier_rules.compare(left, right, "opposite"), [])

    def test_shared_half_tie_stays_equivalent_and_different_fallback_is_minor(self):
        half = [{"trigger": "tie", "payout": "half"}]
        left = extraction(fallbacks=half)
        right = extraction(fallbacks=half)
        self.assertEqual(tier_rules.compare(left, right), [])
        right = extraction(fallbacks=[{"trigger": "tie", "payout": "fair_price"}])
        self.assertEqual(tier_rules.compare(left, right)[0]["tier"], "Minor")

    def test_bucket_aggregation_and_snapshot_checks(self):
        left = extraction(
            observation={"kind": "snapshot", "time_utc": "2026-11-27T17:00:00Z"},
            aggregation="trimmed_mean",
            bucket={"low": "60", "high": "70", "unit": "USD", "low_inclusive": True, "high_inclusive": False},
        )
        right = extraction(
            observation={"kind": "snapshot", "time_utc": "2026-11-27T18:00:00Z"},
            aggregation="any_high",
            bucket={"low": "60", "high": "80", "unit": "USD", "low_inclusive": True, "high_inclusive": False},
        )
        self.assertEqual({item["check"]: item["tier"] for item in tier_rules.compare(left, right)},
                         {"aggregation": "Material", "observation": "Material", "bucket": "Blocking"})

    def test_template_review_is_cached_and_the_judge_cannot_downgrade(self):
        left = {"side": "Yes", "market_id": "KALSHI:BTC", "market_title": "First contract",
                "documents": {"rules": "Settles on the CF Benchmarks index."}}
        right = {"side": "Yes", "market_id": "POLYUS:1", "market_title": "Second contract",
                 "documents": {"rules": "Settles on the Binance price."}}
        calls = []

        def call(model, system, payload, schema):
            calls.append(system)
            return review_helpers.answer(
                payload, tiers={"same": "Minor"},
                kalshi_fields=review_helpers.fields(payload, "kalshi", source_entity="CF Benchmarks",
                                                    comparison={"kind": "threshold"}),
                polymarket_fields=review_helpers.fields(payload, "polymarket", source_entity="Binance",
                                                        comparison={"kind": "threshold"}))

        with tempfile.TemporaryDirectory() as temp:
            options = {"direction": "same", "model": "mock", "cache": Path(temp) / "cache.sqlite3", "call": call}
            first = tier_rules.judge_pair(left, right, **options)
            second = tier_rules.judge_pair(left, right, **options)
        self.assertEqual(len(calls), 1)  # One combined call; the second review is a cache hit.
        self.assertEqual((first["tier"], second["tier"]), ("Blocking", "Blocking"))  # Different index providers.
        self.assertTrue(first["needs_human"])

    def test_semantic_can_raise_tier_with_quoted_payouts(self):
        documents = {"rules": "The award winner is announced by the Academy."}
        left = {"side": "Yes", "market_id": "KALSHI:A", "documents": documents}
        right = {"side": "Yes", "market_id": "POLYUS:A", "documents": documents}

        def call(model, system, payload, schema):
            return review_helpers.answer(payload, tiers={"same": "Material"},
                                         divergences=[review_helpers.divergence(payload)])

        with tempfile.TemporaryDirectory() as temp:
            result = tier_rules.judge_pair(left, right, direction="same", model="mock",
                                           cache=Path(temp) / "cache.sqlite3", call=call)
        self.assertEqual(result["code_tier"], "Equivalent")
        self.assertEqual(result["tier"], "Material")  # rare_probability is a TODO, so the policy holds it.
        divergence = result["judge_runs"][0]["divergences"][0]
        self.assertEqual((divergence["worst_case_loss_per_dollar"], divergence["tier"]), ("1", "Material"))

    def test_scores_human_tiers_and_counts_missing_positive(self):
        report = tier.score_rows(
            {"1": "Material", "2": "Blocking", "3": "Minor", "4": "Blocking"},
            [{"pair_id": "1", "tier": "Minor", "findings": [{"check": "tie_rule"}]},
             {"pair_id": "2", "tier": "Material"}, {"pair_id": "3", "tier": "Equivalent"}],
        )
        self.assertEqual(report["confusion_matrix"]["Material"]["Minor"], 1)
        self.assertEqual(report["material_or_blocking_recall"], 1 / 3)
        self.assertEqual(report["unscored_material_or_blocking"], 1)
        self.assertEqual(report["misses"][0]["checks_triggered"], ["tie_rule"])
        self.assertEqual(tier.score_rows({}, [])["status"], "no_human_labels")

    def test_snapshot_missing_is_reported_outside_evaluation_denominator(self):
        report = tier.score_rows({"seen": "Material", "missing": "Blocking"}, [
            {"pair_id": "seen", "tier": "Material"},
            {"pair_id": "missing", "status": "snapshot_missing"},
        ])
        self.assertEqual(report["snapshot_missing_pair_ids"], ["missing"])
        self.assertEqual(report["material_or_blocking_scored"], 1)
        self.assertEqual(report["material_or_blocking_recall"], 1.0)

    def test_stale_outcome_is_reverified_before_rule_review_and_floors_eligibility(self):
        pair = {
            "pair_id": "pair", "relationship": "identical", "kalshi_market_uid": "KALSHI:A",
            "polyus_market_uid": "POLYUS:B", "outcome_verification": {"passed": True},
        }
        documents, extracted = record()
        snapshots = {key: {
            "venue": venue, "market_uid": pair[f"{key}_market_uid"], "market_title": key,
            "documents": documents, "raw": {"market": {}}, "source_url": "https://example.test",
            "rules_hash": key, "snapshot_hash": f"{key}-current", "findings": [],
        } for key, venue in (("kalshi", "kalshi"), ("polyus", "polymarket_us"))}

        def model_call(client, model, system, payload, schema):
            self.assertEqual(system, tier_rules.REVIEW_SYSTEM)
            self.assertEqual(payload["examples"][0]["outcome_verification"], verification)
            return review_helpers.answer(payload), None, None

        for passed, check_status, extra_findings, expected_tier, expected_eligibility in (
            (True, "pass", [], "Equivalent", "eligible"),
            (False, "fail", [], "Blocking", "excluded"),
            (None, "unverified", [], "Material", "hold"),
            (True, "pass", [{"code": "scheduled_time_conflict"}], "Material", "hold"),
        ):
            with self.subTest(passed=passed, extra_findings=extra_findings), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                args = SimpleNamespace(pairs=root / "pairs.json", output=root / "reviews.json", limit=None,
                                       cache=root / "rules.sqlite3", catalog_dir=root, snapshot_output=root,
                                       snapshot_archive=None, fetch_only=False, code_only=False, model="mock")
                args.pairs.write_text(json.dumps([pair]))
                verification = {"passed": passed, "checks": [{"status": check_status, "check": "operator"}]}
                frozen = {**snapshots, "polyus": {**snapshots["polyus"], "findings": extra_findings}, "errors": {}}
                with (patch("verification.snapshots.freeze_pair", return_value=frozen),
                      patch("verification.snapshots.write_snapshot", return_value="snapshot.json"),
                      patch("verification.outcome.is_current", side_effect=lambda result, *_: result is verification),
                      patch("verification.outcome.verify_pair", return_value=verification) as verify,
                      patch.object(tier.core, "openai_client", return_value=None),
                      patch.object(tier.core, "call_model", side_effect=model_call)):
                    tier.run(args)
                # The regex reading first; the model reading only when that does not pass.
                self.assertEqual([c.kwargs["call"] is None for c in verify.call_args_list],
                                 [True] if passed is True else [True, False])
                result, = json.loads(args.output.read_text())
                self.assertEqual(result["tier"], expected_tier)
                self.assertEqual(result["eligibility"], expected_eligibility)
                self.assertEqual(result["outcome_verification"], verification)
    def test_international_polymarket_is_rejected_without_a_request(self):
        kalshi = {"event": {"markets": [{"ticker": "K-1", "rules_primary": "Rules."}]}}
        requests = []

        def get(url):
            requests.append(url)
            return kalshi
        pair = {"kalshi_ticker": "K-1", "kalshi_event_ticker": "K", "polymarket_market_slug": "match",
                "polymarket_venue": "polymarket_international", "polymarket_event_slug": "match"}
        with self.assertRaises(ValueError):
            tier.fetch_pair(pair, get)
        self.assertFalse(any("gamma-api" in url for url in requests))


class ExtractionSchemaTests(unittest.TestCase):
    RULES = ("Settles to the official CPI released by the Bureau of Labor Statistics at https://www.bls.gov/cpi. "
             "The value is observed at 8:30 AM ET on December 10, 2026. "
             "If the release is delayed past December 31, 2026, the market resolves at fair price.")

    def raw(self, **values):
        documents = {"rules": self.RULES}
        quote = [{"document_id": "rules", "quote": self.RULES}]
        raw = {key: {"value": None, "quotes": []} for key in tier_rules.FIELD_SCHEMAS}
        for key, value in values.items():
            raw[key] = {"value": value, "quotes": quote}
        return raw, documents

    def test_a2_fields_validate_and_report_status(self):
        source = {"name": "Bureau of Labor Statistics", "url": "https://www.bls.gov/cpi", "role": "primary",
                  "instrument": "CPI release", "measure": None, "stage": "official"}
        raw, documents = self.raw(
            sources=[source],
            timing={"kind": "moment", "start": None, "end": "8:30 AM ET on December 10, 2026", "timezone": "ET"},
            comparison={"kind": "threshold"}, evidence_standard={"kind": "data_release"},
            structure={"kind": "single", "legs": []},
            fallbacks=[{"trigger": "release delayed", "payout": "fair_price", "deadline": "December 31, 2026"}],
        )
        fields = tier_rules.validate_extraction(raw, documents)
        self.assertEqual(fields["sources"]["status"], "stated")
        self.assertEqual(fields["tie_rule"]["status"], "not_stated")
        self.assertEqual(tier_rules.validate_extraction(fields, documents), fields)  # Cached records revalidate.

    def test_paraphrased_time_is_dropped_not_kept(self):
        raw, documents = self.raw(timing={"kind": "moment", "start": None, "end": "Dec 10 at 8:30", "timezone": "ET"})
        timing = tier_rules.validate_extraction(raw, documents)["timing"]["value"]
        self.assertEqual((timing["kind"], timing["end"], timing["timezone"]), ("moment", None, "ET"))
        self.assertEqual(timing["unsupported"], [{"field": "end", "value": "Dec 10 at 8:30"}])

    def test_a2_fields_reject_invented_or_malformed_values(self):
        source = {"name": "BLS", "url": "https://example.com/cpi", "role": "primary",
                  "instrument": None, "measure": None, "stage": "official"}
        cases = {
            "url not printed": {"sources": [source]},
            "one-leg combo": {"structure": {"kind": "combo", "legs": ["CPI above 3%"]}},
            "unknown stage": {"sources": [{**source, "url": None, "stage": "preliminary"}]},
            "unknown standard": {"evidence_standard": {"kind": "rumor"}},
        }
        for name, values in cases.items():
            with self.subTest(name), self.assertRaises(ValueError):
                tier_rules.validate_extraction(*self.raw(**values))


class ExtractionRunTests(unittest.TestCase):
    def market(self, text="Settles Yes if the Fed cuts rates in December 2026."):
        return {"side": "Yes", "market_id": "KALSHI:FED", "market_title": "Fed cut", "documents": {"rules": text}}

    @staticmethod
    def answer(payload, **values):
        span = next(iter(payload["evidence_spans"]))
        raw = {key: {"value": None, "span_ids": []} for key in tier_rules.FIELD_SCHEMAS}
        for key, value in values.items():
            raw[key] = {"value": value, "span_ids": [span]}
        return raw

    def test_slots_are_keyed_separately_and_record_reproducibility(self):
        calls = []

        def call(model, system, payload, schema):
            calls.append(model)
            return self.answer(payload, outcome_definition="A December cut")

        with tempfile.TemporaryDirectory() as temp:
            cache = Path(temp) / "cache.sqlite3"
            first = tier_rules.cached_extraction(self.market(), cache, "model-a", call, slot=1)
            second = tier_rules.cached_extraction(self.market(), cache, "model-b", call, slot=2)
            tier_rules.cached_extraction(self.market(), cache, "model-a", call, slot=1)
            tier_rules.cached_extraction(self.market("Settles Yes if the Fed hikes."), cache, "model-a", call, slot=1)
        self.assertEqual(calls, ["model-a", "model-b", "model-a"])  # A changed document misses the cache.
        self.assertEqual((first["slot"], second["slot"], second["model"]), (1, 2, "model-b"))
        self.assertEqual(set(first["document_sha256"]), {"rules"})
        self.assertIsNone(first["model_settings"]["temperature"])
        self.assertFalse(first["retried"])

    def test_one_retry_then_extraction_error(self):
        replies = []

        def call(model, system, payload, schema):
            replies.append(payload.get("rejected_reason"))
            if len(replies) == 1:
                return {"outcome_definition": {"value": "x", "span_ids": ["invented"]}}
            return self.answer(payload, outcome_definition="A December cut")

        with tempfile.TemporaryDirectory() as temp:
            record = tier_rules.cached_extraction(self.market(), Path(temp) / "c.sqlite3", "m", call)
        self.assertTrue(record["retried"])
        self.assertIsNone(replies[0])
        self.assertTrue(replies[1])
        with tempfile.TemporaryDirectory() as temp, self.assertRaisesRegex(ValueError, "extraction_error"):
            tier_rules.cached_extraction(self.market(), Path(temp) / "c.sqlite3", "m",
                                         lambda *_: {"outcome_definition": {"value": "x", "span_ids": []}})

    def test_disagreement_ignores_wording_but_flags_structure_and_presence(self):
        def fields(**values):
            raw = {key: {"value": None, "quotes": []} for key in tier_rules.FIELD_SCHEMAS}
            documents = {"rules": "Rules text."}
            for key, value in values.items():
                raw[key] = {"value": value, "quotes": [{"document_id": "rules", "quote": "Rules text."}]}
            return tier_rules.validate_extraction(raw, documents)

        same = tier_rules.extraction_disagreements(
            fields(outcome_definition="A cut in December", source_entity="The Governing League (NBA)",
                   tie_rule="Ties pay $0.50.", comparison={"kind": "binary_event"}),
            fields(outcome_definition="December rate cut", source_entity="The league governing the game",
                   tie_rule="Each side receives $0.50 on a tie."))
        self.assertEqual(same, [])  # Wording, and a category only one reading states, are not disagreements.
        found = tier_rules.extraction_disagreements(
            fields(evidence_standard={"kind": "official"}, comparison={"kind": "binary_event"}, tie_rule="none"),
            fields(evidence_standard={"kind": "credible_reporting"}, comparison={"kind": "vs_entity"}),
            market_id="KALSHI:FED")
        self.assertEqual({f["field"]: f["tier"] for f in found},
                         {"evidence_standard": "Material", "tie_rule": "Material"})
        self.assertIn("KALSHI:FED|extraction|evidence_standard", [f["key"] for f in found])

    def test_a_flagged_review_gets_a_second_reading_and_compares_it(self):
        def reading(kind):
            def build(payload):
                timing = {"kind": kind, "start": None, "end": None, "timezone": None}
                return review_helpers.answer(
                    payload, divergences=[review_helpers.divergence(payload, cls="edge")],
                    kalshi_fields=review_helpers.fields(payload, "kalshi", source_entity="Federal Reserve", timing=timing),
                    polymarket_fields=review_helpers.fields(payload, "polymarket", source_entity="Federal Reserve"))
            return build

        readings = iter([reading("on_trigger"), reading("moment")])

        def call(model, system, payload, schema):
            return next(readings)(payload)

        with tempfile.TemporaryDirectory() as temp:
            result = tier_rules.judge_pair(self.market(), {**self.market("Resolves Yes on a December cut."),
                                                           "market_id": "POLYUS:1"},
                                           direction="same", model="m", cache=Path(temp) / "c.sqlite3", call=call)
        self.assertTrue(result["extraction_runs"]["second_opinion"])
        self.assertIn("KALSHI:FED|extraction|timing",
                      [f.get("key") for f in result["findings"] if f["check"] == "extraction_disagreement"])
