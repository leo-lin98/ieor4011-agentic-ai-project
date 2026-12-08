"""Onboard a two-team league into the sports lane (candidates/sports/ONBOARDING_PLAN.md, 2026-12-02).

    python -m candidates onboard hockey/nhl                       # discover, reconcile teams, dry-run, print
    python -m candidates onboard hockey/nhl --write               # also write candidates/sports/hockey/nhl/
    python -m candidates onboard basketball/cbb --kalshi-competition "College Basketball (M)" --polyus-prefix cbb
    python -m candidates onboard hockey/nhl --no-llm --no-espn    # catalog only

Steps (each is printed and recorded in <league>/ONBOARDING.md):
  1. Discover    Kalshi competitions of the sport that have "Game" markets with team codes and a milestone game_id;
                 Polymarket US slug prefixes that have a *_winner type with event_teams. Every (competition, prefix)
                 pair is scored by the number of games that pair on kickoff (within the tolerance) and team codes.
                 --kalshi-competition / --polyus-prefix skip the scoring.
  2. Teams       Kalshi {code: city} from the winner markets; Polymarket US {code: display, nickname} from the game
                 events. Resolved by code or display abbreviation. Leftovers bridged through ESPN's public team list
                 (abbreviation, location, nickname). What is still open goes to the judge's model, which proposes
                 aliases with a confidence and a reason; only confident proposals are written, all are reported.
  3. Encoding    Kalshi "Game" markets must carry yes_team_code; the Polymarket US type must be
                 {sport}_team_full_game_winner (or --polyus-winner-type). Otherwise the league is out of scope.
  4. Dry run     candidates.sports.generic.run.run_league on the live catalog with the proposed config.
  5. Write       config.py, team_aliases.json, template_approvals.json (kept if present), match.py, ONBOARDING.md.

Nothing here runs in the hourly loop. The loop reads the files this writes.
"""
import argparse
import json
import re
import sys
import types
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from candidates import common as C
from candidates.sports.football.games import P_GAME, _poly_teams
from candidates.sports.generic import bets as GB
from candidates.sports.generic.run import run_league
from collector.config import ROOT

SPORTS = ROOT / "candidates" / "sports"
ESPN = "https://site.api.espn.com/apis/site/v2/sports/{sport}/{league}/teams?limit=1000{extra}"
# sport folder / league folder -> ESPN path. Anything else: pass --espn <sport>/<league> or --no-espn.
ESPN_LEAGUE = {
    ("hockey", "nhl"): ("hockey", "nhl", ""), ("football", "nfl"): ("football", "nfl", ""),
    ("football", "cfb"): ("football", "college-football", "&groups=80"),
    ("basketball", "nba"): ("basketball", "nba", ""), ("basketball", "wnba"): ("basketball", "wnba", ""),
    ("basketball", "cbb"): ("basketball", "mens-college-basketball", "&groups=50"),
    ("basketball", "wcbb"): ("basketball", "womens-college-basketball", "&groups=50"),
    ("baseball", "mlb"): ("baseball", "mlb", ""),
}
LLM_MIN_CONFIDENCE = 0.8
DEFAULTS = dict(CLOSES_WITHIN_DAYS=7, GAME_START_TOLERANCE_MIN=90)


# ---------------------------------------------------------------- catalog views

def _prefix(series_id, event_slug):
    s = series_id if isinstance(series_id, str) and series_id else (event_slug or "")
    s = re.sub(r"^aec-", "", s)
    return s.split("-")[0] if s else None


def kalshi_games(k, competition):
    """{game_id: {start_ms, codes: {CODE: city}}} from the competition's "Game" markets with team codes."""
    rows = k[(k.competition == competition) & (k.competition_scope == GB.KALSHI_WINNER_SCOPE)
             & k.yes_team_code.notna() & k.game_id.notna()]
    games = {}
    for r in rows.itertuples():
        g = games.setdefault(r.game_id, {"start_ms": None, "codes": {}})
        if pd.notna(r.game_start_ms):
            g["start_ms"] = int(r.game_start_ms)
        if r.yes_team_code != "TIE":
            g["codes"][r.yes_team_code] = r.yes_title
    return games


