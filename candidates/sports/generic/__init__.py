"""Generic league runner for two-team sports: full-game winner markets only (ONBOARDING_PLAN.md, 2026-12-02).

A league folder created by `python -m candidates onboard <sport>/<league>` holds a config.py and a match.py that
calls run.run_league(config). Game pairing is the football matcher (candidates/sports/football/games.py) with the
winner-only bet table in bets.py; everything else a venue lists for the game is counted in the report as
"recognised, not matched yet" so the extension worth doing next is visible.
"""
