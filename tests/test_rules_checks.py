"""PR 5: source resolver (ported from settlement_rules/tests/test_pairs.py), coverage,
operator wording and time math. Rule text here is written for the tests; none comes from the
held-out pairs."""
import unittest

from judge import authorities, rules_checks, tier_rules


def src(name="", url=None, role="primary", instrument=None, measure=None, stage="not_stated"):
    return {"name": name, "url": url, "role": role, "instrument": instrument, "measure": measure, "stage": stage}


def tiers(result):
    return {item["check"]: item["tier"] for item in result["findings"]}


class SourceResolverTests(unittest.TestCase):
    # Ported reference cases.
    def test_governing_league_is_the_league_not_a_mismatch(self):
        result = authorities.compare_sources([src("the Governing League")], [src("NBA")],
                                             kind="official_outcome", league="nba")
        self.assertEqual((result["relation"], result["findings"]), ("same", []))

    def test_governing_league_resolves_by_url_even_without_context(self):
        result = authorities.compare_sources([src("the Governing League", "https://www.nba.com")],
                                             [src("", "https://www.nba.com/")], kind="official_outcome")
        self.assertEqual(result["relation"], "same")

    def test_alias_station_names(self):
        result = authorities.compare_sources(
            [src("National Weather Service", instrument="KLGA")],
            [src("", "https://aviationweather.gov/api/data/metar?ids=KLGA", instrument="KLGA")], kind="measurement")
        self.assertEqual((result["relation"], result["findings"]), ("same", []))

    def test_same_authority_different_station_blocks(self):
        result = authorities.compare_sources(
            [src("The Weather Company", "https://weather.com/kalshi", instrument="KNYC")],
            [src("", "https://aviationweather.gov", instrument="KLGA")], kind="measurement")
        self.assertEqual(result["relation"], "same_authority_different_instrument")
        self.assertEqual(tiers(result)["instrument_mismatch"], "Blocking")

    def test_unknown_names_are_a_question_not_a_block(self):
        result = authorities.compare_sources([src("Foo Data Inc")], [src("Bar Analytics")],
                                             kind="measurement", event_id="EV1")
        self.assertEqual(result["relation"], "unresolved")
        self.assertEqual(tiers(result), {"source_unresolved": "Material"})
        self.assertTrue(result["findings"][0]["key"].startswith("EV1|source|"))

    def test_media_call_vs_official_result_is_material(self):
        result = authorities.compare_sources(
            [src("AP", "https://apnews.com/"), src("ESPN", "https://www.espn.com/")],
            [src("", "https://www.nfl.com/"), src("consensus of credible reporting", role="secondary")],
            kind="official_outcome", league="nfl")
        self.assertEqual(result["relation"], "different")
        self.assertEqual(tiers(result)["settlement_stage"], "Material")

    def test_two_official_reporters_is_minor(self):
        result = authorities.compare_sources([src("Federal Reserve")], [src("Bureau of Economic Analysis")],
                                             kind="official_outcome")
        self.assertEqual(tiers(result), {"reporter_mismatch": "Minor"})

    def test_relay_counts_only_with_the_same_measurement(self):
        same = authorities.compare_sources(
            [src("The Weather Company", "https://weather.com/kalshi", instrument="KMIA", measure="cli_daily_max")],
            [src("", "https://weather.gov", instrument="KMIA", measure="cli_daily_max")], kind="measurement")
        self.assertEqual(same["findings"], [])
        different = authorities.compare_sources(
            [src("The Weather Company", "https://weather.com/kalshi", instrument="KMIA", measure="cli_daily_max")],
            [src("", "https://aviationweather.gov", instrument="KMIA", measure="metar_hourly_max")],
            kind="measurement")
        self.assertEqual(tiers(different)["relay_measure"], "Material")

    # Polymarket US and Kalshi wording.
    def test_us_league_wording_resolves_with_the_event_league(self):
        kalshi = [src("The league or association governing the basketball game (the Governing League)")]
        polyus = [src("The official governing body, sanctioning organization, or league office responsible "
                      "for the game (e.g., the NBA)")]
        league = authorities.league_of("KALSHI:KXNBAGAME-26NOV29MIACLE-MIA")
        self.assertEqual(league, "nba")
        result = authorities.compare_sources(kalshi, polyus, kind="official_outcome", league=league)
        self.assertEqual((result["relation"], result["findings"]), ("same", []))
        # Without a known league the same wording is a question, not an answer.
        self.assertEqual(authorities.compare_sources(kalshi, polyus, kind="official_outcome")["relation"],
                         "unresolved")

    def test_federal_reserve_names_and_index_codes(self):
        fed = authorities.compare_sources([src("Federal Reserve System")], [src("Federal Reserve")],
                                          kind="official_outcome")
        self.assertEqual(fed["findings"], [])
        brti = authorities.compare_sources(
            [src("CF Benchmarks", instrument="CF BRTI price for BTC")],
            [src("CF Benchmarks", instrument="Bitcoin Real-Time Index (BRTI)")], kind="measurement")
        self.assertEqual(brti["findings"], [])
        ether = authorities.compare_sources(
            [src("CF Benchmarks", instrument="BRTI")], [src("CF Benchmarks", instrument="ERTI")], kind="measurement")
        self.assertEqual(tiers(ether), {"instrument_mismatch": "Blocking"})
        cpi = authorities.compare_sources(
            [src("Bureau of Labor Statistics", instrument="CPI release")],
            [src("", "https://www.bls.gov/cpi", instrument="Consumer Price Index")], kind="measurement")
        self.assertEqual(tiers(cpi), {"instrument_unknown": "Material"})  # Same authority; instrument is a question.


