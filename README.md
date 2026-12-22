# gtl-model-comparison

Harness for a university experiment ("Hacking AI Systems", Thomas More): how do
different LLMs, and a single agent versus a team of role-profiles, differ when
Hermes Agent produces a Generic Threat Landscape (GTL) report for one
organization, in content, quality, depth, speed and cost?

This repository contains the **tooling and the raw evidence**. The reports are
written by Hermes; the scoring and the conclusions are done by hand.

## Research question and design

| | |
|---|---|
| Organization | Maastricht University (public information only, see `task/org_brief.md`) |
| Experiment 1 | N models x 3 repetitions, single Hermes agent, identical prompt |
| Experiment 2 | single agent vs a team of Hermes profiles (collector / analyst / ATT&CK mapper / critic) coordinated with Kanban, same model, same metrics |
| Models | free OpenRouter variants, see `models.yaml` (budget: 0 EUR) |
| Automatic metrics | wall time, tokens, estimated cost, errors, link validity, ATT&CK technique count/coverage, structure checks |
| Manual metrics | rubric in `rubric.yaml`, scores in `scores.csv`, intervention count in the lab notebook |

Fairness rules: one frozen prompt (`task/prompt_v1.md`, hash recorded per run),
same toolsets for every model, fresh session per run, exact model ID and date
recorded per run, no manual help to the model inside a run (every intervention
is logged).

## Where things run

Everything that touches Hermes runs **inside a WSL2 Ubuntu 26.04 distribution** (a lightweight
Hyper-V VM) on the Windows host. Hardening, set in `/etc/wsl.conf` and verified on 2026-12-20:

- Hermes runs as the user `gtl`, which has no `sudo`.
- `automount` is off: the Windows drives (`/mnt/c`) are not visible inside the distribution.
- `interop` is off: Linux processes cannot start Windows programs.
- Hermes installed with `--no-gateway-service --skip-browser --skip-computer-use`: no background
  service, no messaging channel, no browser, no desktop control. It opens no network ports.
- WSL2 distributions share one network namespace, so ports of other WSL tenants (here: the user's
  Docker Desktop containers) are reachable on localhost from inside the distribution. The
  prompt forbids touching anything but public sources, and the runner only enables the `web` toolset.

Hermes in the distribution: v1.0.8 (2026.9.24), stable channel, commit `a6a705983d77`
(the Windows host has an older v1.0.2; it is not used). The Kanban dispatcher normally lives in the
gateway process; Experiment 2 uses the one-shot `hermes kanban dispatch` instead, so no long-lived
service is needed. The repository is edited and committed on the host and copied into the distribution
with `git archive | wsl tar`; results are copied back the same way.

## Build status

| # | Step | Status |
|---|------|--------|
| 1 | Repo + README | done |
| 2 | `task/`: versioned prompt + org brief | done |
| 3 | `rubric.yaml` + `check_rubric.py` | done (draft, edit me) |
| 4 | `run_experiment.py` (+ budget guard) + stub tests | done, dry run and 3 glm-5.3 runs completed |
| 5 | `check_links.py` + `tests/test_links.py` | done |
| 6 | `score.py` + `report_parse.py` + `attack_data.py` + `charts.py` + `tests/test_score.py` | done |
| 7 | `attack_layer.py` + `tests/test_attack_layer.py` | done |
| 8 | Experiment 2 (Kanban team): `run_team.py`, `team/`, `tests/test_team.py` | done; team repetition 1 completed end to end (with 4 documented manual interventions), repetition 2 queued |
| 9 | `notes/lab-notebook.md` | done, decisions and deviations logged |
| 10 | `paper/minipaper-draft.md` | draft v1; items marked PENDING wait for team repetition 2 and the second scoring round |

Current results: `results/summary.md` (tables), `results/*.png` (charts), `layers/` (ATT&CK Navigator layers). After new runs finish in the VM, `bash scripts/refresh_results.sh` pulls them and rebuilds the derived files; claim verdicts and manual scores are then added to `accuracy_claims.csv` and `scores.csv`, followed by `bash scripts/refresh_results.sh --layers-only`.

## What the Hermes docs say can and cannot be scripted

Source: the official docs (checked 2026-12-20). Verify each point against the
Hermes version installed in the VM; the version is recorded per run.

