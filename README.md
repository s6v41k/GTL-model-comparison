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

Everything that touches Hermes runs **inside the Ubuntu VM**. Nothing is exposed
publicly: no messaging gateway is configured (no Telegram/Discord/webhooks) and
no dashboard is bound to a public interface. The Kanban dispatcher normally
lives in the gateway process; Experiment 2 uses the one-shot
`hermes kanban dispatch` instead, so no long-lived network service is needed.
The Windows host is only used to edit files and read results.

## Build status

| # | Step | Status |
|---|------|--------|
| 1 | Repo + README | done |
| 2 | `task/`: versioned prompt + org brief | done |
| 3 | `rubric.yaml` + `check_rubric.py` | done (draft, edit me) |
| 4 | `run_experiment.py` (+ budget guard) | todo |
| 5 | `check_links.py` | todo |
| 6 | `score.py` | todo |
| 7 | `attack_layer.py` | todo |
| 8 | Experiment 2 (Kanban team) | todo |
| 9 | `notes/lab-notebook.md` | todo |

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

Steps 3 onwards are added as they are built.

## Known risks (honest list)

- **Free-tier limits.** Free OpenRouter models are rate-limited and have a daily
  request cap. One agentic GTL run can need dozens of API calls. If the cap
  stops a run, the run is logged as `rate_limited` (not as a model failure) and
  repeated later. Fallbacks, only if needed: Google Gemini free tier or NVIDIA
  Build free credits (both are Hermes providers).
- **Free models can change or vanish** between runs. Hence exact IDs and dates
  per run, and no `openrouter/free` or `-latest` aliases.
- **Nondeterminism.** Three repetitions per model show variance; they do not
  remove it. With N=3 treat differences as indications, not as statistics.
- **Web results change over time**, so two runs a day apart do not see exactly
  the same internet. Runs are executed close together and dated.
- **Automatic metrics are proxies.** A valid link does not prove a claim; that is
  what the manual spot-checks in the rubric are for.
