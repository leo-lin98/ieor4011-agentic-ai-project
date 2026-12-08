# Gameplan: one onboarding tool, every binary-winner sports league

Status: built 2026-12-02 (`candidates/onboard.py`, `candidates/sports/generic/`), recorded as DECISIONS.md D12.
Leagues onboarded so far: `hockey/nhl`, `basketball/cbb`, `basketball/wcbb`; `football/cfb` was already built. Each
league folder's `ONBOARDING.md` holds its coverage numbers and alias provenance. Read with
[DECISIONS.md](../../DECISIONS.md) D10 and D11 and [football/FILTERING.md](football/FILTERING.md), which describe
the NFL path this generalises.

## 1. Goal

Today the sports lane trades full-game moneylines for two leagues, NFL and NBA. Each league took several days of
hand-written code. The goal is to cover **every league where both venues list the same game with a binary
"Team X wins" market**, at a cost of under a day per league, without changing how the hourly loop or the LLM
judge work.

Scope decision (2026-12-02): **two-team, binary, full-game winner markets only.** Spreads, totals, props,
futures, three-way soccer results, player-versus-player sports (tennis, MMA, boxing) and field events (golf,
motorsport) stay out. The code keeps counting them in the run report so we know which extension is worth doing
first, but nothing is written for them.

## 2. What the catalog already gives us (measured on the 2026-12-02 mirror)

The schedule is not the missing input. Both venues attach game metadata to their markets:

| Venue | Game identity | Kickoff | Teams | Bet type |
|---|---|---|---|---|
| Kalshi | `game_id` from the sports milestones feed, one per game, listing every event ticker of that game | `game_start_ms` | `yes_team_code` on each winner market, city name in `yes_title` ("St. Louis") | `competition_scope` |
| Polymarket US | one event per game, slug `<prefix>-<team>-<team>-<date>` | `gameStartTime` | `event_teams` with code, display abbreviation and nickname ("Blues") | `sportsMarketType` |

Two findings make a generic tool possible:

1. **Kalshi encodes the winner market the same way in every competition checked**: series `KX<LEAGUE>GAME`,
   `competition_scope == "Game"`, one market per team with `yes_team_code` set. Seen for Pro Football, NCAA
   Football, Pro Basketball (M), College Basketball (M), Pro Hockey, EPL and the other soccer leagues, ITF tennis.
   The only per-league variable is the `competition` string.
2. **Polymarket US uses one grammar across sports**: `{sport}_team_full_game_winner` for two-way team sports
   (football, basketball, hockey), `soccer_team_full_time_winner` for three-way soccer, `{sport}_match_winner`
   for player sports. 159 distinct values in total, so the full-game winner type is a lookup, not a parse.

Coverage of open markets today, winner markets only, both venues:

| League | Kalshi competition | Polymarket prefix | Kalshi "Game" markets with `game_id` | Polymarket winner markets |
|---|---|---|---|---|
| NHL | Pro Hockey | nhl | 122 | 44 |
| College basketball (M) | College Basketball (M) | cbb | 418 | 612 |
| College basketball (W) | College Basketball (W) | wcbb | some | 602 |
| College football | NCAA Football | cfb | yes (already built in `football/cfb/`, not in the hourly loop) | 81 |
| NFL, NBA | Pro Football, Pro Basketball (M) | nfl, nba | live today | live today |
| MLB | Pro Baseball | mlb | 0 (off-season) | 0 (off-season) |
| WNBA | Pro Basketball (W) | wnba | 0 (off-season) | 0 (off-season) |

Team identity: Kalshi codes and Polymarket codes or display abbreviations agree for all 32 NHL teams
(`TB`/`tb`, `WSH`/`WSH`, `VGK`/`VGK`). Kalshi names are cities, Polymarket names are nicknames, so name matching
never fires for pro leagues; code matching does. College leagues have hundreds of teams and that is where aliases
will be needed.

## 3. Two loops

```
ONBOARDING  (per league, once; rerun per season)              agent + one human review
  discover -> reconcile teams -> confirm winner encoding -> dry-run matcher -> write league folder
                                                                                    |
                                                                       files committed, league added to the loop
                                                                                    v
HOURLY  (on the box, deterministic, unchanged)
  catalog -> league scope -> 7-day window -> game pairing -> market pairing -> templates -> approvals?
                                                                           new template -> LLM judge (unchanged)
                                                                       auto_confirmed -> candidates.flag -> arb
```

The line between them is the set of files in `candidates/sports/<sport>/<league>/`. The onboarding tool writes
them. The hourly loop reads them. No LLM runs inside the hourly candidate step.

## 4. The onboarding tool, step by step

Command: `python -m candidates onboard <sport>/<league>`, for example `python -m candidates onboard hockey/nhl`.
Inputs it reads: the current catalog (both venues), optionally the ESPN public teams list for that league, and
optionally the OpenAI model the judge already uses. Everything it produces goes into the league folder.