def polyus_games(p, prefix, winner_type=None):
    """{event_uid: {start_ms, teams: [{code, display, name}], slug}} for game-shaped events of the prefix."""
    pre = p[[_prefix(s, e) == prefix for s, e in zip(p.series_id, p.event_slug)]]
    if winner_type:
        pre = pre[pre.sports_market_type == winner_type]
    games = {}
    for ev, g in pre.groupby("event_uid"):
        first = g.iloc[0]
        if not (isinstance(first.event_slug, str) and P_GAME.match(first.event_slug)):
            continue
        teams = _poly_teams(first)
        if len(teams) != 2:
            continue
        start = g.game_start_ms.dropna()
        games[ev] = {"start_ms": int(start.iloc[0]) if len(start) else None, "teams": teams, "slug": first.event_slug}
    return games


def kalshi_competitions(k):
    """competition -> {games, markets} for competitions with milestone-grouped winner markets."""
    out = {}
    for comp in k.competition.dropna().unique():
        g = kalshi_games(k, comp)
        if g:
            out[comp] = {"games": len(g), "markets": sum(len(x["codes"]) for x in g.values())}
    return dict(sorted(out.items(), key=lambda kv: -kv[1]["games"]))


def polyus_prefixes(p):
    """prefix -> {games, winner_types: {type: n}} for prefixes with game events and a *_winner type."""
    out = {}
    pre = pd.Series([_prefix(s, e) for s, e in zip(p.series_id, p.event_slug)], index=p.index)
    for prefix in pre.dropna().unique():
        rows = p[pre == prefix]
        types_ = Counter(t for t in rows.sports_market_type.dropna() if t.endswith("_winner"))
        if not types_:
            continue
        g = polyus_games(rows, prefix)
        if g:
            out[prefix] = {"games": len(g), "winner_types": dict(types_.most_common())}
    return dict(sorted(out.items(), key=lambda kv: -kv[1]["games"]))


# ---------------------------------------------------------------- teams

def kalshi_teams(k, competition):
    teams = {}
    for g in kalshi_games(k, competition).values():
        teams.update(g["codes"])
    return dict(sorted(teams.items()))


def polyus_teams(p, prefix):
    teams = {}
    for g in polyus_games(p, prefix).values():
        for t in g["teams"]:
            teams[t["code"]] = {"display": t.get("display"), "name": t.get("name")}
    return dict(sorted(teams.items()))


def espn_teams(sport, league, path=None, fetch=None):
    """[{abbr, location, name, display}] from ESPN's public (undocumented) teams list. None when unavailable."""
    if path:
        sp, lg, extra = path.split("/")[0], path.split("/")[1], ""
    elif (sport, league) in ESPN_LEAGUE:
        sp, lg, extra = ESPN_LEAGUE[(sport, league)]
    else:
        return None
    url = ESPN.format(sport=sp, league=lg, extra=extra)
    try:
        raw = fetch(url) if fetch else urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "catalog-onboarding"}), timeout=20).read()
        d = json.loads(raw)
        teams = d["sports"][0]["leagues"][0]["teams"]
    except Exception as e:  # noqa: BLE001  network, shape or JSON problems all mean "no reference list"
        print(f"  ESPN teams unavailable ({e.__class__.__name__}: {e}); continuing without", file=sys.stderr)
        return None
    return [{"abbr": (t["team"].get("abbreviation") or "").upper(), "location": t["team"].get("location"),
             "name": t["team"].get("name"), "display": t["team"].get("displayName")} for t in teams if "team" in t]


def _norm(s):
    """Team-name key: accents and punctuation folded, 'St.' -> 'state', a trailing '(W)' / '(M)' gender tag dropped."""
    s = re.sub(r"\s*\((?:W|M|women|men)\)\s*$", "", s or "", flags=re.I)
    n = C.norm_name(s) or ""
    return re.sub(r"\bst\b", "state", n)


