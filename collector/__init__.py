"""Kalshi / Polymarket US market-data collector. See DECISIONS.md for the data contract."""
import os

# Arrow's default pool (mimalloc) keeps every peak it ever reached; the glibc allocator can be trimmed back after each
# tick (collector.runner.release_memory). Must be set before pyarrow is first imported, so it lives here. Start the
# long-running collector with MALLOC_ARENA_MAX=2 as well (per-thread arenas otherwise hold on to freed memory).
os.environ.setdefault("ARROW_DEFAULT_MEMORY_POOL", "system")