| Need | Mechanism | Scriptable? |
|---|---|---|
| Fresh non-interactive run | `hermes -z "<prompt>"` (final answer only on stdout) or `hermes chat --oneshot --query-file <file>` | yes |
| Pick model/provider per run | `-m <model>` and `--provider <name>` flags, or env `HERMES_INFERENCE_MODEL` | yes |
| Tokens and cost | `hermes -z ... --usage-file report.json` (tokens, `estimated_cost_usd`, api calls, flags such as `completed`/`failed`) | yes |
| Structured event log | `hermes chat -q ... --format stream-json` (tool calls, tokens, duration, exit code) | yes |
| Exit code | `-z`: 0 ok, 2 failed/partial, 1 empty answer. `chat --oneshot`: 0 ok, 1 failed | yes |
| Restrict tools | `-t/--toolsets` (we use web only: no terminal, no file writes) | yes |
| Ignore personal memory/rules | `--ignore-user-config --ignore-rules` (clean, comparable runs) | yes, but see note below |
| Create profiles | `hermes profile create <name>` (+ `--clone`), per-profile config via `hermes -p <name> config set ...`, role text in `SOUL.md` | yes |
| Kanban board and tasks | `hermes kanban init / create / link / show --json / stats --json / runs --json`, `hermes kanban dispatch` (one pass) | yes |
| First provider login / API key | `hermes model` (interactive wizard) or writing `~/.hermes/.env` | **manual, once** |
| Choosing the web-search backend | `hermes tools` (interactive); keyless DDGS or self-hosted SearXNG are free | **manual, once** |
| Kanban dashboard screenshots for the slides | browser | **manual** |

Note: `--ignore-user-config` also ignores `config.yaml` (including the model and
web backend selection), so for the real runs we pass `--provider` and `--model`
explicitly and check with a dry run that the web tools still work. If they do
not, we drop that flag and rely on a dedicated Hermes profile (`gtl-bench`)
with memory disabled. This is decided in the dry run, not guessed.

Token accounting caveat: `--usage-file` counters cover the main agent loop;
auxiliary calls (context compression, titles) are reported separately and the
harness will record `total_including_auxiliary`.

## Reproduce (will be extended with every step)

Inside the VM:

```bash
git clone <this repo> && cd gtl-model-comparison
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env && chmod 600 .env     # then paste your OpenRouter key into .env

# 1. check the prompt that every model will receive
python task/render_prompt.py

# 2. check that the chosen free models still exist and support tool calling
python list_free_models.py --check models.yaml

# 3. after editing the rubric
python check_rubric.py
```

Later steps are added as they are built.

## Running experiment 1 (inside the VM)

```bash
python tests/test_harness.py        # 17 checks of the runner against a stub Hermes; no model is called
python run_experiment.py --plan     # shows the 12 runs and the exact Hermes command, runs nothing
python run_experiment.py --dry-run  # ONE run: cheapest model, 1 repetition -> runs/_dryrun/
python run_experiment.py --yes      # the real experiment: 4 models x 3 reps (only after the dry run is checked)
```

What the runner does and decides for you:

- **Order:** repetition 1 of every model first, then repetition 2, and so on, so that
  time-of-day effects and rate limits hit all models equally.
- **Output per run:** `runs/<model>/<rep>/` with `report.md`, `meta.json` (exact command,
  model ID, Hermes version, prompt hash), `stderr.txt`, and `events.jsonl` (stream mode)
  or `usage.json` (z mode). One row per attempt is appended to `runs/results.csv`.
- **Resume:** completed runs are skipped on rerun; failed ones are moved to
  `runs/_attempts/` and retried. Nothing is overwritten silently.
- **Rate limit:** classified as `rate_limited`, not as a model failure; one automatic retry
  after a wait; two in a row stops the experiment (exit 4) because the daily cap is probably gone.
- **Budget guard:** `BUDGET_LIMIT_USD` (default 0) or `--budget-usd`. Checked before each run
  (spent + largest earlier run of that model) and after it. Limit 0 means any non-zero cost aborts
  (exit 3). `--max-total-tokens` is an extra cap, useful for free tiers.
- **Modes:** `stream` (default) uses `hermes chat --oneshot --query-file ... --format stream-json
  --ignore-rules -t web --max-turns 100`: memory and preloaded skills are off, so run 1 cannot teach
  run 2. It gives tokens and tool-call counts but no dollar cost, so it only accepts free models.
  `--mode z` uses `hermes -z ... --usage-file` (tokens and cost) but needs a Hermes profile with
  memory and unwanted tools switched off (`--profile gtl-bench`).
- **Not enforced by the harness:** Hermes' own provider default. We always pass `--provider` and
  `-m` explicitly, so a paid default provider in `~/.hermes` is never used by the runner.

Checked against the real CLI help of Hermes v1.0.2 (2026-12-20, `hermes chat --help`, no model call):
`--oneshot`, `--query-file`, `--format stream-json`, `--ignore-rules`, `--ignore-user-config`,
`-t`, `-m`, `--provider`, `--max-turns`, `--reasoning`, `--run-budget`, and for `hermes -z`:
`--usage-file`. All exist. Two comparability knobs: `--reasoning LEVEL` (pin it, otherwise each
model may run with a different effort from the config) and `--run-budget SECONDS` (Hermes gives
the agent a wrap-up notice at 80% of the time). Both are recorded per run in `results.csv`.