def resolve_teams(k_teams, p_teams, espn=None):
    """Returns (aliases {KCODE: pcode} that the matcher needs, provenance [...], unresolved_k, unresolved_p).

    code      Kalshi code equals the Polymarket US code or display abbreviation: the matcher resolves this on its
              own (games.resolve_teams), so no alias is written.
    name      Kalshi name equals the Polymarket US name once normalised ("Fresno St." = "Fresno State (W)"): college
              leagues name teams by school on both venues. The matcher also resolves this on its own; no alias.
    espn      Kalshi city == ESPN location (or Kalshi code == ESPN abbreviation) and Polymarket US nickname == ESPN
              nickname (or display == ESPN abbreviation, or Polymarket US name == ESPN location): alias written.
    """
    p_by_code = {c.upper(): c for c in p_teams}
    p_by_display = {(v.get("display") or "").upper(): c for c, v in p_teams.items() if v.get("display")}
    p_by_name = defaultdict(list)
    for c, v in p_teams.items():
        p_by_name[_norm(v.get("name"))].append(c)
    taken, aliases, prov = set(), {}, []
    unresolved_k = {}
    for kc, kname in k_teams.items():
        pc = p_by_code.get(kc.upper()) or p_by_display.get(kc.upper())
        how = "code"
        if not pc or pc in taken:
            same = [c for c in p_by_name.get(_norm(kname), []) if c not in taken]
            pc, how = (same[0], "name") if len(same) == 1 else (None, None)
        if pc:
            taken.add(pc)
            prov.append({"kalshi": kc, "kalshi_name": kname, "polyus": pc, "polyus_name": p_teams[pc].get("name"), "how": how})
        else:
            unresolved_k[kc] = kname
    if espn and unresolved_k:
        e_by_loc = defaultdict(list)
        e_by_abbr = {}
        for t in espn:
            e_by_loc[_norm(t["location"])].append(t)
            e_by_abbr[t["abbr"]] = t
        p_by_name = defaultdict(list)
        for c, v in p_teams.items():
            if c not in taken:
                p_by_name[_norm(v.get("name"))].append(c)
        for kc, kname in list(unresolved_k.items()):
            cands = e_by_loc.get(_norm(kname), []) or ([e_by_abbr[kc.upper()]] if kc.upper() in e_by_abbr else [])
            if len(cands) != 1:
                continue
            e = cands[0]
            hits = {c for c in p_by_name.get(_norm(e["name"]), []) if c not in taken}
            hits |= {c for c in p_by_name.get(_norm(e["location"]), []) if c not in taken}
            hits |= {c for c, v in p_teams.items() if c not in taken and (v.get("display") or "").upper() == e["abbr"]}
            if len(hits) == 1:
                pc = hits.pop()
                taken.add(pc)
                aliases[kc] = pc
                prov.append({"kalshi": kc, "kalshi_name": kname, "polyus": pc, "polyus_name": p_teams[pc].get("name"),
                             "how": "espn", "via": f"{e['abbr']} {e['location']} {e['name']}"})
                del unresolved_k[kc]
    unresolved_p = {c: v for c, v in p_teams.items() if c not in taken}
    return aliases, prov, unresolved_k, unresolved_p


ALIAS_SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["aliases"],
    "properties": {"aliases": {"type": "array", "items": {
        "type": "object", "additionalProperties": False,
        "required": ["kalshi_code", "polyus_code", "confidence", "reason"],
        "properties": {"kalshi_code": {"type": "string"}, "polyus_code": {"type": "string"},
                       "confidence": {"type": "number"}, "reason": {"type": "string"}}}}},
}
ALIAS_SYSTEM = """You map team identifiers between two exchanges for one sports league. Kalshi lists each team as a code and a
city or school name. Polymarket US lists a code, a display abbreviation and a nickname. Pair a Kalshi team with a
Polymarket US team only when they are plainly the same franchise or school. Give a confidence from 0 to 1 and a
one-sentence reason. Leave out any team you cannot place. Never pair two Kalshi codes with one Polymarket US code."""


def llm_aliases(league_name, unresolved_k, unresolved_p, model=None, call=None):
    """Proposed aliases from the judge's model. Returns (accepted {KCODE: pcode}, proposals [...])."""
    if not unresolved_k or not unresolved_p:
        return {}, []
    from judge import core
    payload = {"league": league_name,
               "kalshi_teams": [{"code": c, "name": n} for c, n in unresolved_k.items()],
               "polyus_teams": [{"code": c, **v} for c, v in unresolved_p.items()]}
    if call is None:
        client = core.openai_client()
        out, _, _ = core.call_model(client, model or core.MODEL, ALIAS_SYSTEM, payload, ALIAS_SCHEMA)
    else:
        out = call(payload)
    accepted, proposals, used = {}, [], set()
    for a in out.get("aliases") or []:
        kc, pc = str(a.get("kalshi_code", "")).upper(), str(a.get("polyus_code", "")).lower()
        ok = kc in unresolved_k and pc in unresolved_p and pc not in used
        conf = float(a.get("confidence") or 0)
        status = "written" if ok and conf >= LLM_MIN_CONFIDENCE else ("low_confidence" if ok else "rejected_unknown_code")
        proposals.append({"kalshi": kc, "polyus": pc, "confidence": conf, "reason": a.get("reason"), "status": status})
        if status == "written":
            accepted[kc] = pc
            used.add(pc)
    return accepted, proposals


