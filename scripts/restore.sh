#!/usr/bin/env bash
# Roll the OpenCode setup back to an earlier backup state.
#
#   scripts/restore.sh                        list recent states
#   scripts/restore.sh --from-drive           same, read from the MAG UNO mirror
#   scripts/restore.sh <commit>               roll back to that state
#   scripts/restore.sh --from-drive <commit>  roll back using the drive mirror
#
# Rollback is a normal commit, so it can itself be undone and pushed.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
drive="/Volumes/MAG UNO/opencode-backup.git"
cd "$repo"

from_drive=0
if [ "${1:-}" = "--from-drive" ]; then
  from_drive=1
  shift
fi
ref="${1:-}"

if [ "$from_drive" = 1 ]; then
  [ -d "$drive" ] || { echo "MAG UNO not mounted" >&2; exit 1; }
  git fetch -q "$drive" '+refs/heads/*:refs/remotes/maguno/*'
  base="refs/remotes/maguno/main"
  label="drive"
else
  base="HEAD"
  label="local"
fi

if [ -z "$ref" ]; then
  echo "recent ${label} states:"
  git log --date=short --pretty='%h %ad %s' -15 "$base" | cat
  echo
  echo "roll back with: scripts/restore.sh${from_drive:+ --from-drive} <commit>"
  exit 0
fi

git rev-parse -q --verify "$ref^{commit}" >/dev/null || { echo "no such commit: $ref" >&2; exit 1; }

if ! git diff --quiet || ! git diff --cached --quiet; then
  git add -A
  git commit -q -m "snapshot before rollback $(date -u +%Y-%m-%dT%H:%MZ)"
  echo "saved current state so the rollback can be undone"
fi

git checkout "$ref" -- .
# Files created after the target state are removed, otherwise the restore is partial.
git diff --name-only --diff-filter=A "$ref" HEAD | while read -r f; do
  git rm -q --ignore-unmatch "$f"
done
git commit -q -m "rollback to $ref: $(git log -1 --pretty=%s "$ref")"

echo "now at: $(git log -1 --oneline)"
echo "backup.sh will push this as a new normal commit; nothing needs a force push"
case "$(git ls-files -v opencode.json 2>/dev/null)" in
  S*) echo "warning: opencode.json is skip-worktree, so its local copy was NOT rolled back." \
           "To restore it: git update-index --no-skip-worktree opencode.json && git checkout $ref -- opencode.json" ;;
esac
