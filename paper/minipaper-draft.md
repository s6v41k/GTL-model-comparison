# Comparing LLMs and a role-based agent team on a Generic Threat Landscape report

*DRAFT v1, 2026-12-22. Numbers come from `results/summary.md` and the CSV files in this repository. Items marked **[PENDING]** depend on the second team repetition and the second scoring round; update them before submitting. The author must read, check and edit every statement; the conclusions below are the assistant's reading of the data, not yet the author's.*

## 1. Question and approach

A Generic Threat Landscape (GTL) report describes who is likely to attack an organisation, how, and what to do about it, using public sources only. This project asks:

1. How do different large language models differ when each produces the same GTL report with the same agent harness (content, quality, depth, speed, cost)?
2. Does a team of role-specific agents (collector, analyst, ATT&CK mapper, critic) coordinated through a Kanban board produce a better report than one agent working alone?

The organisation is Maastricht University (UM), a Dutch public research university. The agent harness is Hermes Agent (Nous Research) v1.0.8, commit a6a705983d77, run inside a WSL2 virtual machine with no public communication channel. Only public information was used; no system of the organisation was scanned or contacted, and UM-owned web domains were not fetched.

## 2. Method

**Task.** One frozen prompt (`task/prompt_v1.md`, SHA-256 `edb209c002b6…`) plus an organisation brief. It asks for twelve sections (executive summary, scope, organisation profile, actors, scenarios, sector statistics, public incidents, MITRE ATT&CK mapping, recommendations, priority intelligence requirements, confidence/limitations, references) and requires claims to be labelled UNVERIFIED or ASSESSMENT when not supported by a source.

**Models (all free OpenRouter variants, budget 0 EUR; exact IDs recorded per run).** `z-ai/glm-5.3:free`, `nvidia/nemotron-3.5-lightning:free`, `recursive/flint-v1.1:free`. Three further models were planned but could not be served and are reported as availability results: `google/gemma-4-31b-it:free` and `prime-intellect/intellect-4:free` answered HTTP 429 on every attempt, `nvidia/nemotron-3-ultra-550b-a55b:free` answered HTTP 400 "degraded".

**Runs.** Single agent: one Hermes oneshot with web tools, medium reasoning, the same prompt, repetitions per model (glm-5.3 ×3, nemotron-3.5-lightning ×3, flint-v1.1 ×2). Team: four Hermes profiles on one Kanban board, all on glm-5.3 so that only the organisation of work differs; each role writes a file into a shared workspace and hands over through Kanban tasks (`team/`). Runs happened on 2026-12-20 to 2026-12-22. The free tier allows 50 requests per day for all `:free` models together, which determined the pace of the study.

**Scoring (rubric v0.1, fixed before the results were seen, `rubric.yaml`).** Eight criteria on a 0–4 scale with weights summing to 100: accuracy 25, source coverage 15, ATT&CK depth 15, actionability 15, link validity 10, organisation specificity 10, structure 5, epistemic honesty 5. Link validity, structure and most of source coverage and ATT&CK depth are computed by scripts (link checker against public URLs, ATT&CK Enterprise v20.1 as the reference for technique IDs and names, ATLAS data for AML IDs). Accuracy is a spot check of ten claims per report (statistics, incidents, ATT&CK mappings) against the cited or an independent public source. Actionability, organisation specificity and epistemic honesty are judged against written anchors. Reports were anonymised with random IDs before manual scoring and scored one criterion at a time.

**Important limitation of the scoring.** The manual scores and the claim verdicts were produced by an LLM (Claude Sonnet 5.5) acting as scorer, not by a human. They are labelled as such in `scores.csv` and `accuracy_claims.csv`. The scorer saw the model names of some reports through earlier steps, so blinding is imperfect. A second scoring round at least 24 hours later measures the scorer's own consistency **[PENDING]**; an independent human check of a few reports is **[PENDING / optional]**.

**ATT&CK layers.** For each model the techniques named in its reports are written as an ATT&CK Navigator layer, together with a defence layer built from public statements by UM (10 of 42 techniques have an evidence-based strength; the rest are "unknown") and a combined risk layer (`attack_layer.py`).