# ---------------------------------------------------------------- discovery

def score_pairing(k_games, p_games, tol_min):
    """Number of Polymarket US games that have a Kalshi game within tol_min whose team codes both match."""
    n = 0
    for pg in p_games.values():
        if pg["start_ms"] is None:
            continue
        codes = {t["code"].upper() for t in pg["teams"]} | {(t.get("display") or "").upper() for t in pg["teams"]}
        for kg in k_games.values():
            if kg["start_ms"] is None or abs(kg["start_ms"] - pg["start_ms"]) > tol_min * 60_000:
                continue
            if all(c.upper() in codes for c in kg["codes"]) and len(kg["codes"]) == 2:
                n += 1
                break
    return n


def discover(k, p, tol_min, competition=None, prefix=None):
    comps = kalshi_competitions(k) if competition is None else {competition: kalshi_competitions(k).get(competition, {"games": 0, "markets": 0})}
    prefs = polyus_prefixes(p) if prefix is None else {prefix: polyus_prefixes(p).get(prefix, {"games": 0, "winner_types": {}})}
    table = []
    for comp in comps:
        kg = kalshi_games(k, comp)
        for pre in prefs:
            pg = polyus_games(p, pre)
            s = score_pairing(kg, pg, tol_min)
            if s or (competition and prefix):
                table.append({"kalshi_competition": comp, "polyus_prefix": pre, "paired_games": s,
                              "kalshi_games": len(kg), "polyus_games": len(pg)})
    table.sort(key=lambda r: -r["paired_games"])
    return comps, prefs, table


# ---------------------------------------------------------------- config

def make_config(sport, league, name, competition, prefix, winner_type, aliases, approvals_path=None,
                closes_within_days=DEFAULTS["CLOSES_WITHIN_DAYS"], tolerance_min=DEFAULTS["GAME_START_TOLERANCE_MIN"]):
    """An in-memory config module with the same attributes as the generated config.py."""
    cfg = types.ModuleType(f"onboard_{sport}_{league}")
    cfg.SPORT, cfg.SUBCATEGORY, cfg.OUT_NAME = sport, f"{sport}/{league}", league
    cfg.LEAGUE = dict(name=name, kalshi_competition=competition, polyus_prefix=prefix)
    cfg.POLYUS_WINNER_TYPE = winner_type
    cfg.CLOSES_WITHIN_DAYS, cfg.GAME_START_TOLERANCE_MIN = closes_within_days, tolerance_min
    cfg.BETS, cfg.FUTURES = {("full_game", "winner")}, []
    cfg.APPROVALS = Path(approvals_path) if approvals_path else SPORTS / sport / league / "template_approvals.json"
    cfg.team_aliases = lambda: dict(aliases)
    return cfg


CONFIG_PY = '''"""{name} configuration, generated by `python -m candidates onboard {sport}/{league}` on {date}.

Full-game winner markets only (candidates/sports/ONBOARDING_PLAN.md). How this league was onboarded, which team
aliases came from where, and the coverage at onboarding time: ONBOARDING.md next to this file.
Rerun the onboard command (with --write) at the start of each season; it keeps template_approvals.json.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
APPROVALS = HERE / "template_approvals.json"
ALIASES = HERE / "team_aliases.json"
SPORT = {sport!r}                     # candidates/sports/<SPORT>/ (sport_map.py folder name)
SUBCATEGORY = {subcategory!r}         # data/candidate_pairs/sports/<SUBCATEGORY>/
OUT_NAME = {league!r}

# Kalshi: event product_metadata.competition. Polymarket US: series / event slug prefix.
LEAGUE = dict(name={name!r}, kalshi_competition={competition!r}, polyus_prefix={prefix!r})

# Polymarket US sportsMarketType of the two-way full-game winner market. Kalshi: competition_scope "Game".
POLYUS_WINNER_TYPE = {winner_type!r}

# Only pairs whose earlier close is within this many days of the run. None = no window.
CLOSES_WITHIN_DAYS = {closes}

# Kalshi milestone start vs Polymarket US gameStartTime must be within this many minutes.
GAME_START_TOLERANCE_MIN = {tol}

# Bet types written to candidate_pairs. This lane: full-game winner only (every other market is counted in the report).
BETS = {{("full_game", "winner")}}
FUTURES = []


def team_aliases():
    """{{kalshi_code: polyus_code}} for teams that code / display abbreviation cannot resolve (see ONBOARDING.md)."""
    return json.loads(ALIASES.read_text()) if ALIASES.exists() else {{}}
'''

