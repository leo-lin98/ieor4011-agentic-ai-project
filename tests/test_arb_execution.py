"""Execution models (D13): latency arrival fills and misses, hedge and naked remainder, consume-once memory,
per-game caps, phase, quote survival, latency sampling and the dashboard metrics over several books."""
import json

import pytest

from arb import execution, paper
from arb.books import Books


class Clock:
    def __init__(self, t=1_000_000):
        self.t = t

    def __call__(self):
        return self.t


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(paper, "PAPER", tmp_path / "paper")
    monkeypatch.setattr(paper, "LIVE", tmp_path / "live.json")
    clock = Clock()
    books = Books()
    eng = paper.Engine(books, confirm_ms=0, cooldown_ms=0, models=("instant", "measured", "hold3s"), cap_scope="game",
                       latency_samples={}, clock=clock)
    return books, eng, clock


def _flag(pid, rel, k, p, note="nba"):
    return {"pair_id": pid, "relationship": rel, "kalshi_market_uid": k, "polyus_market_uid": p, "note": note}


def _set(books, k, p, k_no_bids, p_yes_bids, t=1000):
    bk = books.get(k, "KALSHI"); bk.replace({}, k_no_bids, t, t); bk.state = "active"
    bp = books.get(p, "POLYUS"); bp.replace(p_yes_bids, {}, t + 100, t + 100, "MARKET_STATE_OPEN")


def _run(eng, clock, until_ms, step=10):
    while clock.t < until_ms:
        clock.t += step
        eng.tick()


def test_models_and_paths(env, tmp_path):
    books, eng, clock = env
    assert list(eng.portfolios) == ["instant", "measured", "hold3s"]
    assert eng.portfolios["instant"].paper == tmp_path / "paper"
    assert eng.portfolios["measured"].paper == tmp_path / "paper" / "measured"
    m = eng.portfolios["hold3s"].model
    assert m.delay("KALSHI") == 30 and m.delay("POLYUS") == 3040
    eng.write_state()
    for name in ("measured", "hold3s"):
        s = json.loads((eng.portfolios[name].paper / "state.json").read_text())
        assert s["model"]["name"] == name and s["cash"] == {"KALSHI": 100_000, "POLYUS": 100_000}
    live = json.loads((tmp_path / "live.json").read_text())
    assert set(live["models"]) == {"instant", "measured", "hold3s"}


def test_quote_that_survives_fills_every_model(env):
    books, eng, clock = env
    K, P = "KALSHI:KXNBAGAME-26DEC05LALBOS-LAL", "POLYUS:1"
    eng.set_pairs([_flag("p1", "identical", K, P)])
    _set(books, K, P, k_no_bids={55: 50}, p_yes_bids={50: 50})           # K yes 45 + P no 50 = 95
    eng.on_book(K); eng.tick()
    inst, meas, hold = (eng.portfolios[n] for n in ("instant", "measured", "hold3s"))
    assert len(inst.trades) == 1 and inst.trades[0]["kind"] == "filled" and not inst.orders
    assert len(meas.orders) == 1 and len(hold.orders) == 1 and not meas.trades
    _run(eng, clock, clock.t + 50)
    assert len(meas.trades) == 1 and not meas.orders and meas.trades[0]["kind"] == "filled"
    t = meas.trades[0]
    assert t["model"] == "measured" and t["arrive_k_ms"] - t["fired_ms"] == 30 and t["arrive_p_ms"] - t["fired_ms"] == 40
    assert t["qty"] == 50 and t["sum_c"] == 95 and t["locked_pnl"] == pytest.approx(inst.trades[0]["locked_pnl"])
    assert len(hold.orders) == 1 and hold.orders[0]["legs"]["KALSHI"]["status"] == "filled"
    _run(eng, clock, clock.t + 3100)
    assert len(hold.trades) == 1 and hold.trades[0]["kind"] == "filled"
    # the engine's fire counter is shared; each model counts its own orders and fills
    assert eng.counters["fired"] == 1 and all(p.counters["orders"] == 1 and p.counters["filled"] == 1 for p in eng.portfolios.values())
    # settlement runs over every model's book
    assert eng.settle(K, "yes") == 3
    for p in eng.portfolios.values():
        assert p.trades[0]["status"] == "settled" and p.cash["KALSHI"] + p.cash["POLYUS"] == pytest.approx(200_000 + p.trades[0]["locked_pnl"], abs=1e-6)


