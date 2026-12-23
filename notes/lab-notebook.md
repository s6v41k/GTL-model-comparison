# Lab notebook

Your own running log. The numbers that the minipaper needs from here are the **manual interventions** and
**minutes of your time** per run: copy them into the last four columns of `runs/results.csv`
(`manual_interventions`, `intervention_types`, `minutes_of_my_time`, `notes`). The scripts never overwrite those columns.

What counts as a manual intervention: anything you had to do by hand that the pipeline was supposed to do
(rerun after a crash, unblock a Kanban task, paste a key, fix a config, copy a file, restart the VM, ...).
Waiting for a run to finish is not an intervention. Fixing the *harness* is not an intervention of the run
but is worth a line in the log below.

Intervention types (use these words so they can be counted): `rerun`, `unblock`, `config`, `credentials`,
`environment`, `data-copy`, `other`.

---

## Run log

One block per run or per session. Newest at the bottom. Keep it factual: what you did, what happened, how long it took you.

```
### YYYY-MM-DD HH:MM  <phase> <model_key> rep <n>   (run_id from results.csv)
- what I did:
- what happened (status, errors):
- manual interventions (count + types):
- minutes of my time:
- anything surprising:
```

### Entries recorded while the harness was built (facts from `runs/results.csv`; check and edit)

- 2026-12-20  dryrun glm-5.3 rep 1: completed (301.8 s, 170,054 tokens, 13 web calls, 5,462 words).
- 2026-12-20  main glm-5.3 reps 1-3: completed (202.7 s, 230.3 s, 209.4 s).
- 2026-12-20  main intellect-4: 4 attempts, all `rate_limited` (HTTP 429, provider returned error); stopped after two in a row.
- 2026-12-20  gemma-4-31b: HTTP 429 in the smoke test; nemotron-3-ultra: HTTP 400 "DEGRADED function cannot be invoked" (provider-side). Neither has a completed main run yet.

---

## Scoring log

Blind scoring (see README, "Scoring"). Do not open `results/blind_map.csv` before every score is written.

| date | what | reports | minutes | notes |
|------|------|---------|---------|-------|
| 2026-12-21 | round 1, manual criteria (actionability, org_specificity, epistemic_honesty) scored by Claude (LLM, `scorer` column), glm-5.3 reps 1-3 | r6x3kv, rwzl7r, rsdsy6 | n/a | NOT a human score; replace or add your own round before using in the paper |
| 2026-12-21 | accuracy claims (10 per report) checked by Claude against the cited public pages fetched that day; organization-domain pages were not contacted, so claims relying only on them could not be checked | same 3 | n/a | verdict notes in accuracy_claims.csv; unchecked chart values noted, not guessed |
|      | round 2 (>= 24 h later, ~20% of reports) | | | |

## Decisions and deviations from the plan

Every time you change a threshold, weight, model or prompt, write down what, when and why **before** you look at the results it affects.

| date | decision | reason | affects |
|------|----------|--------|---------|
| 2026-12-21 | rubric thresholds and weights left unchanged (no calibration after seeing glm-5.3 results) | avoid fitting the rubric to the data; only one model exists so far | all criteria |
| 2026-12-21 | manual scoring done by an LLM instead of the author | author delegated it; disclose in the paper as LLM-assisted scoring and compare with own spot-scores | actionability, org_specificity, epistemic_honesty, accuracy |
| 2026-12-21 | model set changed: nemotron-3-ultra -> nemotron-3.5-lightning, intellect-4 -> flint-v1.1 (gemma-4-31b kept) | providers could not serve the first two (HTTP 400 degraded / 429 on every attempt, also on 2026-12-21); two replacements answered a one-request probe | model comparison, models.yaml |
| 2026-12-21 | queue priority changed: finish team board, then cheap models, flint last, remaining team reps | one flint report uses ~40 of the 50 daily requests | run order only |
| 2026-12-21 | analyst task of team rep 1 completed manually (`hermes kanban complete`) | `02_analysis.md` (5.6k words, references) was fully written; only the final `kanban_complete` call failed with a provider 429; re-running would have cost the whole day's quota | team rep 1 (document as an operator intervention) |
| 2026-12-22 | team rep 1 report (`report.md`) accepted although the critic's task was stuck in `triage` and could not be closed (`run_team.py --accept-report`) | the file was complete (5,973 words, reference list); only the worker's final `kanban_complete` was missing after provider 429 / daily cap | team rep 1; counted as 4 manual interventions in results.csv |
| 2026-12-22 | team time metric: `wall_time_s` = completed worker runs only; time of runs that ended in a provider 429 is reported separately (`provider_429_runs_s` in meta.json); runs killed by a WSL restart are ignored | the first version counted a killed run as 13 h; team time is therefore a lower bound (1,337 s active vs 8,959 s more in runs that ended in a 429 after doing real work) | team vs single-agent time comparison |
| 2026-12-22 | team token/API-call metrics now find sessions by task id in the profile database | runs ending in a provider error carry no session id in Kanban metadata, so analyst and critic were first counted as 0 tokens (263k instead of 600k total) | team tokens |
| 2026-12-22 | round-1 verdict for ryuh5m claim 2 revised (unsupported -> supported) | DBIR 2024 Education lists Financial 98% / Espionage 2%; round 1 had compared with DBIR 2025 only | accuracy of one nemotron report |
| 2026-12-21 | claims whose only cited source is a UM-owned domain and that have no independent public copy get verdict `partially_supported` (neutral) | UM systems are not contacted (project rule); a penalty or a bonus would both be unfair | accuracy |

## Experiment 2 (team) notes

- 2026-12-23: repetition 2 ran without any problem (1,024 s, 29 API calls, 379,227 tokens, every worker run completed, 0 interventions). Repetition 1 needed 4 interventions. Team mean quality 0.86 equals single-agent glm-5.3 (0.86).
- Scoring round 2 (2026-12-23, 4 reports drawn with seed 20261223): exact agreement 75%, mean absolute difference 0.25 on actionability, org_specificity and epistemic_honesty. Finding: in round 1 factual errors in a rationale had lowered the actionability score of one report; the criterion is structural. Round 1 stays the official score.

- Kanban dashboard screenshots (manual, `hermes dashboard` inside the VM, loopback only): file names and what they show.
- Where the team got stuck, blocked tasks, retries, what you did about it:
  - 2026-12-21: the resumed analyst task sat in `triage` (not dispatchable; `promote`/`unblock` refuse it). Fixed by creating a replacement analyst task with the same body, re-linking it as parent of the mapper and archiving the old one.
  - The analyst wrote its full file, then the final API call failed (provider 429); completed by hand (see decision log). The mapper then failed three times in a row with provider 429 after 9-13 min each (provider overload, not the daily cap). The dispatcher retries on its own.
  - Time metric caveat: runs ending in a provider 429 are excluded from the team's wall time, so the analyst's ~13 min are not counted; tokens come from the Hermes DB and do include them.

## Open questions for the minipaper

-