MATCH_PY = '''"""{name} candidate pairs (generated league, winner markets only).

    python -m candidates sports {sport}/{league}
"""
from candidates.sports.generic.run import _DEFAULT, run_league

from . import config


def run(write=True, frames=None, approvals=None, window_days=_DEFAULT, now=None):
    return run_league(config, write=write, frames=frames, approvals=approvals, window_days=window_days, now=now)
'''


def write_league(sport, league, cfg, aliases, md):
    folder = SPORTS / sport / league
    folder.mkdir(parents=True, exist_ok=True)
    sport_init = SPORTS / sport / "__init__.py"
    if not sport_init.exists():
        sport_init.write_text(f'"""{sport.title()} candidates (folder created by onboarding)."""\n')
    (folder / "__init__.py").write_text("")
    (folder / "config.py").write_text(CONFIG_PY.format(
        name=cfg.LEAGUE["name"], sport=sport, league=league, date=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        subcategory=cfg.SUBCATEGORY, competition=cfg.LEAGUE["kalshi_competition"], prefix=cfg.LEAGUE["polyus_prefix"],
        winner_type=cfg.POLYUS_WINNER_TYPE, closes=cfg.CLOSES_WITHIN_DAYS, tol=cfg.GAME_START_TOLERANCE_MIN))
    (folder / "match.py").write_text(MATCH_PY.format(name=cfg.LEAGUE["name"], sport=sport, league=league))
    (folder / "team_aliases.json").write_text(json.dumps(dict(sorted(aliases.items())), indent=1) + "\n")
    if not (folder / "template_approvals.json").exists():
        (folder / "template_approvals.json").write_text("{}\n")
    (folder / "ONBOARDING.md").write_text(md)
    return folder


# ---------------------------------------------------------------- report

def _table(rows, cols):
    if not rows:
        return "_none_\n"
    head = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n"
    return head + "".join("| " + " | ".join(str(r.get(c, "")) for c in cols) + " |\n" for r in rows)


