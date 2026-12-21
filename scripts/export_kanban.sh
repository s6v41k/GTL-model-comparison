#!/usr/bin/env bash
# Text export of a Kanban board (replaces dashboard screenshots): tasks, dependencies, every run, outcome and time.
# Run inside the VM:  bash scripts/export_kanban.sh <board-slug> > notes/kanban-<board-slug>.md
set -u
export PATH="$HOME/.local/bin:$PATH"
B="${1:?board slug}"
echo "# Kanban export: $B"
echo
echo "Exported $(date '+%F %T %Z') with Hermes $(hermes --version 2>/dev/null | head -1)"
echo
echo '## Tasks'
echo '```'
hermes kanban --board "$B" list 2>&1
echo '```'
for id in $(hermes kanban --board "$B" list --json 2>/dev/null | python3 -c "import sys,json; print(' '.join(t['id'] for t in json.load(sys.stdin)))"); do
  echo
  echo "## Task $id"
  echo '```'
  hermes kanban --board "$B" show "$id" 2>&1 | sed -n '1,/^Events/p' | grep -v '^Events' | cut -c1-400
  echo '--- runs'
  hermes kanban --board "$B" runs "$id" 2>&1 | cut -c1-300
  echo '```'
done
