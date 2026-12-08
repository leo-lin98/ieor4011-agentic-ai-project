"""Generic winner-only league runner and the onboarding tool (candidates/sports/ONBOARDING_PLAN.md)."""
import json

import pandas as pd
import pytest

from candidates import common as C
from candidates import onboard as O
from candidates.sports.generic import bets as GB
from candidates.sports.generic.run import run_league

T0 = 1_796_250_000_000            # 2026-12-01 ~ 04:20 UTC
H = 3_600_000
DAY = 86_400_000
NOW = T0 - 2 * DAY                # the run happens two days before the games


def _row(**kw):
    r = {c: None for c in C.CATALOG_COLS}
    r.update(kw)
    return r


def _k_game(game_id, teams, start, event="KXNHLGAME-26DEC02XXYY"):
    """Kalshi: one 'Game' market per team, plus one total market (not a winner: must be reported, never paired)."""
    rows = []
    for code, city in teams:
        rows.append(_row(market_uid=f"KALSHI:{event}-{code}", event_uid=f"KALSHI:{event}", platform="KALSHI",
                         native_market_id=f"{event}-{code}", native_event_id=event, series_id="KXNHLGAME",
                         event_title=f"{teams[0][1]} vs {teams[1][1]}", market_title=f"{city} wins", yes_title=city, no_title=city,
                         category="Sports", tags='["Hockey"]', competition="Pro Hockey", competition_scope="Game",
                         yes_team_code=code, game_id=game_id, game_start_ms=start, close_time_ms=start + 48 * H,
                         status_canonical="open", rules_primary=f"If {city} wins the game, the market resolves to Yes.",
                         rules_secondary="Overtime and shootout count.", rules_hash=f"kh-{code}", last_seen_ms=NOW))
    rows.append(_row(market_uid=f"KALSHI:KXNHLTOTAL-{game_id}-6", event_uid=f"KALSHI:KXNHLTOTAL-{game_id}", platform="KALSHI",
                     native_market_id=f"KXNHLTOTAL-{game_id}-6", native_event_id=f"KXNHLTOTAL-{game_id}", series_id="KXNHLTOTAL",
                     market_title="Total goals above 5.5", yes_title="6+", category="Sports", tags='["Hockey"]',
                     competition="Pro Hockey", competition_scope="Point Total", strike_type="greater", floor_strike=5.5,
                     game_id=game_id, game_start_ms=start, close_time_ms=start + 48 * H, status_canonical="open",
                     rules_primary="Total goals.", rules_hash="kh-tot", last_seen_ms=NOW))
    return rows


def _p_game(slug, teams, start, winner_type="hockey_team_full_game_winner"):
    """Polymarket US: the one-market moneyline plus a total market."""
    (ca, da, na), (cb, db, nb) = teams
    ev = f"POLYUS:ev-{slug}"
    et = json.dumps([{"code": ca, "display": da, "name": na}, {"code": cb, "display": db, "name": nb}])
    base = dict(event_uid=ev, platform="POLYUS", native_event_id=f"ev-{slug}", event_slug=slug, series_id="nhl-2025",
                event_title=f"{da} {na} vs {db} {nb}", category="Sports", subcategory="HOCKEY", event_teams=et,
                game_start_ms=start, close_time_ms=start + 14 * DAY, event_end_ms=start + 6 * H, status_canonical="open",
                last_seen_ms=NOW)
    return [
        _row(market_uid=f"POLYUS:{slug}-ml", native_market_id=f"{slug}-ml", market_slug=f"{slug}-ml",
             market_title=f"{na} vs {nb}", market_question=f"Who will win in the upcoming hockey event {da} {na} vs {db} {nb}?",
             yes_side_label=na, no_side_label=nb, yes_team_code=ca, no_team_code=cb, sports_market_type=winner_type,
             description=f"This market resolves to {na} if the {na} win.", rules_disclaimer="Includes overtime and shootout.",
             rules_hash=f"ph-{slug}", **base),
        _row(market_uid=f"POLYUS:{slug}-tot", native_market_id=f"{slug}-tot", market_slug=f"{slug}-tot",
             market_title="Total", market_question=f"Will the total in {da} vs {db} be more than 5.5?",
             yes_side_label="Over", no_side_label="Under", sports_market_type="hockey_team_full_game_total", line=5.5,
             description="Total goals.", rules_hash="ph-tot", **base),
    ]