## 3. Results

Quality is the weighted mean of the eight criteria, scaled to 0–1. Time and tokens come from Hermes' own session database.

| configuration | reports | quality (mean, min–max) | time per report, s | tokens per report | words |
|---|---|---|---|---|---|
| team of 4 (glm-5.3) | 1 **[N=2 PENDING]** | 0.88 | ≥1,337 (see below) | 599,515 | 5,973 |
| glm-5.3, single | 3 | 0.86 (0.82–0.89) | 214 (203–230) | 172,372 | 5,210 |
| flint-v1.1 | 2 | 0.74 (0.61–0.86) | 1,160 (666–1,654) | 508,724 | 3,196 |
| nemotron-3.5-lightning | 3 | 0.69 (0.68–0.71) | 203 (153–244) | 144,375 | 4,566 |

![Quality by model](../results/quality_by_model.png)
![Criteria by model](../results/criteria_by_model.png)
![Time and tokens](../results/time_and_tokens.png)

### 3.1 Quality differences between models

- **glm-5.3 is the strongest single agent** (0.86). It scores 4.0 on link validity, structure and organisation specificity and is the most consistent across repetitions on accuracy (the same score three times).
- **nemotron-3.5-lightning is fast and cheap but the least reliable on identifiers and numbers.** Of 30 checked claims 16 were fully supported, 7 partly, 5 unsupported and 2 contradicted, against 22 / 7 / 1 / 0 for glm-5.3. Typical errors: ATT&CK IDs paired with wrong technique names (for example T1570 described as "via RDP"), ATLAS IDs given invented names (AML.T0012 is *Valid Accounts*, not model exfiltration), statistics attributed to the wrong edition of a sector report, and up to four ATT&CK IDs per report that do not exist in v20.1. Its quality is 0.69 despite a long, well-structured text.
- **flint-v1.1 is thorough in sourcing but slow and shallow on ATT&CK.** One report used about 770k tokens and 1,654 s; its ATT&CK mapping names only 6–7 valid techniques in 4–5 tactics (glm-5.3: 17–20 techniques, 11–13 tactics). The two flint reports differ strongly (0.86 and 0.61), so with N=2 no stable ranking against glm-5.3 is possible.
- **Accuracy is the weak spot of every model.** Across all 90 checked claims, 57 (63%) were fully supported. No model invented a source that does not exist (link validity 3.0–4.0 for all), but all of them attach plausible numbers or identifiers to the wrong source or edition. Link validity therefore says little about accuracy.

### 3.2 Single agent versus team

- On the scored criteria the team report (0.88) is level with the best single-agent runs (0.82–0.89). With one team report this difference is **not** a finding. **[PENDING: second repetition]**
- Where the team differs: it scored 4 on source coverage, actionability, organisation specificity and epistemic honesty (glm-5.3 alone: 3.67, 3.67, 4.0, 3.67), and 3 on ATT&CK depth (2.67). Its report contains 18 UNVERIFIED and 3 ASSESSMENT labels and records a source discrepancy (EUR 197,000 versus 200,000). It also covers the May 2026 incident affecting UM (Canvas supplier breach); 3 of the 8 single-agent reports mention it too (glm-5.3 1 of 3, nemotron-3.5-lightning 2 of 3, flint-v1.1 0 of 2), so this is not a reliable difference. A dedicated collector phase and the critic's review are plausible reasons for the team's richer sourcing, but the experiment cannot separate that from chance.
- Where the team costs more: 3.5 times the tokens of a single glm-5.3 report (599,515 against 172,372). Active working time was at least 1,337 s (six times a single report). A further 8,959 s were spent in worker runs that ended with a provider error after doing real work, so the true time lies between 1,337 s and about 10,300 s. These figures are not comparable with the single-agent times without that caveat.
- **Reliability is the largest practical difference.** The single agents needed no manual help. The team needed four manual interventions: the analyst task had to be recreated, the analyst and critic could not close their tasks after a provider error, and one worker was lost in a VM restart. The collaboration mechanism (Kanban dispatching, retries, workspace hand-over) works, but on free providers a pipeline of dependent steps fails more often than a single call.

