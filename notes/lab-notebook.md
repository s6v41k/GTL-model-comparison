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

## Experiment 2 (team) notes

- Kanban dashboard screenshots (manual, `hermes dashboard` inside the VM, loopback only): file names and what they show.
- Where the team got stuck, blocked tasks, retries, what you did about it:

## Open questions for the minipaper

-