@pytest.fixture
def frames():
    k = _k_game("g1", [("PIT", "Pittsburgh"), ("STL", "St. Louis")], T0, "KXNHLGAME-26DEC02PITSTL")
    k += _k_game("g2", [("WSH", "Washington"), ("MTL", "Montreal")], T0 + 3 * H, "KXNHLGAME-26DEC02WSHMTL")
    k += _k_game("g3", [("TB", "Tampa Bay"), ("CAR", "Carolina")], T0 + 20 * DAY, "KXNHLGAME-26DEC22TBCAR")   # beyond the window
    p = _p_game("nhl-pit-stl-2026-12-02", [("pit", "PIT", "Penguins"), ("stl", "STL", "Blues")], T0)
    p += _p_game("nhl-was-mon-2026-12-02", [("was", "WAS", "Capitals"), ("mon", "MON", "Canadiens")], T0 + 3 * H)   # neither code matches Kalshi
    p += _p_game("nhl-tb-car-2026-12-22", [("tb", "TBL", "Lightning"), ("car", "CAR", "Hurricanes")], T0 + 20 * DAY)
    return pd.DataFrame(k), pd.DataFrame(p)


def test_generic_runner_pairs_winner_markets_only(frames, tmp_path):
    k, p = frames
    cfg = O.make_config("hockey", "nhl", "NHL", "Pro Hockey", "nhl", "hockey_team_full_game_winner", {},
                        approvals_path=tmp_path / "approvals.json")
    out, templates, r = run_league(cfg, write=False, frames=(k, p, NOW, NOW), approvals={}, now=NOW)
    # game 1 pairs by code; game 2 does not (Kalshi WSH / MTL vs Polymarket US was / mon, no alias); game 3 is outside the window
    assert len(out) == 2 and set(out.direction) == {"same", "opposite"}
    assert set(out.map_key) == {"nhl_full_game_winner"} and set(out.subcategory) == {"hockey/nhl"} and set(out.league) == {"NHL"}
    assert set(out.status) == {"needs_template_review"} and len(templates) == 1
    same = out[out.direction == "same"].iloc[0]
    assert same.kalshi_market_uid == "KALSHI:KXNHLGAME-26DEC02PITSTL-PIT" and same.polyus_market_uid == "POLYUS:nhl-pit-stl-2026-12-02-ml"
    assert "team=pit" in same.match_key and r["funnel"]["games"]["game_pairs"] == 1
    g = r["games"]
    assert g["recognised_not_matched_yet"]["KALSHI"] == {"Point Total": 1}
    assert g["recognised_not_matched_yet"]["POLYUS"] == {"hockey_team_full_game_total": 1}
    assert g["unknown_bet_types"] == {"KALSHI": {}, "POLYUS": {}}
    assert [u["slug"] for u in g["unpaired_polyus_games"]] == ["nhl-was-mon-2026-12-02"]

    # one alias is strong evidence, the other team follows by elimination; an approved template makes every pair auto_confirmed
    cfg2 = O.make_config("hockey", "nhl", "NHL", "Pro Hockey", "nhl", "hockey_team_full_game_winner", {"MTL": "mon"},
                         approvals_path=tmp_path / "approvals.json")
    approvals = {templates.template_pair_id.iloc[0]: {"status": "approved", "opposite_side_ok": True}}
    out2, templates2, r2 = run_league(cfg2, write=False, frames=(k, p, NOW, NOW), approvals=approvals, now=NOW)
    assert len(out2) == 4 and set(out2.status) == {"auto_confirmed"} and len(templates2) == 1
    assert r2["funnel"]["games"]["game_pairs"] == 2


def test_winner_table_maps_only_the_exact_types():
    B = GB.WinnerTable("hockey_team_full_game_winner")
    assert B.kalshi_bet("Game") == ("full_game", "winner") and B.kalshi_bet("3rd Period Winner") is None
    assert B.polyus_bet("hockey_team_full_game_winner", None) == ("full_game", "winner")
    assert B.polyus_bet("hockey_team_regulation_winner", None) is None     # three-way look-alike
    assert "anything" in B.KALSHI_NOT_MATCHED_YET and B.kind("winner") == "team_pick"


