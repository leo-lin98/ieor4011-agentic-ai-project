"""CatalogWriter: carry-over of unseen markets and pruning of long-unseen ones; build_profiles filter."""
import pyarrow.parquet as pq
import pytest

from collector import profiles, store
from collector.schemas import MARKET_CATALOG

DAY = 86_400_000
T0 = 1_800_000_000_000


def _row(uid, pulled, status="open", close=None):
    r = {f.name: None for f in MARKET_CATALOG}
    r.update(market_uid=uid, platform="KALSHI", market_title=uid, rules_primary="r", status_canonical=status,
             close_time_ms=close, rules_hash="h")
    r["content_hash"] = store.sha(*[r.get(k) for k in MARKET_CATALOG.names if k not in store.CATALOG_EXCLUDE_FROM_HASH])
    r["first_seen_ms"] = r["last_seen_ms"] = r["catalog_pulled_ms"] = pulled
    return r


@pytest.fixture
def data_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "DATA", tmp_path)
    monkeypatch.setattr(profiles, "PROFILES_PATH", tmp_path / "market_profiles" / "market_profiles.parquet")
    return tmp_path


def _refresh(pulled, uids, prune_days):
    cw = store.CatalogWriter("KALSHI", pulled, prune_unseen_days=prune_days)
    cw.write([{k: v for k, v in _row(u, pulled).items() if k not in ("content_hash", "first_seen_ms", "last_seen_ms",
                                                                        "catalog_pulled_ms")} for u in uids])
    return cw.close()


def _uids():
    return sorted(pq.read_table(store.catalog_current_path("KALSHI"), columns=["market_uid"]).column(0).to_pylist())


def test_unseen_markets_are_carried_then_pruned(data_dir):
    r = _refresh(T0, ["KALSHI:A", "KALSHI:B", "KALSHI:C"], prune_days=2)
    assert r["new"] == 3 and r["pruned"] == 0
    # B and C drop out of the open sweep (closed). Within 2 days they are carried over.
    r = _refresh(T0 + 1 * DAY, ["KALSHI:A"], prune_days=2)
    assert r["carried"] == 2 and r["pruned"] == 0
    assert _uids() == ["KALSHI:A", "KALSHI:B", "KALSHI:C"]
    # Exactly 2 days unseen is still kept (prune is strictly older than the window) ...
    r = _refresh(T0 + 2 * DAY, ["KALSHI:A"], prune_days=2)
    assert r["carried"] == 2 and r["pruned"] == 0
    # ... one refresh later they leave current/.
    r = _refresh(T0 + 2 * DAY + 3_600_000, ["KALSHI:A"], prune_days=2)
    assert r["carried"] == 0 and r["pruned"] == 2 and r["rows"] == 1
    assert _uids() == ["KALSHI:A"]
    # history/ still holds their one and only version
    hist = pq.ParquetDataset(data_dir / "market_catalog" / "history" / "KALSHI").read(columns=["market_uid"])
    assert sorted(set(hist.column(0).to_pylist())) == ["KALSHI:A", "KALSHI:B", "KALSHI:C"]


def test_prune_zero_keeps_everything(data_dir):
    _refresh(T0, ["KALSHI:A", "KALSHI:B"], prune_days=0)
    r = _refresh(T0 + 30 * DAY, ["KALSHI:A"], prune_days=0)
    assert r["carried"] == 1 and r["pruned"] == 0 and _uids() == ["KALSHI:A", "KALSHI:B"]


def test_build_profiles_filters_in_arrow(data_dir):
    cw = store.CatalogWriter("KALSHI", T0, prune_unseen_days=0)
    rows = [_row("KALSHI:OPEN", T0, close=T0 + DAY), _row("KALSHI:PAST", T0, close=T0 - DAY),
            _row("KALSHI:SETTLED", T0, status="settled", close=T0 + DAY), _row("KALSHI:NOCLOSE", T0)]
    cw.write([{k: v for k, v in r.items() if k not in ("content_hash", "first_seen_ms", "last_seen_ms", "catalog_pulled_ms")}
              for r in rows])
    cw.close()
    assert profiles.build_profiles(as_of=T0) == 2
    got = sorted(pq.read_table(profiles.PROFILES_PATH, columns=["market_uid"]).column(0).to_pylist())
    assert got == ["KALSHI:NOCLOSE", "KALSHI:OPEN"]
