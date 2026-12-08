"""Two independent paper books (decided 2026-12-01): `sports` and `nonsports`.

The two lanes come out of different pipelines (deterministic sports matcher + template judge vs embeddings ->
proposer -> rules tier judge), so each lane runs as its own `python -m arb --lane <name>` process with its own
START_CASH per venue, its own trades/edges/state files and its own live.json. A flag belongs to the nonsports
lane when its match_flags `source` starts with NONSPORTS_SRC; every other source (manual, candidates:*) is sports.
The sports lane keeps the original paths so nothing recorded before the split moves.
"""
from collector import flags as F
from collector.config import DATA

NONSPORTS_SRC = "nonsports:"
LANES = {
    "sports": {"paper": DATA / "paper", "live": DATA / "arb" / "live.json"},
    "nonsports": {"paper": DATA / "paper_nonsports", "live": DATA / "arb" / "live_nonsports.json"},
}


def lane_of(flag_or_source):
    source = flag_or_source.get("source") if isinstance(flag_or_source, dict) else flag_or_source
    return "nonsports" if str(source or "").startswith(NONSPORTS_SRC) else "sports"


MODELS = ("instant", "measured", "hold3s")   # execution models (arb/execution.py); the first owns the lane's folder


def paper_dir(lane):
    return LANES[lane]["paper"]


def model_dir(lane, model="instant"):
    """Where one execution model's trades/orders/state live: the lane folder for `instant`, a subfolder otherwise."""
    return paper_dir(lane) if model == MODELS[0] else paper_dir(lane) / model


def live_path(lane):
    return LANES[lane]["live"]


def active_flags(lane):
    """Active match_flags rows that belong to this lane."""
    return [f for f in F.active_flags() if lane_of(f) == lane]