def onboarding_md(sport, league, cfg, comps, prefs, table, k_teams, p_teams, prov, llm_props, unresolved_k,
                  unresolved_p, espn_n, report_text, report, mode_notes):
    f = report["funnel"]
    g = report["games"]
    lines = [f"# {cfg.LEAGUE['name']} onboarding ({datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')})", "",
             f"Generated by `python -m candidates onboard {sport}/{league}`. Plan: [ONBOARDING_PLAN.md](../../ONBOARDING_PLAN.md).",
             "Scope: two-way full-game winner markets only.", "",
             "## 1. League", "",
             f"- Kalshi competition: `{cfg.LEAGUE['kalshi_competition']}` (scope `Game`, series KX…GAME)",
             f"- Polymarket US prefix: `{cfg.LEAGUE['polyus_prefix']}`, winner type `{cfg.POLYUS_WINNER_TYPE}`",
             f"- Close window {cfg.CLOSES_WITHIN_DAYS} days, kickoff tolerance {cfg.GAME_START_TOLERANCE_MIN} min", "",
             "Discovery scores (Polymarket US games that pair on kickoff and team codes with a Kalshi game):", "",
             _table(table[:10], ["kalshi_competition", "polyus_prefix", "paired_games", "kalshi_games", "polyus_games"]),
             f"Kalshi competitions of this sport with milestone-grouped winner markets: "
             + ", ".join(f"{c} ({v['games']} games)" for c, v in list(comps.items())[:12]), "",
             f"Polymarket US prefixes of this sport with winner markets: "
             + ", ".join(f"{c} ({v['games']} games; {', '.join(v['winner_types'])})" for c, v in list(prefs.items())[:12]), "",
             "## 2. Teams", "",
             f"Kalshi teams {len(k_teams)}, Polymarket US teams {len(p_teams)}, ESPN reference teams {espn_n if espn_n is not None else 'not used'}.",
             f"Resolved by code or display abbreviation (no alias needed): {sum(1 for x in prov if x['how'] == 'code')}.",
             f"Aliases written: {sum(1 for x in prov if x['how'] == 'espn')} via ESPN, "
             f"{sum(1 for x in llm_props if x['status'] == 'written')} via the model.", ""]
    espn_rows = [x for x in prov if x["how"] == "espn"]
    if espn_rows:
        lines += ["Aliases from ESPN (Kalshi city = ESPN location, Polymarket US nickname = ESPN nickname):", "",
                  _table(espn_rows, ["kalshi", "kalshi_name", "polyus", "polyus_name", "via"])]
    if llm_props:
        lines += ["Model proposals (**review these**; only `written` rows are in team_aliases.json):", "",
                  _table(llm_props, ["kalshi", "polyus", "confidence", "status", "reason"])]
    if unresolved_k or unresolved_p:
        lines += ["Still unresolved (games with these teams will not pair until an alias is added by hand):", "",
                  "- Kalshi: " + (", ".join(f"{c} ({n})" for c, n in unresolved_k.items()) or "none"),
                  "- Polymarket US: " + (", ".join(f"{c} ({v.get('display')}, {v.get('name')})" for c, v in unresolved_p.items()) or "none"), ""]
    lines += ["## 3. Dry run on the live catalog", "",
              f"Games: Kalshi {f['games']['games']['KALSHI']}, Polymarket US {f['games']['games']['POLYUS']}, paired {f['games']['game_pairs']}. "
              f"Winner market pairs written: {f['market_pairs']} ({f['by_direction']}). Template pairs: {f['template_pairs']}.",
              f"Polymarket US games with no Kalshi partner: {len(g['unpaired_polyus_games'])}.", "",
              "```", report_text, "```", ""]
    if mode_notes:
        lines += ["Notes:", ""] + [f"- {n}" for n in mode_notes] + [""]
    lines += ["## 4. Next steps", "",
              f"1. Review the aliases above, then `python -m candidates sports {sport}/{league}` writes the candidate pairs.",
              f"2. `python -m judge sports {sport}/{league}` reviews the new template pairs (one call per template).",
              f"3. On the box, add `{sport}/{league}` to `SPORTS_LEAGUES` for `scripts/refresh_loop.sh` and restart the refresh session.",
              "4. `python -m candidates.flag` and `python -m arb` pick the approved pairs up on their own.", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(prog="candidates onboard", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("league", help="<sport>/<league> folder, e.g. hockey/nhl")
    ap.add_argument("--name", help="league display name (default: league folder upper-cased)")
    ap.add_argument("--kalshi-competition")
    ap.add_argument("--polyus-prefix")
    ap.add_argument("--polyus-winner-type", help="default {sport}_team_full_game_winner")
    ap.add_argument("--espn", help="ESPN path <sport>/<league>, e.g. hockey/nhl (default from a built-in table)")
    ap.add_argument("--no-espn", action="store_true")
    ap.add_argument("--no-llm", action="store_true", help="never call the model for unresolved teams")
    ap.add_argument("--model")
    ap.add_argument("--days", type=float, default=DEFAULTS["CLOSES_WITHIN_DAYS"])
    ap.add_argument("--tolerance-min", type=int, default=DEFAULTS["GAME_START_TOLERANCE_MIN"])
    ap.add_argument("--window-from-catalog", action="store_true",
                    help="start the close window at the catalog pull time instead of now (stale mirror on a laptop)")
    ap.add_argument("--write", action="store_true", help="write candidates/sports/<sport>/<league>/")
    a = ap.parse_args(argv)
    sport, league = a.league.split("/")
    name = a.name or league.upper()
    notes = []

    print(f"Loading open {sport} markets from the catalog …")
    k, k_asof = C.load_open("KALSHI", sport)
    p, p_asof = C.load_open("POLYUS", sport)
    print(f"  Kalshi {len(k):,} markets, Polymarket US {len(p):,} markets")

    print("1. Discover")
    comps, prefs, table = discover(k, p, a.tolerance_min, a.kalshi_competition, a.polyus_prefix)
    for r in table[:8]:
        print(f"   {r['kalshi_competition']:32s} <> {r['polyus_prefix']:8s} paired games {r['paired_games']:4d}"
              f"   (Kalshi games {r['kalshi_games']}, Polymarket US games {r['polyus_games']})")
    if not table:
        raise SystemExit("no (competition, prefix) pair with paired games; pass --kalshi-competition and --polyus-prefix")
    # The league folder name is the Polymarket US prefix by convention (nfl, nba, cbb, wcbb): when it exists, prefer
    # its best-scoring competition over the overall top score (wcbb would otherwise land on the men's league).
    prefix = a.polyus_prefix or (league if any(r["polyus_prefix"] == league for r in table) else table[0]["polyus_prefix"])
    competition = a.kalshi_competition or next(r["kalshi_competition"] for r in table if r["polyus_prefix"] == prefix)
    winner_type = a.polyus_winner_type or f"{sport}_team_full_game_winner"
    print(f"   -> {competition} <> {prefix}")

    print("2. Teams")
    k_teams, p_teams = kalshi_teams(k, competition), polyus_teams(p, prefix)
    espn = None if a.no_espn else espn_teams(sport, league, a.espn)
    aliases, prov, unresolved_k, unresolved_p = resolve_teams(k_teams, p_teams, espn)
    print(f"   Kalshi {len(k_teams)} teams, Polymarket US {len(p_teams)}; by code {sum(1 for x in prov if x['how'] == 'code')}, "
          f"via ESPN {len(aliases)}, unresolved Kalshi {len(unresolved_k)} / Polymarket US {len(unresolved_p)}")
    llm_props = []
    if unresolved_k and unresolved_p and not a.no_llm:
        try:
            accepted, llm_props = llm_aliases(name, unresolved_k, unresolved_p, a.model)
            aliases.update(accepted)
            for kc in accepted:
                unresolved_k.pop(kc, None)
            for pc in accepted.values():
                unresolved_p.pop(pc, None)
            print(f"   model: {len(llm_props)} proposals, {len(accepted)} written (confidence >= {LLM_MIN_CONFIDENCE})")
        except (ImportError, SystemExit) as e:
            notes.append(f"model step skipped: {e}")
            print(f"   model step skipped: {e}")
    elif unresolved_k and unresolved_p:
        notes.append("model step skipped (--no-llm)")

    print("3. Encoding")
    types_ = prefs.get(prefix, {}).get("winner_types", {})
    if winner_type not in types_:
        notes.append(f"Polymarket US prefix {prefix} has no {winner_type} markets open now (types seen: {types_})")
        print(f"   WARNING: no {winner_type} markets under {prefix}; seen {types_}")
    else:
        print(f"   Polymarket US {winner_type}: {types_[winner_type]} markets; Kalshi 'Game' markets with team codes: "
              f"{comps.get(competition, {}).get('markets', 0)}")

    print("4. Dry run")
    cfg = make_config(sport, league, name, competition, prefix, winner_type, aliases,
                      closes_within_days=a.days, tolerance_min=a.tolerance_min)
    from candidates.__main__ import format_report
    now = min(k_asof, p_asof) if a.window_from_catalog else None
    if now:
        notes.append(f"dry run window anchored at the catalog pull time ({datetime.fromtimestamp(now / 1000, timezone.utc):%Y-%m-%d %H:%M UTC}), not at run time")
    out, templates, report = run_league(cfg, write=False, frames=(k, p, k_asof, p_asof), approvals=C.load_approvals(cfg.APPROVALS), now=now)
    report_text = format_report(report)
    print(report_text)

    md = onboarding_md(sport, league, cfg, comps, prefs, table, k_teams, p_teams, prov, llm_props, unresolved_k,
                       unresolved_p, len(espn) if espn else None, report_text, report, notes)
    if a.write:
        folder = write_league(sport, league, cfg, aliases, md)
        shown = folder.relative_to(ROOT) if folder.is_relative_to(ROOT) else folder
        print(f"\n5. Wrote {shown}/ (config.py, match.py, team_aliases.json, template_approvals.json, ONBOARDING.md)")
        print(f"   next: python -m candidates sports {sport}/{league}; python -m judge sports {sport}/{league}; "
              f"add {sport}/{league} to SPORTS_LEAGUES on the box")
    else:
        print("\n5. Dry run only. Add --write to create the league folder.")
    return cfg, report


if __name__ == "__main__":
    main()
