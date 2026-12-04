#!/usr/bin/env bash
# Backup the OpenCode setup to GitHub and to the MAG UNO mirror on the external drive.
# Run from anywhere: scripts/backup.sh
set -uo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
drive="/Volumes/MAG UNO/opencode-backup.git"
cd "$repo" || exit 1
rc=0

git add -A
if ! git diff --cached --quiet; then
  git commit -q -m "backup $(date -u +%Y-%m-%dT%H:%MZ)" || rc=1
fi

if ! git push -q origin main; then
  echo "FAIL github push" >&2
  rc=1
fi

if [ -d "$drive" ]; then
  if git push -q --mirror "$drive"; then
    local_head=$(git rev-parse HEAD)
    drive_head=$(git --git-dir="$drive" rev-parse main 2>/dev/null)
    if [ "$local_head" != "$drive_head" ]; then
      echo "FAIL drive mirror is at $drive_head, local is $local_head" >&2
      rc=1
    fi
  else
    echo "FAIL drive push" >&2
    rc=1
  fi
else
  echo "MAG UNO not mounted, drive skipped" >&2
fi

[ "$rc" -eq 0 ] && echo "backup ok: $(git log -1 --oneline)"
exit "$rc"
