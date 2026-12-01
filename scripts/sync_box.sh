#!/bin/bash
# Mirror the EC2 box's data/ and ~/backups onto this laptop. Never deletes locally (no --delete),
# so a file removed on the box stays here. Run by launchd every 15 min (scripts/sync_box.plist),
# or by hand:  bash scripts/sync_box.sh
set -u
BOX_HOST="${BOX_HOST:-18.216.36.132}"
BOX_USER="${BOX_USER:-ec2-user}"
BOX_KEY="${BOX_KEY:-$HOME/.ssh/arb-ec2.pem}"
BOX_REPO="${BOX_REPO:-ieor4011-agentic-ai-project}"
# macOS launchd agents may not read or write under ~/Desktop, so the mirror lives in the home folder;
# the repo's backups/box is a symlink to it.
DEST="${DEST:-$HOME/ieor4011-backups/box}"
LOG="$DEST/sync.log"
mkdir -p "$DEST/data" "$DEST/box_backups"
SSH="ssh -i $BOX_KEY -o BatchMode=yes -o ConnectTimeout=15 -o StrictHostKeyChecking=accept-new"
RS="rsync -az --partial --timeout=120 -e"
{
  echo "=== $(date -u +%FT%TZ) start"
  $RS "$SSH" "$BOX_USER@$BOX_HOST:$BOX_REPO/data/" "$DEST/data/" 2>&1 | grep -v -e post-quantum -e pq.html
  echo "data rc=${PIPESTATUS[0]}"
  $RS "$SSH" "$BOX_USER@$BOX_HOST:backups/" "$DEST/box_backups/" 2>&1 | grep -v -e post-quantum -e pq.html
  echo "backups rc=${PIPESTATUS[0]}"
  # daily snapshot of the small, irreplaceable files (trade log, state, judge verdicts, flags)
  day="$DEST/daily/$(date -u +%F)"
  if [ ! -d "$day" ]; then
    mkdir -p "$day"
    cp -R "$DEST/data/paper" "$DEST/data/judge" "$DEST/data/match_flags" "$DEST/data/candidate_pairs" "$day/" 2>/dev/null
    echo "daily snapshot -> $day"
  fi
  echo "trades on file: $(wc -l < "$DEST/data/paper/trades.jsonl" 2>/dev/null || echo 0)"
  echo "=== $(date -u +%FT%TZ) done"
} >> "$LOG" 2>&1
tail -c 200000 "$LOG" > "$LOG.tmp" && mv "$LOG.tmp" "$LOG"
