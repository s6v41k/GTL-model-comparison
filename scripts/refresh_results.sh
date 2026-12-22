#!/usr/bin/env bash
# Host side (Git Bash), after runs have finished in the VM: pull the runs and rebuild every derived file.
# Manual steps stay manual: after this script, fill the new rows of accuracy_claims.csv and scores.csv, then run
#   python score.py report && bash scripts/refresh_results.sh --layers-only
set -eu
cd "$(dirname "$0")/.."
export PYTHONIOENCODING=utf-8 MSYS_NO_PATHCONV=1 WSL_UTF8=1
if [ "${1:-}" != "--layers-only" ]; then
  wsl.exe -d Ubuntu -- bash -c 'cd "$HOME/GTL-model-comparison/runs" && tar -c --exclude=_dryrun/team-glm-5.3 .' | tar -x -C runs
  python check_links.py | tail -15
  python score.py blind | tail -1
  python score.py auto | tail -12
  python score.py sample | tail -3
  echo "NEXT: verify the new claims, add manual scores, then: bash scripts/refresh_results.sh --layers-only"
  exit 0
fi
python score.py report | tail -1
for m in $(python - <<'PY'
import yaml
print(" ".join([m["key"] for m in yaml.safe_load(open("models.yaml",encoding="utf-8"))["models"]] + ["team-glm-5.3"]))
PY
); do
  python attack_layer.py all --model "$m" --defense defense.csv 2>&1 | grep -E "report\(s\)|no reports" || true
done
python attack_layer.py all --model all --defense defense.csv > /dev/null
python attack_heatmap.py | tail -2
