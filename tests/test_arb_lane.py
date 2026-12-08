"""Two paper books: an Engine built for a lane writes only to that lane's files; sports defaults are unchanged."""
from arb import lane, paper
from arb.books import Books


def test_engine_paths_follow_lane(tmp_path, monkeypatch):
    monkeypatch.setattr(paper, "PAPER", tmp_path / "paper")
    monkeypatch.setattr(paper, "LIVE", tmp_path / "live.json")
    default = paper.Engine(Books())
    assert default.paper == tmp_path / "paper" and default.live == tmp_path / "live.json"
    ns = paper.Engine(Books(), paper_dir=tmp_path / "paper_ns", live_path=tmp_path / "live_ns.json")
    ns.write_state()
    assert (tmp_path / "paper_ns" / "state.json").exists() and (tmp_path / "live_ns.json").exists()
    assert not (tmp_path / "paper").exists()
    assert ns.cash == {"KALSHI": paper.START_CASH, "POLYUS": paper.START_CASH}


def test_lane_tables():
    assert lane.paper_dir("sports").name == "paper" and lane.paper_dir("nonsports").name == "paper_nonsports"
    assert lane.live_path("sports").name == "live.json" and lane.live_path("nonsports").name == "live_nonsports.json"
    assert lane.lane_of({"source": "candidates:sports/football/nfl"}) == "sports"
    assert lane.lane_of({"source": "manual"}) == "sports"
    assert lane.lane_of({"source": None}) == "sports"
    assert lane.lane_of("nonsports:tier") == "nonsports"
