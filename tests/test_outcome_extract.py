import unittest
from decimal import Decimal

from verification.outcome_extract import extract


def snapshot(text, venue="kalshi", **metadata):
    key = "rules_primary" if venue == "kalshi" else "description"
    return {
        "venue": venue,
        "raw": {"market": {key: text, **metadata}},
        "documents": {key: text},
        "snapshot_hash": "fixture",
    }


class OutcomeExtractionTests(unittest.TestCase):
    def test_structured_operator_disagrees_with_quote(self):
        record = snapshot("If the price is at or above $59.95, resolve YES.",
                          strike_type="greater", floor_strike="59.95")
        fields = extract(record)
        self.assertEqual(fields["operator"]["status"], "unverified")
        self.assertEqual(fields["operator"]["api_fields"], ["market.strike_type"])
        self.assertEqual(fields["strike"]["value"], "59.95")

    def test_unverified_llm_quote_does_not_clear_with_structured_field(self):
        record = snapshot("If the price is above $59.95, resolve YES.",
                          strike_type="greater", floor_strike="59.95")

        def read(*_args):
            return {"operator": {"value": ">", "quotes": [
                {"document_id": "rules_primary", "quote": "fabricated clause"},
            ]}}

        fields = extract(record, call=read)
        self.assertEqual(fields["operator"]["status"], "unverified")
        self.assertEqual(fields["strike"]["value"], "59.95")

    def test_literal_and_llm_disagreement_stays_unverified(self):
        rule = "If the price is above $59.95, resolve YES."
        record = snapshot(rule, strike_type="greater", floor_strike="59.95")

        def read(*_args):
            return {"operator": {"value": ">=", "quotes": [
                {"document_id": "rules_primary", "quote": rule},
            ]}}

        self.assertEqual(extract(record, call=read)["operator"]["status"], "unverified")

    def test_verbatim_quote_does_not_support_invented_amount_or_timezone(self):
        rule = "If the price touches the listed target by December 31, 2026 at 10:00 AM, settle YES."
        record = snapshot(rule)
        quote = {"document_id": "rules_primary", "quote": rule}

        def read(*_args):
            return {
                "strike": {"value": "15.5", "quotes": [quote]},
                "timing": {"value": {"kind": "deadline", "end": "2026-12-31T15:00:00Z"}, "quotes": [quote]},
            }

        fields = extract(record, call=read)
        self.assertEqual(fields["strike"]["status"], "unverified")
        self.assertEqual(fields["timing"]["status"], "unverified")

    def test_unit_conversion_and_nominal_slug(self):
        exact = snapshot("This settles YES if the 7-day average is above $149,999.99.",
                         venue="polymarket_us", slug="btc-hit-150k")
        fields = extract(exact)
        self.assertEqual(fields["strike"]["value"], "149999.99")
        self.assertEqual(fields["operator"]["value"], ">")
        scaled = snapshot("This settles YES if value is greater than $1 million.",
                          venue="polymarket_us", slug="value-gt1000k")
        self.assertEqual(Decimal(extract(scaled)["strike"]["value"]), Decimal(1))

    def test_bucket_precision_is_supported_by_quote(self):
        rule = "If the index is between $10.00 and $20.01, inclusive, resolve YES."
        fields = extract(snapshot(rule, strike_type="between", floor_strike=10, cap_strike="20.01"))
        self.assertEqual(fields["operator"]["value"], "between")
        self.assertEqual(fields["bucket"]["value"], {
            "low": "10", "high": "20.01", "low_inclusive": True, "high_inclusive": True,
        })
        self.assertEqual(fields["grid"]["status"], "unverified")

    def test_moment_deadline_and_ambiguous_wall_time(self):
        moment = extract(snapshot("If the government is shut down at 10:00 AM ET on Dec 12, 2026, settle YES."))
        deadline = extract(snapshot(
            "This market will settle YES if a shutdown begins at any point by Dec 12, 2026 at 11:59 PM ET.",
            venue="polymarket_us",
        ))
        ambiguous = extract(snapshot("If the government is shut down at 1:30 AM ET on Nov 1, 2026, settle YES."))
        self.assertEqual(moment["timing"]["value"]["kind"], "moment")
        self.assertEqual(moment["timing"]["value"]["end"], "2026-12-12T15:00:00Z")
        self.assertEqual(deadline["timing"]["value"]["kind"], "deadline")
        self.assertEqual(deadline["timing"]["value"]["end"], "2026-12-13T04:59:00Z")
        self.assertIsNone(ambiguous["timing"]["value"]["end"])

    def test_reversed_long_label_does_not_prove_orientation(self):
        record = snapshot("This market will settle to Yes if the federal government shuts down.",
                          venue="polymarket_us", marketSides=[
                              {"description": "Yes", "long": False},
                              {"description": "No", "long": True},
                          ])
        self.assertEqual(extract(record)["side"]["status"], "unverified")

    def test_llm_cache_is_bound_to_snapshot_identity(self):
        record = snapshot("If the price is above $10, settle YES.")
        calls = []

        def read(model, system, payload, schema):
            calls.append(model)
            return {name: {"value": None, "quotes": []} for name in schema["properties"]}

        cache = {}
        extract(record, call=read, cache=cache)
        extract(record, call=read, cache=cache)
        extract({**record, "snapshot_hash": "later"}, call=read, cache=cache)
        self.assertEqual(len(calls), 2)

    def test_reference_period_needs_quoted_support(self):
        rule = "If The Odyssey wins Best Picture at the 2027 Academy Awards, resolve Yes."
        quote = [{"document_id": "rules_primary", "quote": rule}]

        def answer(period):
            return lambda *_args: {"timing": {"quotes": quote, "value": {
                "kind": "on_trigger", "trigger_type": "award_or_selection", "reference_period": period}}}

        timing = extract(snapshot(rule), call=answer("2027"))["timing"]
        self.assertEqual(timing["status"], "stated")
        self.assertEqual(timing["value"]["reference_period"], "2027")
        for unsupported in ("2026", "2027-03", "2026/2027", "27"):
            with self.subTest(period=unsupported):
                self.assertEqual(extract(snapshot(rule), call=answer(unsupported))["timing"]["status"], "unverified")
        season = "If Jokic wins the 2026-27 NBA MVP award, resolve Yes."
        quote[0]["quote"] = season
        self.assertEqual(extract(snapshot(season), call=answer("2026/2027"))["timing"]["status"], "stated")

    def test_one_retry_recovers_only_rejected_fields(self):
        rule = "If the CPI increases by more than 0.3% in November 2026, resolve Yes."
        quote = [{"document_id": "rules_primary", "quote": "more than 0.3%"}]
        payloads = []

        def read(model, system, payload, schema):
            payloads.append(payload)
            strike = "0.003" if len(payloads) == 1 else "0.3"
            operator = ">" if len(payloads) == 1 else "<"
            return {"strike": {"value": strike, "quotes": quote}, "operator": {"value": operator, "quotes": quote}}

        cache = {}
        fields = extract(snapshot(rule), call=read, cache=cache)
        self.assertEqual(fields["strike"]["value"], "0.3")
        self.assertEqual(fields["operator"]["value"], ">")  # A valid first answer is not replaced.
        self.assertEqual(list(payloads[1]["rejected_fields"]), ["strike"])
        extract(snapshot(rule), call=read, cache=cache)
        self.assertEqual(len(payloads), 2)

    def test_failed_retry_stays_unverified(self):
        rule = "If the CPI increases by more than 0.3% in November 2026, resolve Yes."
        calls = []

        def read(*_args):
            calls.append(1)
            return {"strike": {"value": "0.003", "quotes": [{"document_id": "rules_primary", "quote": "0.3%"}]}}

        self.assertEqual(extract(snapshot(rule), call=read)["strike"]["status"], "unverified")
        self.assertEqual(len(calls), 2)

    def test_date_only_boundaries_need_one_quoted_zone(self):
        rule = "If Pete Hegseth leaves as Secretary of Defense after Issuance and before Jan 1, 2027 (ET), resolve Yes."
        quote = [{"document_id": "rules_primary", "quote": rule}]

        def answer(**timing):
            return lambda *_args: {"timing": {"quotes": quote, "value": {"kind": "deadline", **timing}}}

        before = extract(snapshot(rule), call=answer(end="2027-01-01", end_inclusive=False))["timing"]
        self.assertEqual(before["status"], "stated")
        self.assertEqual(before["value"]["end"], "2027-01-01T05:00:00Z")  # Window from the literal reading merges.
        self.assertIs(before["value"]["end_inclusive"], False)
        by_day = "This market will settle to Yes if he leaves by December 31, 2026 (ET)."
        quote[0] = {"document_id": "description", "quote": by_day}
        inclusive = extract(snapshot(by_day, "polymarket_us"), call=answer(end="2026-12-31", end_inclusive=True))
        self.assertEqual(inclusive["timing"]["value"]["end"], "2027-01-01T05:00:00Z")
        for text, end in (("If he leaves before Jan 1, 2027, resolve Yes.", "2027-01-01"),
                          ("If he leaves before Jan 1, 2027 (ET), resolve Yes.", "2027-01-02")):
            quote[0] = {"document_id": "rules_primary", "quote": text}
            with self.subTest(text=text, end=end):
                timing = extract(snapshot(text), call=answer(end=end, end_inclusive=False))["timing"]
                self.assertEqual(timing["status"], "unverified")

    def test_awards_are_not_single_games(self):
        award = snapshot("This market will settle to Yes if Grand Theft Auto VI wins Game of the Year at "
                         "The Game Awards 2026.", "polymarket_us")
        self.assertNotEqual(extract(award)["outcome_kind"]["value"], "sports_winner")
        game = snapshot("If Miami wins the Miami vs Cleveland Pro Basketball game originally scheduled "
                        "for Nov 29, 2026, then the market resolves to Yes.")
        self.assertEqual(extract(game)["outcome_kind"]["value"], "sports_winner")

    def test_sports_time_conflict_keeps_only_a_shared_game_date(self):
        text = ("This market will settle to the winner of the MIA Heat vs CLE Cavaliers professional "
                "basketball game scheduled for November 29, 2026 at 6:00PM ET.")
        same_day = extract(snapshot(text, "polymarket_us", gameStartTime="2026-11-29T20:30:00Z"))["timing"]
        self.assertEqual(same_day["status"], "stated")
        self.assertEqual(same_day["value"]["event_date"], "2026-11-29")
        self.assertIn("market.gameStartTime", same_day["api_fields"])
        self.assertIn("disagrees", same_day["reason"])
        # 02:00Z on Nov 30 is 9:00 PM ET on Nov 29, so it is the same ET date.
        late = extract(snapshot(text, "polymarket_us", gameStartTime="2026-11-30T02:00:00Z"))["timing"]
        self.assertEqual(late["status"], "stated")
        next_day = extract(snapshot(text, "polymarket_us", gameStartTime="2026-11-30T20:30:00Z"))["timing"]
        self.assertEqual(next_day["status"], "unverified")

    def test_quote_check_ignores_line_wraps_and_curly_quotes_only(self):
        from judge.extraction import validate_quotes

        documents = {"terms": "the team with the higher score or \nsuperior metric, the “official” result"}
        validate_quotes([{"document_id": "terms", "quote": "higher score or superior metric"}], documents, "t")
        validate_quotes([{"document_id": "terms", "quote": 'the "official" result'}], documents, "t")
        for invented in ("higher score and superior metric", "higher score or superior metrics, the"):
            with self.assertRaises(ValueError):
                validate_quotes([{"document_id": "terms", "quote": invented}], documents, "t")