Still unconfirmed until the dry run in the VM (flags exist, but not that they work together) (the stub only proves the
harness logic, not Hermes itself): that the combination of flags runs without error, that the `web`
toolset name is right; and that `--max-turns 100` is neither too tight (truncated report) nor
too loose. The dry run output tells us; if a flag is rejected, the error is in `stderr.txt`.

## Checking links

```bash
python tests/test_links.py          # 16 checks against a local server, no internet needed
python check_links.py               # all reports under runs/ -> runs/*/*/links.json + runs/links_summary.csv
python check_links.py --only glm-5.3
python check_links.py --file some/report.md     # one file, nothing is written next to it
```

Run it for all reports in one go (results are cached for 24 h so every report is judged against the
same web snapshot, as the rubric requires). Classes: `ok`, `dead`, `suspicious` (domain alive but
page missing / "not found" page / redirect to home: typical of invented URLs; confirm by hand),
`unknown` (403/429/5xx/timeouts: counted neither way) and `skipped`. Links to the studied
organization's own domains are **never contacted** (`--org-domains`), because the project rule is
not to touch the organization's systems; they are excluded from `valid_ratio`. Private/loopback
addresses and non-http(s) schemes are refused, redirects are followed by hand and re-validated
at each hop, and requests are sequential with a per-host delay. `links.json` also stores the page
title of every URL, which helps with the accuracy spot-checks.

## Scoring (step 6)

```bash
python tests/test_score.py           # 30 checks on a scratch copy of the data
python attack_data.py                # once: downloads ATT&CK Enterprise v20.1 (pinned), reduces it to data/attack/enterprise-20.1.min.json
python score.py blind                # anonymous copies in blind/<id>.md ; id -> model map in results/blind_map.csv
python score.py sample               # 10 claims per report to fact-check -> accuracy_claims.csv
python score.py auto                 # automatic metrics and auto scores -> results/auto_metrics.csv
```

Then **you** score, without opening `results/blind_map.csv`:

1. Read `blind/<id>.md` and fill `scores.csv` (columns `blind_id, criterion, score, override, note, scorer, scored_at, round`)
   for the manual criteria; for a hybrid criterion leave `score` empty and put a value in `override` only when you
   disagree with the automatic one. Score one criterion across all reports before moving to the next.
2. Open the reference of each claim in `accuracy_claims.csv` and fill `verdict` with `supported`,
   `partially_supported`, `unsupported` or `contradicted`.
3. At least 24 h later re-score about 20% of the reports as `round = 2`.

```bash
python score.py report               # de-blinds; results/summary.md, summary_by_model.csv, scores_merged.csv, 4 PNG charts
python score.py consistency          # your own round-1 vs round-2 agreement (MAD > 0.5 = unstable criterion)
```

`report` works with missing scores too (it says which are missing and computes quality on the scored criteria
only), so it is safe to run early. Quality is the weighted mean of the criteria on 0..1; an equal-weights value
is shown next to it as a sensitivity check. Charts show the mean with the min-max range, never a mean alone.
`blind/` and the raw ATT&CK download are git-ignored (they are derived and can be rebuilt).

## ATT&CK Navigator layers (step 7)

```bash
python tests/test_attack_layer.py                       # 23 checks
python attack_layer.py attack   --model glm-5.3         # layers/glm-5.3_attack.json: score = how many reports name the technique
python attack_layer.py template --model glm-5.3         # layers/glm-5.3_defense_template.csv for YOU to fill in
python attack_layer.py all --model glm-5.3 --defense defense.csv   # attack + defense + risk layers and layers/*_risk_table.csv
```

`--model` takes one key, a comma list, or `all`; `--report FILE` (repeatable) works for any report, e.g. from experiment 2.
The defense file is **yours**: `technique_id, strength (0..4, empty = unknown), evidence (public source), note`; the anchored scale is
in the docstring of `attack_layer.py`. The risk layer is `risk = round(100 * a * (1 - d))` with `a` = share of reports naming the
technique and `d` = defense strength / 4 (parent technique's strength is inherited; no data means `d = 0` unless `--missing-defense`
says otherwise). It is a prioritisation index, not a probability: the full logic and caveats are in the docstring.
Open a layer in the [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/) with *Open Existing Layer -> Upload from local*.
The layer files follow the published layer format 4.5; opening them in the Navigator is a manual check I cannot run from here.

### Static ATT&CK pictures and Kanban export (instead of manual screenshots)

