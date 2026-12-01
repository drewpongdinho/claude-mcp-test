#!/bin/bash
# Creates the three demo bug reports as GitHub issues on this repo (#1, #2, #3).
set -euo pipefail
cd "$(dirname "$0")/.."
for f in issues/*.md; do
  title=$(head -1 "$f" | sed 's/^# //')
  tail -n +3 "$f" > /tmp/issue_body.md
  gh issue create --title "$title" --body-file /tmp/issue_body.md --label bug
done
