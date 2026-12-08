"""Stream bookkeeping that does not need a network: pending-add sets, stale-on-disconnect, update coalescing."""
import asyncio

from arb import books as B


class _Signer:
    def headers(self, *a):
        return {}


def _books_with(platform, n):
    bks = B.Books()
    for i in range(n):
        b = bks.get(f"{platform}:{i}", platform)
        b.replace({40: 10}, {50: 10}, 1, 1, "MARKET_STATE_OPEN" if platform == "POLYUS" else None)
        if platform == "KALSHI":
            b.state = "active"
    return bks


def test_kalshi_add_queues_only_new_tickers_and_disconnect_marks_books_stale():
    bks = _books_with("KALSHI", 3)
    ks = B.KalshiStream(bks, ["0", "1"], _Signer())
    assert ks.add(["1", "2", "9"]) == {"2", "9"} and ks.to_add == {"2", "9"} and ks.tickers == {"0", "1", "2", "9"}
    assert all(b.tradeable for b in bks.by_uid.values())
    ks._mark_stale()
    assert not any(b.tradeable for b in bks.by_uid.values())
    bks.by_uid["KALSHI:0"].replace({40: 10}, {50: 10}, 2, 2)      # next snapshot clears it
    assert bks.by_uid["KALSHI:0"].tradeable and not bks.by_uid["KALSHI:1"].tradeable


def test_polyus_add_and_stale_leave_kalshi_books_alone():
    bks = _books_with("POLYUS", 2)
    bk = bks.get("KALSHI:x", "KALSHI"); bk.replace({40: 1}, {50: 1}, 1, 1); bk.state = "active"
    ps = B.PolyusStream(bks, {"a": "POLYUS:0"}, _Signer())
    assert ps.add({"a": "POLYUS:0", "b": "POLYUS:1"}) == {"b"} and ps.to_add == {"b"} and ps.slug_to_uid["b"] == "POLYUS:1"
    ps._mark_stale()
    assert not bks.by_uid["POLYUS:0"].tradeable and bk.tradeable
    assert ps.ws is None


def test_polyus_markets_are_spread_over_connections_of_at_most_per_conn():
    bks = _books_with("POLYUS", 7)
    ps = B.PolyusStreams(bks, {f"s{i}": f"POLYUS:{i}" for i in range(5)}, _Signer(), per_conn=2)
    assert [len(c.slug_to_uid) for c in ps.conns] == [2, 2, 1] and len(ps.slug_to_uid) == 5
    assert ps.add({"s5": "POLYUS:5", "s0": "POLYUS:0"}) == {"s5"}             # fills the connection with room first
    assert [len(c.slug_to_uid) for c in ps.conns] == [2, 2, 2] and ps.to_add == {f"s{i}" for i in range(6)}
    assert ps.add({"s6": "POLYUS:6"}) == {"s6"} and len(ps.conns) == 4         # all full: a new connection
    assert ps.conns[3].slug_to_uid == {"s6": "POLYUS:6"} and ps.connected == 0
    ps.conns[0]._mark_stale()                                                   # a dropped connection only stales its own books
    assert not bks.by_uid["POLYUS:0"].tradeable and bks.by_uid["POLYUS:2"].tradeable
    ps._mark_stale()
    assert not any(b.tradeable for b in bks.by_uid.values())


def test_run_loop_clears_ws_and_marks_stale_on_failure():
    bks = _books_with("POLYUS", 1)
    ps = B.PolyusStream(bks, {"a": "POLYUS:0"}, _Signer())
    calls = []

    async def failing_session():
        ps.ws = object()
        calls.append(1)
        if len(calls) == 1:
            raise RuntimeError("boom")
        raise asyncio.CancelledError

    ps._session = failing_session
    orig_sleep = asyncio.sleep

    async def fast_sleep(s):
        assert s == 1
        await orig_sleep(0)

    B.asyncio.sleep = fast_sleep
    try:
        try:
            asyncio.run(ps.run())
        except asyncio.CancelledError:
            pass
    finally:
        B.asyncio.sleep = orig_sleep
    assert len(calls) == 2 and not bks.by_uid["POLYUS:0"].tradeable
