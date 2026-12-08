"""Every sports bet type trades (DECISIONS D15): non-winner bets carry a per-trade cap into the flag note, the
engine reads it back, and the Metrics tab can split trades by bet type."""
import pandas as pd

from arb import paper
from candidates import flag as FLAG
from dashboard import metrics as M


def _pair(pid, map_key, direction="same"):
    return {"pair_id": pid, "kalshi_market_uid": f"KALSHI:{pid}", "polyus_market_uid": f"POLYUS:{pid}", "direction": direction,
            "kalshi_yes": "Boston", "polyus_yes": "Boston", "status": "auto_confirmed", "league": "NBA", "map_key": map_key,
            "match_key": "nba|2026-12-08|BOS-ATL", "template_pair_id": "0123456789abcdef", "kalshi_rules_hash": "k1", "polyus_rules_hash": "p1"}


def test_non_winner_flags_carry_a_cap_the_engine_honours(tmp_path, monkeypatch):
    root = tmp_path / "candidate_pairs" / "sports" / "basketball" / "nba"
    root.mkdir(parents=True)
    pd.DataFrame([_pair("KXNBAGAME-1-BOS", "nba_full_game_winner"), _pair("KXNBAGAME-1-SPREAD", "nba_full_game_spread", "opposite")]) \
        .to_parquet(root / "candidate_pairs.parquet")
    monkeypatch.setattr(FLAG, "DATA", tmp_path)
    monkeypatch.setattr(FLAG, "_judge_summary", lambda source, tpid: "identical")
    saved = []
    monkeypatch.setattr(FLAG.F, "load_flags", lambda: [])
    monkeypatch.setattr(FLAG.F, "save_flags", lambda rows: saved.extend(rows))
    out = FLAG.run(write=True)
    assert out["added"] == 2
    by = {f["pair_id"]: f for f in saved}
    assert paper.note_cap(by["KXNBAGAME-1-BOS"]["note"]) is None                     # winners keep the engine's caps
    assert paper.note_cap(by["KXNBAGAME-1-SPREAD"]["note"]) == FLAG.NON_WINNER_CAP    # everything else: $250 per leg per trade
    assert by["KXNBAGAME-1-SPREAD"]["note"].startswith("NBA nba_full_game_spread direction=opposite")
    # a changed cap reaches the engine: the flag is rewritten, not left "unchanged"
    first = list(saved)
    monkeypatch.setattr(FLAG.F, "load_flags", lambda: list(first))
    monkeypatch.setattr(FLAG, "NON_WINNER_CAP", 100.0)
    saved.clear()
    out = FLAG.run(write=True)
    assert out["updated"] == 1 and out["unchanged"] == 1
    assert paper.note_cap({f["pair_id"]: f for f in saved}["KXNBAGAME-1-SPREAD"]["note"]) == 100.0


def test_metrics_split_trades_by_bet_type():
    assert M._bet("NBA nba_full_game_spread direction=same key=x template=y cap=250") == "nba_full_game_spread"
    assert M._bet("NFL nfl_full_game_winner direction=same key=x template=y") == "nfl_full_game_winner"
    assert M._bet("nonsports politics direction=same") == "?"
    assert M._bet("") == "?"
    rows = M._rows([{"pair_id": "KALSHI:KXNBAGAME-1-BOS__POLYUS:x", "qty": 10, "sum_c": 97.0, "fired_ms": 1_700_000_000_000, "fee_k": 0.1, "fee_p": 0.1,
                     "locked_pnl": 0.2, "cost_total": 9.7, "note": "NBA nba_full_game_player_points direction=same key=k template=t cap=250",
                     "status": "open"}], now=1_700_000_100_000)
    assert rows[0]["bet"] == "nba_full_game_player_points" and rows[0]["league"] == "NBA"