def test_discovery_and_team_resolution(frames):
    k, p = frames
    comps, prefs, table = O.discover(k, p, 90)
    assert list(comps) == ["Pro Hockey"] and comps["Pro Hockey"]["games"] == 3
    assert prefs["nhl"]["winner_types"] == {"hockey_team_full_game_winner": 3}
    assert table[0]["kalshi_competition"] == "Pro Hockey" and table[0]["polyus_prefix"] == "nhl" and table[0]["paired_games"] == 2   # games 1 and 3 match on codes; discovery has no close window

    kt, pt = O.kalshi_teams(k, "Pro Hockey"), O.polyus_teams(p, "nhl")
    assert kt["STL"] == "St. Louis" and pt["mon"] == {"display": "MON", "name": "Canadiens"}
    aliases, prov, uk, up = O.resolve_teams(kt, pt)
    assert aliases == {} and uk == {"WSH": "Washington", "MTL": "Montreal"} and sorted(up) == ["mon", "was"]
    assert sum(1 for x in prov if x["how"] == "code") == 4
    espn = [{"abbr": "MTL", "location": "Montreal", "name": "Canadiens", "display": "Montreal Canadiens"},
            {"abbr": "WSH", "location": "Washington", "name": "Capitals", "display": "Washington Capitals"},
            {"abbr": "STL", "location": "St. Louis", "name": "Blues", "display": "St. Louis Blues"}]
    aliases, prov, uk, up = O.resolve_teams(kt, pt, espn)
    assert aliases == {"WSH": "was", "MTL": "mon"} and uk == {} and up == {}
    assert {x["via"] for x in prov if x["how"] == "espn"} == {"MTL Montreal Canadiens", "WSH Washington Capitals"}


def test_llm_aliases_keeps_only_confident_known_codes():
    uk = {"MTL": "Montreal", "UTA": "Utah"}
    up = {"mon": {"display": "MON", "name": "Canadiens"}, "uta": {"display": "UTA", "name": "Mammoth"}}
    fake = lambda payload: {"aliases": [  # noqa: E731
        {"kalshi_code": "mtl", "polyus_code": "MON", "confidence": 0.95, "reason": "same franchise"},
        {"kalshi_code": "UTA", "polyus_code": "uta", "confidence": 0.5, "reason": "unsure"},
        {"kalshi_code": "XXX", "polyus_code": "uta", "confidence": 0.99, "reason": "bogus"}]}
    accepted, props = O.llm_aliases("NHL", uk, up, call=fake)
    assert accepted == {"MTL": "mon"}
    assert [x["status"] for x in props] == ["written", "low_confidence", "rejected_unknown_code"]
    assert O.llm_aliases("NHL", {}, up, call=fake) == ({}, [])


def test_cli_writes_a_league_folder_that_runs(frames, tmp_path, monkeypatch):
    k, p = frames
    monkeypatch.setattr(O.C, "load_open", lambda plat, sport: (k, NOW) if plat == "KALSHI" else (p, NOW))
    monkeypatch.setattr(O, "SPORTS", tmp_path / "sports")
    cfg, report = O.main(["hockey/nhl", "--no-espn", "--no-llm", "--window-from-catalog", "--write"])
    folder = tmp_path / "sports" / "hockey" / "nhl"
    assert {f.name for f in folder.iterdir()} >= {"config.py", "match.py", "team_aliases.json", "template_approvals.json", "ONBOARDING.md", "__init__.py"}
    assert json.loads((folder / "team_aliases.json").read_text()) == {}
    src = (folder / "config.py").read_text()
    assert 'kalshi_competition="Pro Hockey"' in src.replace("'", '"') and "hockey_team_full_game_winner" in src
    md = (folder / "ONBOARDING.md").read_text()
    assert "Still unresolved" in md and "MTL (Montreal)" in md and "model step skipped (--no-llm)" in md
    assert report["funnel"]["market_pairs"] == 2
    # an existing approvals file is kept on rewrite
    (folder / "template_approvals.json").write_text('{"abc": {"status": "approved"}}')
    O.main(["hockey/nhl", "--no-espn", "--no-llm", "--write"])
    assert json.loads((folder / "template_approvals.json").read_text()) == {"abc": {"status": "approved"}}
