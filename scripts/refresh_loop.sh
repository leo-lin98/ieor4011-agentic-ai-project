#!/usr/bin/env bash
# Hourly discovery cycle on the box (DECISIONS D11.7): candidates -> judge (new templates only) -> flags.
# The collector refreshes the catalog hourly on its own; `python -m arb` picks up new flags within 60 s.
#   tmux new -s refresh -d 'cd ~/ieor4011-agentic-ai-project && source .venv/bin/activate && bash scripts/refresh_loop.sh'
#
# Nonsports lane (decided 2026-12-01): once a day, at or after NONSPORTS_HOUR UTC, the teammates' pipeline runs at full
# scope (`python -m judge pipeline --live --all-queries`; since 2026-12-04 embeddings -> match_review, see
# match_review/README.md; NONSPORTS_ENGINE=proposer for the earlier proposer -> tier judge), skipped when
# less than NONSPORTS_MIN_FREE_MB of memory is available. Every hour `python -m nonsports.flag` re-applies the latest
# completed run to T2 (re-checks catalog status, rules hashes and the 30-day close window), and `python -m arb --lane
# nonsports` picks the flags up within 60 s.
set -u
cd "$(dirname "$0")/.."
NONSPORTS_HOUR=${NONSPORTS_HOUR:-9}
NONSPORTS_MIN_FREE_MB=${NONSPORTS_MIN_FREE_MB:-3000}
NONSPORTS_CONCURRENCY=${NONSPORTS_CONCURRENCY:-4}
NONSPORTS_ENABLED=${NONSPORTS_ENABLED:-1}
NONSPORTS_ENGINE=${NONSPORTS_ENGINE:-combined}   # combined (match_review) | proposer
NONSPORTS_MODE=${NONSPORTS_MODE:-strict}      # strict | accepted-risk (see nonsports/flag.py)
# Sports leagues refreshed every hour (candidates -> judge). Add an onboarded league here, e.g. hockey/nhl
# (candidates/sports/ONBOARDING_PLAN.md), and restart the refresh tmux session.
SPORTS_LEAGUES=${SPORTS_LEAGUES:-"football/nfl basketball/nba"}
mkdir -p data/logs data/non_sports_runs
# judge pipeline reads OPENAI_API_KEY from the environment only, and the Hugging Face hub reads HF_TOKEN (gated
# embeddinggemma-300m download); fall back to the repo .env like the sports judge does.
for key in OPENAI_API_KEY HF_TOKEN; do
  if [ -z "$(printenv "$key")" ] && [ -f .env ]; then
    val=$(python -c "from collector.auth import load_env; print(load_env().get('$key', ''))")
    [ -n "$val" ] && export "$key=$val"
  fi
done
while true; do
  echo "=== refresh $(date -u +%FT%TZ)"
  for s in $SPORTS_LEAGUES; do
    python -m candidates sports "$s" 2>&1 | grep -E 'Total market pairs|Status|Template pairs' | sed "s#^#[$s] #"
    python -m judge sports "$s" 2>&1 | grep -E '^\s+[0-9a-f]{16}|identical|failed' | sed "s#^#[judge $s] #"
  done
  python -m candidates.flag 2>&1 | tr -d '\n' | sed 's/  */ /g'; echo

  if [ "$NONSPORTS_ENABLED" = "1" ]; then
    today=$(date -u +%F); hour=$(date -u +%-H); marker=data/non_sports_runs/.daily-$today
    if [ "$hour" -ge "$NONSPORTS_HOUR" ] && [ ! -e "$marker" ]; then
      free_mb=$(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo 2>/dev/null || echo 999999)
      if [ "$free_mb" -ge "$NONSPORTS_MIN_FREE_MB" ]; then
        echo "[nonsports] daily pipeline start $(date -u +%FT%TZ) free=${free_mb}MB" | tee -a data/logs/nonsports_pipeline.log
        touch "$marker"
        python -m judge pipeline --live --all-queries --engine "$NONSPORTS_ENGINE" --concurrency "$NONSPORTS_CONCURRENCY" >> data/logs/nonsports_pipeline.log 2>&1
        echo "[nonsports] daily pipeline exit rc=$? $(date -u +%FT%TZ)" | tee -a data/logs/nonsports_pipeline.log
      else
        echo "[nonsports] skipped daily pipeline: only ${free_mb}MB available (< ${NONSPORTS_MIN_FREE_MB})" | tee -a data/logs/nonsports_pipeline.log
      fi
    fi
    python -m nonsports.flag --mode "$NONSPORTS_MODE" 2>&1 | tr -d '\n' | sed 's/  */ /g; s#^#[nonsports.flag] #'; echo
  fi
  sleep 3600
done