| Step | What happens | Deterministic or LLM |
|---|---|---|
| 1. Discover the league | List Kalshi competitions under the sport tag that have `Game` markets with `game_id`, and Polymarket prefixes that have `*_winner` markets with `event_teams`. Score every (competition, prefix) pair by how many games pair on kickoff within 90 min plus both teams resolving. The user can also pass `--kalshi-competition` and `--polyus-prefix` directly. | deterministic |
| 2. Reconcile teams | Build the Kalshi team list (code, city or school) from winner markets and the Polymarket list (code, display, nickname or school) from `event_teams`. Resolve by code or display abbreviation, then by normalised name (college leagues name teams by school on both venues; "(W)" tags dropped). For leftovers, bridge through ESPN's team list (location + nickname + abbreviation). Anything still unresolved goes to the model with both lists and comes back as proposed aliases with a confidence and a reason. | deterministic first; ESPN as reference data; LLM only for leftovers |
| 3. Confirm the winner encoding | Check that Kalshi `Game` markets carry `yes_team_code` and that the Polymarket type is `{sport}_team_full_game_winner`. If the league deviates (three-way type, no team codes), stop and say why it is out of scope. | deterministic |
| 4. Dry-run the matcher | Run the generic matcher on the live catalog with the proposed config. Print the standard run report: games on each venue, games paired, Polymarket games with no Kalshi partner and why, market pairs, template pairs. | deterministic |
| 5. Write the league folder | `config.py`, `team_aliases.json`, empty `template_approvals.json`, `match.py`, and `ONBOARDING.md` recording the coverage numbers and every alias with its provenance (code, ESPN, LLM). | files |

Human review (one person, once per league): read `ONBOARDING.md`, check the LLM-proposed aliases, confirm the
competition and prefix. Then add the league to the hourly loop. The judge then reviews the new league's template
pairs exactly as it does for NFL: one call per new template pair, verdict stored in `template_approvals.json`.

## 5. Code changes

New:

- `candidates/sports/generic/bets.py`: the winner-only bet table with the same interface as
  `football/bets.py` (`kind`, `kalshi_bet`, `polyus_bet`, not-matched-yet lists). Every other scope or type is
  reported as "recognised, not matched yet" so the report shows what an extension would cover.
- `candidates/sports/generic/run.py`: `run_league(cfg)` for any sport, reusing the football game matcher and
  output writer. Output goes to `data/candidate_pairs/sports/<sport>/<league>/` like the existing leagues.
- `candidates/onboard.py`: the tool above, with `--dry-run` (report only) and `--no-llm` flags.
- `candidates/sports/<sport>/<league>/` folders produced by the tool. First: `hockey/nhl`.
- Tests: generic runner on a small hockey fixture; alias resolution without network or model.

Changed, additively:

- `candidates/sports/football/games.py`: the three functions that read the bet table take it as a parameter,
  defaulting to the football table. NFL and college football behave exactly as before.
- `candidates/__main__.py`: an `onboard` subcommand.
- `scripts/refresh_loop.sh`: the league list becomes `SPORTS_LEAGUES="football/nfl basketball/nba ..."`, so
  adding a league is one word on the box.
- `DECISIONS.md`: a D12 entry recording this plan.

Not changing: the judge (`judge/core.py`, the sports rubric, the verdict schema), `candidates.flag`, `arb/`,
the dashboard. All of them already key on folder paths and the `league` column, so a new league appears in the
sports lane without edits.

## 6. Rollout order

1. **NHL** (`hockey/nhl`). Both venues complete, all 32 teams resolve by code, same bet shape as NFL. Proves the tool.
2. **College football** (`football/cfb`): already built, only needs to be added to the loop and judged.
3. **College basketball, men's and women's** (`basketball/cbb`, `basketball/wcbb`): largest winner volume today
   (over 600 Polymarket winner markets each), hundreds of teams, so this is the real test of alias resolution.
4. **MLB and WNBA** when their seasons start; the tool is rerun then.

## 7. Risks and what we do about them

- **A wrong team alias pairs the wrong game.** Guarded by the kickoff-time constraint, by requiring both teams to
  resolve, by writing every LLM alias into `ONBOARDING.md` for review, and by the judge seeing an example pair
  whose titles name both teams.
- **Kalshi changes its ticker convention for a league.** The dry run shows zero `Game` markets and the tool stops.
- **Polymarket adds a three-way or regulation-only winner type with a similar name** (`hockey_team_regulation_winner`
  exists today). Only the exact `{sport}_team_full_game_winner` string is mapped; everything else is reported.
- **The judge's league notes.** `judge/rubrics/sports.py` already has notes for NHL, MLB and soccer. New leagues
  without notes get the generic rubric, which is what college football runs on today.
