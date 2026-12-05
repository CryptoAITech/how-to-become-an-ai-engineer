#!/bin/bash
# PostToolUse hook: lint the file Claude just edited; report problems back.
file=$(jq -r '.tool_input.file_path // empty')
case "$file" in *.py) ;; *) exit 0 ;; esac
cd "$(dirname "$file")" || exit 0
if ! out=$(ruff check -q --output-format concise "$(basename "$file")" 2>&1); then
  echo "$out" >&2
  exit 2   # the edit already happened; exit 2 shows stderr to Claude
fi
exit 0