def test_polymarket_quote_pulled_before_arrival_is_hedged_on_kalshi(env):
    books, eng, clock = env
    K, P = "KALSHI:KXNBAGAME-26DEC05LALBOS-LAL", "POLYUS:1"
    eng.set_pairs([_flag("p1", "identical", K, P)])
    # Kalshi: YES ask 45 (NO bid 55) x 50, NO ask 58 (YES bid 42) x 50 for the hedge. Polymarket NO ask 50 x 50.
    bk = books.get(K, "KALSHI"); bk.replace({42: 50}, {55: 50}, 1000, 1000); bk.state = "active"
    bp = books.get(P, "POLYUS"); bp.replace({50: 50}, {}, 1100, 1100, "MARKET_STATE_OPEN")
    eng.on_book(K); eng.tick()
    meas = eng.portfolios["measured"]
    _run(eng, clock, clock.t + 30)                        # Kalshi leg arrives and fills
    assert meas.orders[0]["legs"]["KALSHI"]["status"] == "filled" and meas.cash["KALSHI"] < 100_000
    bp.apply_delta("yes", 50, -50, clock.t, clock.t)      # the Polymarket quote is gone before the order lands
    _run(eng, clock, clock.t + 20)
    assert not meas.orders and meas.counters["missed_p"] == 1 and meas.counters["hedged"] == 1 and meas.counters["naked"] == 0
    t = meas.trades[0]
    assert t["kind"] == "hedged" and [l["platform"] for l in t["legs"]] == ["KALSHI", "KALSHI"] and [l["side"] for l in t["legs"]] == ["yes", "no"]
    assert t["sum_c"] == 45 + 58 and t["locked_pnl"] < 0 and t["cost_p"] == 0
    assert meas.cash["POLYUS"] == 100_000
    # a hedged position pays $1 per contract whatever the result
    eng.settle(K, "no")
    assert t["status"] == "settled" and t["payout"] == 50 and t["settled_pnl"] == pytest.approx(t["locked_pnl"], abs=1e-6)
    assert eng.portfolios["instant"].trades[0]["status"] == "settled"
    o = [json.loads(l) for l in (meas.paper / "orders.jsonl").read_text().splitlines()]
    assert o[0]["outcome"] == "hedged" and o[0]["legs"]["POLYUS"]["reason"] == "fok"


def test_unhedgeable_remainder_is_naked_at_worst_case(env):
    books, eng, clock = env
    K, P = "KALSHI:KXNBAGAME-26DEC05LALBOS-LAL", "POLYUS:1"
    eng.set_pairs([_flag("p1", "identical", K, P)])
    bk = books.get(K, "KALSHI"); bk.replace({42: 20}, {55: 50}, 1000, 1000); bk.state = "active"   # only 20 NO to hedge with
    bp = books.get(P, "POLYUS"); bp.replace({50: 50}, {}, 1100, 1100, "MARKET_STATE_OPEN")
    eng.on_book(K); eng.tick()
    meas = eng.portfolios["measured"]
    _run(eng, clock, clock.t + 30)
    bp.state = "MARKET_STATE_SUSPENDED"                   # Polymarket halts: the leg misses as not tradeable
    _run(eng, clock, clock.t + 20)
    kinds = sorted(t["kind"] for t in meas.trades)
    assert kinds == ["hedged", "naked"] and meas.counters["hedged"] == 1 and meas.counters["naked"] == 1
    naked = next(t for t in meas.trades if t["kind"] == "naked")
    assert naked["qty"] == 30 and len(naked["legs"]) == 1 and naked["locked_pnl"] == pytest.approx(-naked["cost_total"])
    assert meas.cash["KALSHI"] == pytest.approx(100_000 - sum(t["cost_k"] + t["fee_k"] for t in meas.trades))
    eng.settle(K, "yes")                                  # the naked YES wins: pays $30
    assert naked["payout"] == 30 and naked["settled_pnl"] > naked["locked_pnl"]
    eng2_cash = meas.cash["KALSHI"] + meas.cash["POLYUS"]
    assert eng2_cash == pytest.approx(200_000 + sum(t["settled_pnl"] for t in meas.trades), abs=1e-6)


def test_both_legs_missed_books_nothing(env):
    books, eng, clock = env
    K, P = "KALSHI:KXNBAGAME-26DEC05LALBOS-LAL", "POLYUS:1"
    eng.set_pairs([_flag("p1", "identical", K, P)])
    _set(books, K, P, k_no_bids={55: 50}, p_yes_bids={50: 50})
    eng.on_book(K); eng.tick()
    books.by_uid[K].replace({}, {54: 50}, clock.t, clock.t)       # Kalshi repriced up a cent: 46 > limit 45
    books.by_uid[P].replace({49: 50}, {}, clock.t, clock.t, "MARKET_STATE_OPEN")
    _run(eng, clock, clock.t + 50)
    meas = eng.portfolios["measured"]
    assert not meas.trades and meas.counters["missed_both"] == 1 and meas.counters["missed_k"] == 1 and meas.counters["missed_p"] == 1
    assert meas.cash == {"KALSHI": 100_000, "POLYUS": 100_000}