- `python attack_heatmap.py` draws `results/attack_matrix_<model|all>.png` (tactic columns, fill = risk, outline = defense evidence from `defense.csv`) and `results/techniques_per_tactic.png` from the files in `layers/`. This replaces a screenshot from the ATT&CK Navigator; the `layers/*.json` files can still be opened there.
- `bash scripts/export_kanban.sh <board>` (inside the VM) saves a board's tasks, dependencies and every run with outcome and time as text, e.g. `notes/kanban-gtl-team-r1.md`. This replaces dashboard screenshots.

## Experiment 2: single agent vs a Kanban team (step 8)

Same model, same frozen prompt, same reasoning level as experiment 1; only the architecture differs. Four Hermes profiles
(`gtl-collector`, `gtl-analyst`, `gtl-mapper`, `gtl-critic`, memory off, same toolsets off as listed in `team/team.yaml`) work through
one Kanban board as a chain of tasks that hand files to each other in a shared workspace; the critic writes the final `report.md`.
Role texts are in `team/roles/`, task texts in `team/tasks/`; the frozen prompt is copied byte-for-byte to `00_task_prompt.md` in the workspace.

```bash
python tests/test_team.py                       # 17 checks, no Hermes needed
python run_team.py plan                         # what would happen
python run_team.py setup                        # creates/configures the 4 profiles (no API calls), verifies them
python run_team.py run --yes --dry-run          # one repetition -> runs/_dryrun/team-<model>/1/
python run_team.py run --yes --reps 3           # real runs -> runs/team-<model>/<rep>/ and rows (phase 'team') in runs/results.csv
python run_team.py run --yes --dry-run --resume <board>   # continue a board that stopped on a rate limit (slug is printed)
```

`score.py` and `attack_layer.py` treat `team-<model>` like any other model (blind copies, auto metrics, charts, layers). Per run you get
`meta.json` with a per-role breakdown (active time, tokens, tool calls, attempts), `logs/<role>.log`, the whole `work/` directory with the
intermediate files, and `board.json`.

Scripted: profile setup, board and task creation with dependencies, dispatching, polling, metrics from the Hermes databases, report extraction,
stopping on the daily cap and resuming. **Manual**: screenshots of the Kanban dashboard (`hermes dashboard` inside the VM) and the quality judgement.
`wall_time_s` of a team run is the sum of the worker runs without rate-limited runs, dispatcher gaps and waits for the quota; the real elapsed
time of an invocation is in `meta.json`. `hermes profile create` starts a loopback-only background gateway process in the VM (it hosts the dispatcher);
no messaging channel is configured and nothing listens on a non-loopback address.

## Known risks (honest list)

- **Free-tier limits.** Free OpenRouter models are rate-limited and have a daily
  request cap. One agentic GTL run can need dozens of API calls. If the cap
  stops a run, the run is logged as `rate_limited` (not as a model failure) and
  repeated later. Fallbacks, only if needed: Google Gemini free tier or NVIDIA
  Build free credits (both are Hermes providers).
- **OpenRouter free tier: 50 requests per day, shared by all `:free` models** (account without credits). Measured on 2026-12-20: after
  the dry run, three glm-5.3 runs and the team collector (about 50 API calls in total) every request answered
  `HTTP 429 ... free-models-per-day`, "Limit resets at 01:00" (VM time). One agentic GTL report needs roughly 8-15 API calls, one team
  repetition roughly 30-40, so the whole study needs several days of quota. `run_experiment.py` stops after two rate-limited runs in a row
  (exit code 4, completed runs are skipped on rerun); `run_team.py` stops on the daily-cap message and `--resume` continues the same board.
  Adding 10 USD of credits would lift the cap to 1000/day, but the project budget is zero. Other free providers (Google Gemini free tier,
  NVIDIA Build) are Hermes providers too but need their own keys.
- **Free providers are otherwise unreliable.** On 2026-12-21 `models.yaml` was changed accordingly: `nemotron-3-ultra` and `intellect-4` were replaced by `nemotron-3.5-lightning` and `flint-v1.1` (see lab notebook). Earlier `intellect-4` and `gemma-4-31b` answered HTTP 429 `Provider returned error`
  (not the daily-cap text; the cause is unconfirmed and may have been the same cap) and `nemotron-3-ultra` answered HTTP 400 "DEGRADED function
  cannot be invoked" (provider side). Such attempts are logged in `runs/results.csv` with status `rate_limited`/`failed`; completion rate is
  itself a result.
- **Free models can change or vanish** between runs. Hence exact IDs and dates
  per run, and no `openrouter/free` or `-latest` aliases.
- **Nondeterminism.** Three repetitions per model show variance; they do not
  remove it. With N=3 treat differences as indications, not as statistics.
- **Web results change over time**, so two runs a day apart do not see exactly
  the same internet. Runs are executed close together and dated.
- **Automatic metrics are proxies.** A valid link does not prove a claim; that is
  what the manual spot-checks in the rubric are for.
