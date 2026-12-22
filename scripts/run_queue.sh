#!/usr/bin/env bash
# Runs the remaining experiments inside the VM, one OpenRouter free-tier day at a time.
# The free tier allows 50 requests per day (all :free models together) and resets at 01:00 VM time, so the
# script works until the cap is hit (the runners stop themselves), sleeps until 01:02 the next day and repeats.
# Finished work is skipped on every pass. Stops when everything below is completed or after MAX_DAYS passes.
#
#   nohup bash scripts/run_queue.sh > ~/queue.log 2>&1 &
#
# Edit MODELS (key:repetitions) / TEAM_REPS here (keys from models.yaml; glm-5.3 is run by the team branch and by earlier main runs).
# Order = priority: flint-v1.1 is last because one report uses most of a day's 50 requests (about 1650 s, 770k tokens).
set -u
export PATH="$HOME/.local/bin:$PATH"
cd "$(dirname "$0")/.." && . .venv/bin/activate
MODELS="${MODELS:-nemotron-3.5-lightning:3,gemma-4-31b:3,TEAM,flint-v1.1:2}"   # key:repetitions
TEAM_REPS="${TEAM_REPS:-2}"
MAX_DAYS="${MAX_DAYS:-7}"
TEAM_BOARD_REP1="${TEAM_BOARD_REP1:-}"   # slug of an interrupted board for team repetition 1, if any

done_count() {  # completed main/team runs for a model key
  python - "$1" <<'PY'
import csv, sys
k = sys.argv[1]
rows = list(csv.DictReader(open("runs/results.csv", encoding="utf-8")))
print(len({r["rep"] for r in rows if r["model_key"] == k and r["phase"] in ("main", "team") and r["status"] == "completed"}))
PY
}
all_done() {
  for mr in ${MODELS//,/ }; do [ "$mr" = "TEAM" ] || [ "$(done_count "${mr%%:*}")" -ge "${mr##*:}" ] || return 1; done
  [ "$(done_count team-glm-5.3)" -ge "$TEAM_REPS" ]
}

team_rep1_done() {
  [ -z "$TEAM_BOARD_REP1" ] || [ "$(python -c "import json;print(json.load(open('runs/team-glm-5.3/1/meta.json')).get('status'))" 2>/dev/null)" = "completed" ]
}

for pass in $(seq 1 "$MAX_DAYS"); do
  echo "=== pass $pass  $(date '+%F %T')"
  # priority order per day: cheap models, finish the interrupted team board (30 min at most), expensive models, remaining team reps
  for mr in ${MODELS//,/ }; do
    if [ "$mr" = "TEAM" ]; then
      if ! team_rep1_done; then
        echo "--- resume team board $TEAM_BOARD_REP1"
        python -u run_team.py run --yes --resume "$TEAM_BOARD_REP1" --timeout 1800
      fi
      continue
    fi
    echo "--- single agent: ${mr%%:*} (${mr##*:} repetitions)"
    python -u run_experiment.py --yes --models "${mr%%:*}" --reps "${mr##*:}" --reasoning medium
  done
  if team_rep1_done; then
    echo "--- team"
    python -u run_team.py run --yes --reps "$TEAM_REPS"
  fi
  if all_done; then echo "QUEUE DONE $(date '+%F %T')"; exit 0; fi
  now=$(date +%s); t=$(date -d "today 01:02" +%s); [ "$now" -ge "$t" ] && t=$(date -d "tomorrow 01:02" +%s)
  echo "cap reached or work left; sleeping until $(date -d @"$t" '+%F %T')"
  sleep $((t - now))
done
echo "QUEUE STOPPED after $MAX_DAYS passes $(date '+%F %T')"