class OperatorWordingTests(unittest.TestCase):
    def test_wording_before_and_after_the_number(self):
        cases = {
            "If the price is $100 or more, resolve Yes.": (">=", "100"),
            "If the price is $100 or above, resolve Yes.": (">=", "100"),
            "If the CPI rises 0.3% or higher, resolve Yes.": (">=", "0.3"),
            "If unemployment is 4.5% or lower, resolve Yes.": ("<=", "4.5"),
            "If 3 or fewer storms form, resolve Yes.": ("<=", "3"),
            "If the price is not less than $100, resolve Yes.": (">=", "100"),
            "If the price is not more than $100, resolve Yes.": ("<=", "100"),
            "If the price is in excess of $100, resolve Yes.": (">", "100"),
            "If the price is no less than $100, resolve Yes.": (">=", "100"),
            "If the price is at least $100 or more, resolve Yes.": (">=", "100"),
            "If the price is above $59.95, resolve Yes.": (">", "59.95"),
        }
        for rule, (op, strike) in cases.items():
            with self.subTest(rule=rule):
                fields = extract(snapshot(rule))
                self.assertEqual((fields["operator"]["value"], fields["strike"]["value"]), (op, strike))

    def test_unlisted_negation_or_contradiction_is_never_guessed(self):
        for rule in ("If the price is not under $100, resolve Yes.",
                     "If the price doesn't exceed $100, resolve Yes.",
                     "If the price is above $100 or less, resolve Yes."):
            with self.subTest(rule=rule):
                self.assertEqual(extract(snapshot(rule))["operator"]["status"], "unverified")

    def test_judge_literal_check_uses_the_same_wording(self):
        from judge.extraction import _threshold

        self.assertEqual(_threshold("$100 or more"), (">=", Decimal("100"), "$"))
        self.assertEqual(_threshold("not less than 4.1%"), (">=", Decimal("4.1"), "%"))
        self.assertEqual(_threshold("above 4.1%"), (">", Decimal("4.1"), "%"))
        self.assertIsNone(_threshold("above 4.1% or less"))
        self.assertIsNone(_threshold("4.1%"))
