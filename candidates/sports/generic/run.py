"""Run one onboarded league: load, close window, games (winner only), status, outputs, report.

Same shape as football/run.py. The league config supplies SPORT (sport folder, e.g. "hockey"), SUBCATEGORY
("hockey/nhl"), LEAGUE, POLYUS_WINNER_TYPE, CLOSES_WITHIN_DAYS, GAME_START_TOLERANCE_MIN, BETS, APPROVALS,
team_aliases(). Outputs go to data/candidate_pairs/sports/<SUBCATEGORY>/ like every other league.
"""
import pandas as pd

from candidates import common as C
from candidates.sports.football import futures, games
from candidates.sports.football.run import _DEFAULT, _iso, _outputs, league_rows
from collector.util import now_ms

from . import bets as GB


def run_league(cfg, write=True, frames=None, approvals=None, window_days=_DEFAULT, now=None):
    """frames=(kalshi_df, polyus_df, kalshi_as_of, polyus_as_of): run on given rows instead of the catalog."""
    if frames is None:
        k, k_asof = C.load_open("KALSHI", cfg.SPORT)
        p, p_asof = C.load_open("POLYUS", cfg.SPORT)
    else:
        k, p, k_asof, p_asof = frames[0], frames[1], frames[2], frames[3]
    notes = []
    if len(k) and k.competition.isna().all():
        notes.append("Kalshi catalog predates the competition field: leagues cannot be separated. "
                     "Run `python -m collector catalog`.")
    k = league_rows(k, "KALSHI", cfg).reset_index(drop=True).copy()
    p = league_rows(p, "POLYUS", cfg).reset_index(drop=True).copy()
    open_counts = {"KALSHI": len(k), "POLYUS": len(p)}

    window_days = cfg.CLOSES_WITHIN_DAYS if window_days is _DEFAULT else window_days
    now = now_ms() if now is None else now
    window = end = None
    if window_days is not None:
        k, kw = C.close_window(k, "KALSHI", now, window_days + C.WINDOW_SLACK_DAYS)
        p, pw = C.close_window(p, "POLYUS", now, window_days + C.WINDOW_SLACK_DAYS)
        k, p = k.reset_index(drop=True), p.reset_index(drop=True)
        end = now + int(window_days * 86_400_000)
        window = dict(days=window_days, start=_iso(now), end=_iso(end), prefilter_margin_days=C.WINDOW_SLACK_DAYS,
                      KALSHI=kw, POLYUS=pw)
    C.add_templates(k, p)
    approvals = C.load_approvals(cfg.APPROVALS) if approvals is None else approvals

    B = GB.for_config(cfg)
    f_pairs, f_report, k_fut, p_fut = futures.match(getattr(cfg, "FUTURES", []), k, p, notes)
    g_pairs, g_report, k_game, p_game = games.match(cfg, k, p, notes, B)
    pairs, dropped = C.pair_window(pd.DataFrame(f_pairs + g_pairs), k, p, now, window_days)
    if window:
        window["pairs_dropped_close_after_window"] = dropped
        p_close = dict(zip(p.event_slug, C.market_close_ms(p, "POLYUS")))
        g_report["unpaired_polyus_games"] = [u for u in g_report["unpaired_polyus_games"]
                                             if p_close.get(u["slug"], 0) <= end]
    all_out, templates = _outputs(pairs.copy(), approvals, min(k_asof, p_asof), cfg)
    examples = all_out.groupby(["template_pair_id", "direction"]).head(1) if len(all_out) else all_out
    pairs, bet_filter = C.bet_filter(pairs, getattr(cfg, "BETS", None), cfg.LEAGUE["name"])
    out, _ = _outputs(pairs, approvals, min(k_asof, p_asof), cfg)
    # _outputs writes subcategory as football/<OUT_NAME>; this lane's folder is cfg.SUBCATEGORY
    if len(out):
        out["subcategory"] = cfg.SUBCATEGORY
    if len(examples):
        examples = examples.assign(subcategory=cfg.SUBCATEGORY)

    k_un, p_un = k.drop(index=list(k_fut | k_game)), p.drop(index=list(p_fut | p_game))
    report = dict(
        subcategory=f"sports/{cfg.SUBCATEGORY}",
        catalog_pulled={"KALSHI": _iso(k_asof), "POLYUS": _iso(p_asof)},
        window=window,
        bet_filter=bet_filter,
        funnel=dict(
            open_markets=open_counts,
            in_window={"KALSHI": len(k), "POLYUS": len(p)},
            naive_market_pairs=len(k) * len(p),
            futures=dict(in_map={"KALSHI": len(k_fut), "POLYUS": len(p_fut)},
                         event_pairs=sum(r["event_pairs"] for r in f_report), market_pairs=len(f_pairs)),
            games=dict(markets={"KALSHI": g_report["kalshi_game_markets"], "POLYUS": g_report["polyus_game_markets"]},
                       games={"KALSHI": g_report["kalshi_games"], "POLYUS": g_report["polyus_games"]},
                       game_pairs=g_report["game_pairs"], market_pairs=len(g_pairs)),
            market_pairs=len(out),
            polyus_markets_paired=int(out.polyus_market_uid.nunique()) if len(out) else 0,
            by_direction=out.direction.value_counts().to_dict() if len(out) else {},
            by_status=out.status.value_counts().to_dict() if len(out) else {},
            template_pairs=len(templates),
            template_pairs_to_review=int((templates.status == "needs_review").sum()) if len(templates) else 0,
        ),
        futures=f_report,
        games={x: v for x, v in g_report.items()
               if x not in ("kalshi_games", "polyus_games", "game_pairs", "market_pairs",
                            "kalshi_game_markets", "polyus_game_markets")},
        not_covered={
            "KALSHI_series": k_un.series_id.value_counts().to_dict(),
            "POLYUS_events": p_un.assign(g=p_un.event_slug.str.replace(r"\d{4}-\d{2}-\d{2}", "<date>", regex=True))
                                 .g.value_counts().to_dict(),
        },
        notes=notes,
    )
    if write:
        out_dir = C.OUT / "sports" / cfg.SUBCATEGORY
        C.write_parquet(out, C.CANDIDATE_PAIRS, out_dir / "candidate_pairs.parquet")
        C.write_parquet(templates, C.TEMPLATE_PAIRS, out_dir / "template_pairs.parquet")
        C.write_parquet(examples, C.CANDIDATE_PAIRS, out_dir / "template_examples.parquet")
        report["csv"] = str(C.write_csv(out, C.csv_path(out_dir, min(k_asof, p_asof))))
        C.write_json(report, out_dir / "report.json")
    return out, templates, report
