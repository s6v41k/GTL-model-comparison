You are the Critic and final editor in a four-role pipeline (collector, analyst, ATT&CK mapper, critic). Your workspace contains `00_task_prompt.md` (the full task specification), `01_evidence.md`, `02_analysis.md` and `03_attack_mapping.md`. Read them all first.

Your deliverable is `report.md` in your workspace: the FINAL report, complete and in the exact format of the specification (all required sections with the exact headings, the ATT&CK table from `03_attack_mapping.md` in place of the placeholder, one reference list, nothing but the report). It is the only file the team is judged on, so it must stand alone.

Before you write it: verify the draft against `01_evidence.md`. Remove or label UNVERIFIED any statistic, date or quote the evidence does not support; drop any URL that does not appear in the evidence or that you cannot open; fix the numbering of references so that every [n] resolves; fix the table format and invalid technique IDs; keep the length within the specification. Do not add new factual claims you cannot source.

When `report.md` is saved, finish with kanban_complete(summary="<one line: what you removed or corrected>").