def test_consumed_liquidity_is_remembered_until_the_level_changes(env):
    books, eng, clock = env
    K, P = "KALSHI:KXNBAGAME-26DEC05LALBOS-LAL", "POLYUS:1"
    eng.set_pairs([_flag("p1", "identical", K, P)])
    _set(books, K, P, k_no_bids={55: 80}, p_yes_bids={50: 50})
    eng.on_book(K); eng.tick()
    inst = eng.portfolios["instant"]
    assert inst.trades[0]["qty"] == 50
    assert inst.view(books.by_uid[K]).asks("yes") == [(45, 30)] and inst.view(books.by_uid[P]).asks("no") == []
    # an unrelated change elsewhere in the book keeps the memory; detection sees no Polymarket depth left
    books.by_uid[K].apply_delta("yes", 30, 10, clock.t, clock.t)
    eng.on_book(K); eng.tick()
    assert len(inst.trades) == 1
    # the Polymarket level is refreshed by someone else (quantity changed): memory dropped, a new fire
    books.by_uid[P].apply_delta("yes", 50, 25, clock.t, clock.t)
    eng.on_book(P); eng.tick()
    assert len(inst.trades) == 2 and inst.trades[1]["qty"] == 30          # 30 Kalshi left at 45 in this model's view
    # memory expires after CONSUME_TTL_MS even when the level never changed
    clock.t += execution.CONSUME_TTL_MS + 1
    assert inst.view(books.by_uid[K]).asks("yes") == [(45, 80)]


def test_cap_is_per_game_and_survives_restart(env, tmp_path, monkeypatch):
    books, eng, clock = env
    G = "KALSHI:KXNBAGAME-26DEC05LALBOS"
    eng.set_pairs([_flag("a", "identical", G + "-LAL", "POLYUS:1"), _flag("b", "identical", G + "-BOS", "POLYUS:2")])
    _set(books, G + "-LAL", "POLYUS:1", k_no_bids={55: 100000}, p_yes_bids={50: 100000})
    eng.on_book(G + "-LAL"); eng.tick()
    inst = eng.portfolios["instant"]
    assert inst.trades[0]["cost_k"] <= 1000 + 1e-6 and inst.trades[0]["cap_key"] == G
    for _ in range(12):                                                   # fresh quotes on the other market of the same game
        clock.t += 10
        _set(books, G + "-BOS", "POLYUS:2", k_no_bids={55: 100000}, p_yes_bids={50: 100000}, t=clock.t)
        eng.on_book(G + "-BOS"); eng.tick()
    assert sum(t["cost_k"] for t in inst.trades) <= paper.PAIR_CAP_PER_SIDE + 1e-6 and eng.counters["cap_blocked"] >= 1
    eng.write_state()
    eng2 = paper.Engine(books, confirm_ms=0, cooldown_ms=0, models=("instant",), cap_scope="game", latency_samples={}, clock=clock)
    assert eng2.ref.spent[G]["KALSHI"] == pytest.approx(sum(t["cost_k"] for t in inst.trades))
    assert eng2.ref.room(G + "-LAL", paper.PAIR_CAP_PER_SIDE) < 1.0 and eng2.counters["fired"] == eng.counters["fired"]


def test_phase_and_survival(env):
    books, eng, clock = env
    K, P = "KALSHI:KXNBAGAME-26DEC05LALBOS-LAL", "POLYUS:1"
    eng.set_pairs([_flag("p1", "identical", K, P)], labels={"p1": {"kalshi_yes": "LAL", "polyus_yes": "LAL", "event_time_ms": clock.t + 60_000}})
    _set(books, K, P, k_no_bids={55: 50}, p_yes_bids={50: 50})
    eng.on_book(K); eng.tick()
    t = eng.trades[0]
    assert t["phase"] == "pre_game" and t["game_start_ms"] == clock.t + 60_000 and t["legs"][0]["label"] == "LAL"
    assert len(eng.watchers) == 2
    books.by_uid[P].apply_delta("yes", 50, -50, clock.t, clock.t)       # the Polymarket level we hit is pulled; seen at the next tick
    _run(eng, clock, clock.t + 70)
    rows = [json.loads(l) for l in (eng.paper / "survival.jsonl").read_text().splitlines()]
    assert len(rows) == 1 and rows[0]["platform"] == "POLYUS" and rows[0]["lived_ms"] == 10 and rows[0]["censored"] is False
    _run(eng, clock, clock.t + paper.SURVIVAL_CENSOR_MS)
    rows = [json.loads(l) for l in (eng.paper / "survival.jsonl").read_text().splitlines()]
    assert len(rows) == 2 and rows[1]["platform"] == "KALSHI" and rows[1]["censored"] is True and not eng.watchers


