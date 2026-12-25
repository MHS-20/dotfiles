#!/usr/bin/env bash
# Delete Claude Code sessions, file history and scratch files.
# Keeps memories (projects/*/memory) and setup (settings, login, skills, plugins).
#
# Usage: claudeCleanUp.sh [-n|-y]
#   -n  only show what would be freed
#   -y  do not ask for confirmation
set -euo pipefail

claude_dir="$HOME/.claude"
scratch_dir="${CLAUDE_SCRATCH_DIR:-/tmp/claude-$(id -u)}"
dry_run=false
assume_yes=false

while getopts "nyh" opt; do
  case "$opt" in
    n) dry_run=true ;;
    y) assume_yes=true ;;
    h) sed -n '2,7p' "$0"; exit 0 ;;
    *) exit 2 ;;
  esac
done

# Everything inside each project folder except its memory folder.
session_entries() {
  [[ -d "$claude_dir/projects" ]] || return 0
  find "$claude_dir/projects" -mindepth 2 -maxdepth 2 ! -name memory -print0
}

targets=()
while IFS= read -r -d '' entry; do targets+=("$entry"); done < <(session_entries)
for dir in "$claude_dir/file-history" "$scratch_dir"; do
  if [[ -d "$dir" ]]; then targets+=("$dir"); fi
done

if (( ${#targets[@]} == 0 )); then
  echo "Nothing to clean."
  exit 0
fi

size=$(printf '%s\0' "${targets[@]}" | du -ch --files0-from=- | tail -n 1 | cut -f 1)
echo "Sessions, file history and scratch files: $size"
echo "Keeping: memories, settings, login, skills, plugins"

if $dry_run; then exit 0; fi

# The browser extension's helper runs permanently and holds no session.
if pgrep -u "$(id -u)" -ax claude | grep -v -- '--chrome-native-host'; then
  echo "Claude Code is running (above). Exit it first." >&2
  exit 1
fi

if ! $assume_yes; then
  read -r -p "Delete permanently? [y/N] " answer
  if [[ "$answer" != [yY] ]]; then echo "Cancelled."; exit 0; fi
fi

printf '%s\0' "${targets[@]}" | xargs -0 rm -rf --
# Drop project folders left empty; those with memories stay.
if [[ -d "$claude_dir/projects" ]]; then
  find "$claude_dir/projects" -mindepth 1 -maxdepth 1 -type d -empty -delete
fi
echo "Freed $size."
