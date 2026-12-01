#!/bin/bash
# PostToolUse hook: after Claude edits a .py file, run the test suite.
# If tests fail, exit 2 so the failure output is fed straight back to Claude.
INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')
[[ "$FILE_PATH" == *.py ]] || exit 0

cd "$CLAUDE_PROJECT_DIR" || exit 0
PY=".venv/bin/python"; [[ -x "$PY" ]] || PY="python3"

if ! OUT=$("$PY" -m pytest -q 2>&1); then
  echo "Tests are failing after your edit to $FILE_PATH:" >&2
  echo "$OUT" | tail -n 25 >&2
  exit 2
fi
echo "run-tests.sh: all tests pass" 
exit 0