### 3.3 ATT&CK content

![ATT&CK techniques named by all models](../results/attack_matrix_all.png)
![Techniques per tactic and model](../results/techniques_per_tactic.png)

Across all reports 65 distinct techniques are named. The most frequently named are data encrypted for impact (T1486, in 9 of 9 reports), inhibit system recovery (T1490, 8 of 9), spearphishing link and attachment (T1566.002 and T1566.001, 7 and 6 of 9), and exploitation for privilege escalation and of public-facing applications (T1068 and T1190, 5 of 9 each). These match UM's documented 2019 ransomware incident, which all reports use as the main case. The combined risk layer is limited by missing defence data: only 16 of the 65 techniques have any defence evidence, so the risk values mostly reflect how often reports name a technique and not UM's actual exposure. The ATLAS (AI) techniques that several reports add are the least reliable part: IDs and names often do not match the MITRE ATLAS data.

### 3.4 Availability of free models

Of the six models tried, three produced complete reports. The others failed for provider reasons (HTTP 429 on every attempt, HTTP 400 degraded). The 50-requests-per-day cap on all free models meant that one team repetition (64 API calls) does not fit into a single day. For a study on a free tier, completion rate and operator effort are results in themselves.

## 4. Conclusions (draft)

1. With an identical prompt and tools, models differ more in *correctness of details* (identifiers, numbers, edition of the cited source) than in structure or style. All three models produced well-structured reports with working links.
2. The strongest single model here (glm-5.3) combines accuracy with consistency; the cheapest and fastest (nemotron-3.5-lightning) saves time and tokens at the price of the most factual errors, including two claims contradicted by the official source.
3. A four-role team did not make the report measurably better than the best single agent (0.88 against 0.82–0.89 on one report), but it produced the richest sourcing, the most explicit uncertainty labelling and the most current UM-specific incident, at 3.5 times the tokens, a longer and less predictable run time and considerably more operator effort. Whether the gain is real needs the second repetition. **[PENDING]**
4. Automatic metrics (link validity, structure) do not predict accuracy; a manual or LLM-assisted spot check of claims was needed to see the differences between models.
5. For a real threat-intelligence team the reports are good drafts, not finished products: every report contained claims that a checker would have to correct, and the ATT&CK mapping needs an automatic validation step against the official dataset.

## 5. Limitations

- **Small samples.** Two to three reports per model and one or two team reports; differences smaller than the min–max range are noise. No statistical tests were run.
- **One organisation, one prompt, one week.** Web content and free models change quickly; results may not transfer. Runs were within three days to limit drift.
- **LLM-assisted scoring** (see section 2): possible self-preference or systematic bias towards the scorer's own style; the consistency check and any human spot-check reduce but do not remove this.
- **Accuracy is a sample** of ten claims per report, stratified by statistics, incidents and ATT&CK mappings; claims whose only cited source was a UM domain could not be checked directly and were scored neutral (partially supported).
- **Free-tier artefacts.** Provider errors, rate limits and a model that was silently unavailable affect time, tokens and completion rate. Time of the team is a lower bound; four team interventions are counted but not timed.
- **The rubric weights are the author's proposal.** They were fixed before scoring and not changed afterwards; the equal-weights mean (also reported) gives the same order of models.
- **Models share a vendor in the team experiment** (glm-5.3 for all roles); mixed-model teams were not tested.
- **Defence data is almost entirely missing**, so the risk layer is indicative only.

## 6. Reproducibility

Everything is in the repository: frozen prompt and brief, rubric, model list with exact IDs, run scripts, raw reports, per-run metrics (`runs/results.csv`), blinded copies, scoring files, ATT&CK layers, charts and a lab notebook with all decisions and deviations (`notes/lab-notebook.md`). Hermes version, prompt hash and run date are stored with every run. API keys were never written to the repository.