def test_latency_samples_drive_the_measured_models(tmp_path):
    f = tmp_path / "latency.json"
    f.write_text(json.dumps({"KALSHI": [20, 25, 30], "POLYUS": [37]}))
    s = execution.load_latency_samples(f)
    m = execution.ExecutionModel.named("measured", samples=s)
    assert m.delay("POLYUS") == 37 and m.delay("KALSHI") in (20, 25, 30)
    assert execution.ExecutionModel.named("instant", samples=s).delay("POLYUS") == 0
    assert execution.ExecutionModel.named("hold3s", samples=s, latency_p_ms=None).delay("POLYUS") == 3037
    assert execution.ExecutionModel.named("measured", samples={}, latency_p_ms=55).delay("POLYUS") == 55
    assert execution.load_latency_samples(tmp_path / "missing.json") == {}


def test_metrics_per_model_and_comparison(env, tmp_path, monkeypatch):
    from arb import lane
    from dashboard import metrics
    books, eng, clock = env
    monkeypatch.setitem(lane.LANES, "sports", {"paper": tmp_path / "paper", "live": tmp_path / "live.json"})
    K, P = "KALSHI:KXNBAGAME-26DEC05LALBOS-LAL", "POLYUS:1"
    eng.set_pairs([_flag("p1", "identical", K, P)], labels={"p1": {"event_time_ms": clock.t - 1}})
    _set(books, K, P, k_no_bids={55: 50}, p_yes_bids={50: 50})
    eng.on_book(K); eng.tick()
    books.by_uid[P].apply_delta("yes", 50, -50, clock.t, clock.t)        # pulled: measured and hold3s miss the Polymarket leg
    _run(eng, clock, clock.t + 3100)
    eng.write_state()
    m = metrics.compute(lane="sports", model="instant")
    assert m["n_trades"] == 1 and m["totals"]["locked_pnl"] > 0 and m["by"]["phase"][0]["key"] == "in_play"
    assert m["fills"]["orders"] == 1 and m["fills"]["fill_rate_p"] == 1.0
    mm = metrics.compute(lane="sports", model="measured")
    assert mm["n_trades"] == 1 and mm["trades_small"][0]["kind"] == "naked" and mm["fills"]["fill_rate_p"] == 0.0 and mm["fills"]["naked"] == 1
    cmp = metrics.compare(lane="sports")
    assert [c["model"] for c in cmp] == ["instant", "measured", "hold3s"]
    assert cmp[0]["locked_pnl"] > 0 > cmp[1]["locked_pnl"] and cmp[2]["fills"]["missed_p"] == 1


def test_comparison_cards_exclude_degraded_trades_like_the_metrics_totals(env, tmp_path, monkeypatch):
    from arb import lane
    from dashboard import metrics
    books, eng, clock = env
    monkeypatch.setitem(lane.LANES, "sports", {"paper": tmp_path / "paper", "live": tmp_path / "live.json"})
    K, P = "KALSHI:KXNBAGAME-26DEC05LALBOS-LAL", "POLYUS:1"
    eng.set_pairs([_flag("p1", "identical", K, P)], labels={"p1": {"event_time_ms": clock.t - 1}})
    _set(books, K, P, k_no_bids={55: 50}, p_yes_bids={50: 50})
    eng.on_book(K); eng.tick()
    eng.write_state()
    trades = eng.paper / "trades.jsonl"
    good = json.loads(trades.read_text().splitlines()[0])
    slow = {**good, "trade_id": "slow", "locked_pnl": 7.0, "confirm_latency_ms": metrics.DEGRADED_CONFIRM_MS + 1}
    with trades.open("a") as f:
        f.write(json.dumps(slow) + "\n")
    totals = metrics.compute(lane="sports", model="instant")["totals"]
    card = metrics.compare(lane="sports")[0]
    assert card["trades"] == totals["trades"] == 1
    assert card["locked_pnl"] == totals["locked_pnl"] == round(good["locked_pnl"], 2)