def fields(**values):
    documents = {"rules": "Rules text."}
    raw = {key: {"value": None, "quotes": []} for key in tier_rules.FIELD_SCHEMAS}
    for key, (value, quote) in values.items():
        documents[key] = quote
        raw[key] = {"value": value, "quotes": [{"document_id": key, "quote": quote}]}
    return tier_rules.validate_extraction(raw, documents)


class ValueKindAndProviderTests(unittest.TestCase):
    def test_evidence_standard_decides_measurement_or_official(self):
        def kinds(standard, comparison):
            return {"evidence_standard": {"value": {"kind": standard}}, "comparison": {"value": {"kind": comparison}}}
        self.assertEqual(authorities.value_kind(kinds("official", "threshold"), kinds("official", "threshold")),
                         "official_outcome")
        self.assertEqual(authorities.value_kind(kinds("data_release", "threshold"), kinds("publisher_metric", "bucket")),
                         "measurement")
        self.assertEqual(authorities.value_kind(kinds("official", "threshold"), kinds("data_release", "threshold")),
                         "unknown")

    def test_extra_primary_index_provider_is_named_not_unresolved(self):
        result = authorities.compare_sources(
            [src("CF Benchmarks", instrument="BRTI")],
            [src("CF Benchmarks", instrument="BRTI"), src("Kaiko", instrument="BTC reference rate"),
             src("Binance", role="secondary")], kind="measurement")
        self.assertEqual(tiers(result), {"extra_primary_source": "Minor"})


class CoverageTests(unittest.TestCase):
    def test_pdf_line_breaks_join_into_sentences(self):
        text = "If the game is\ncancelled, the Contract\nresolves at fair price. Next line.\n\nNew paragraph"
        self.assertEqual(list(rules_checks.passages(text)),
                         ["If the game is cancelled, the Contract resolves at fair price.", "Next line.",
                          "New paragraph"])

    def test_unquoted_payout_sentence_is_an_unread_clause(self):
        documents = {"rules": ("If the index is above 5 on Dec 1, 2026, the market resolves to Yes. "
                               "The index is published daily. "
                               "If the game is postponed, the market settles at fair price. "
                               "Other means any other candidate.")}
        extracted = fields(outcome_definition=("Index above 5", "the market resolves to Yes"))
        found = rules_checks.coverage(extracted, documents, "KALSHI:X")
        quotes = [item["evidence"]["quote"] for item in found]
        self.assertEqual(quotes, ["If the game is postponed, the market settles at fair price.",
                                  "Other means any other candidate."])
        self.assertTrue(all(item["tier"] == "Material" and item["key"].startswith("unread|") for item in found))
        # The same clause in another market's terms gets the same key, so it is asked once.
        again = rules_checks.coverage(extracted, documents, "POLYUS:Y")
        self.assertEqual([f["key"] for f in again], [f["key"] for f in found])

    def test_a_repeated_clause_is_reported_once(self):
        documents = {"rules": "Example one. \u2192 Resolves \"Yes\". Example two. \u2192 Resolves \"Yes\"."}
        self.assertEqual(len(rules_checks.coverage(fields(), documents, "K")), 1)

    def test_ordinary_lowercase_other_is_not_a_payout_word(self):
        documents = {"rules": "The index and other data are published daily."}
        self.assertEqual(rules_checks.coverage(fields(), documents, "K"), [])


class OperatorWordingTests(unittest.TestCase):
    def test_threshold_operator_must_match_quoted_wording(self):
        agree = fields(threshold=({"op": ">=", "value": "100", "unit": "USD"}, "the price is $100 or more"))
        self.assertEqual(rules_checks.operator_wording(agree, "K"), [])
        wrong = fields(threshold=({"op": ">", "value": "100", "unit": "USD"}, "the price is at least $100"))
        self.assertEqual([f["check"] for f in rules_checks.operator_wording(wrong, "K")], ["operator_wording"])
        negated = fields(threshold=({"op": "<", "value": "100", "unit": "USD"}, "the price is not less than $100"))
        self.assertEqual(len(rules_checks.operator_wording(negated, "K")), 1)
        unknown = fields(threshold=({"op": ">", "value": "100", "unit": "USD"}, "the price clears $100"))
        self.assertEqual(rules_checks.operator_wording(unknown, "K"), [])  # Nothing to check against.


class TimeMathTests(unittest.TestCase):
    def test_quoted_times_normalize_to_utc(self):
        self.assertEqual(rules_checks.instant("8:30 AM ET on December 10, 2026")["utc"], "2026-12-10T13:30:00Z")
        self.assertEqual(rules_checks.instant("July 4, 2026 at 11:59 PM ET")["utc"], "2026-07-05T03:59:00Z")
        self.assertTrue(rules_checks.instant("December 31, 2026")["date_only"])
        self.assertIsNone(rules_checks.instant("10:00 AM on December 10, 2026"))  # Clock without a zone.
        self.assertIsNone(rules_checks.instant("Dec 1, 2026 or Dec 2, 2026"))

    def test_postponement_windows_compare_as_durations(self):
        def with_fallback(trigger, deadline):
            return fields(fallbacks=([{"trigger": trigger, "payout": "fair_price", "deadline": deadline}], trigger))

        kalshi = with_fallback("The game is postponed and not played", "within 48 hours")
        same = with_fallback("The game is postponed beyond two days", "two days")
        report, found = rules_checks.time_math(kalshi, same)
        self.assertEqual(found, [])
        self.assertEqual(report["kalshi"]["fallbacks"][0]["window_seconds"], 172800)
        _, found = rules_checks.time_math(kalshi, with_fallback("The game is delayed", "7 days"))
        self.assertEqual([(f["check"], f["tier"], f["gap_seconds"]) for f in found],
                         [("postponement_window", "Minor", 432000)])


if __name__ == "__main__":
    unittest.main()
