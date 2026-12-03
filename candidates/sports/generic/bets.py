"""Winner-only bet table with the same interface as football/bets.py and basketball/bets.py.

Kalshi encodes the full-game winner the same way in every competition checked on 2026-12-02 (Pro Football, NCAA
Football, Pro Basketball (M), College Basketball (M), Pro Hockey, EPL, ITF): series KX<LEAGUE>GAME, event
product_metadata.competition_scope == "Game", one market per team with yes_team_code set.
Polymarket US uses one grammar across sports: {sport}_team_full_game_winner. The exact string is taken from the
league config (POLYUS_WINNER_TYPE) so a look-alike (hockey_team_regulation_winner, soccer_team_full_time_winner,
which is three-way) is never mapped by accident.

Every other Kalshi scope / Polymarket US type is "recognised, not matched yet": reported, never paired.
"""

TEAM_PICK = {"winner"}
TEAM_LINE = set()
GAME_LINE = set()
YESNO = set()
PLAYER_PICK = set()
PLAYER_LINE = set()

KALSHI_WINNER_SCOPE = "Game"
WINNER = ("full_game", "winner")


class _Everything:
    """`x in KALSHI_NOT_MATCHED_YET` is True for any scope: this lane only pairs the winner market."""

    def __contains__(self, item):
        return True


KALSHI_NOT_MATCHED_YET = _Everything()
POLYUS_NOT_MATCHED_YET = _Everything()


def kind(bet):
    return "team_pick" if bet in TEAM_PICK else None


class WinnerTable:
    """The bet table for one league: Kalshi "Game" scope and the league's Polymarket US winner type."""
    TEAM_PICK, TEAM_LINE, GAME_LINE, YESNO, PLAYER_PICK, PLAYER_LINE = TEAM_PICK, TEAM_LINE, GAME_LINE, YESNO, PLAYER_PICK, PLAYER_LINE
    KALSHI_NOT_MATCHED_YET, POLYUS_NOT_MATCHED_YET = KALSHI_NOT_MATCHED_YET, POLYUS_NOT_MATCHED_YET
    kind = staticmethod(kind)

    def __init__(self, polyus_winner_type, kalshi_scope=KALSHI_WINNER_SCOPE):
        self.polyus_winner_type = polyus_winner_type
        self.kalshi_scope = kalshi_scope

    def kalshi_bet(self, scope):
        return WINNER if scope == self.kalshi_scope else None

    def polyus_bet(self, smt, line):
        return WINNER if smt == self.polyus_winner_type else None


def for_config(cfg):
    return WinnerTable(cfg.POLYUS_WINNER_TYPE, getattr(cfg, "KALSHI_WINNER_SCOPE", KALSHI_WINNER_SCOPE))
