## 8. MITRE ATT&CK Mapping

**Matrix and version:** MITRE ATT&CK for Enterprise (matrix: Enterprise; source: attack.mitre.org, website v20.1, pages accessed 2026-12-23). Every technique ID and name below was checked against the official ATT&CK technique pages (and, for Clop/TA505-related rows, against the ATT&CK software and group pages [19][20][21]).

Rows are tied to the scenarios from section 5 (S1–S8) and to the collector's numbered references. Where the 2019 UM incident itself evidences a technique, the reference is the source documenting that step of the attack chain.

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.001 | Phishing: Spearphishing Attachment | S1, S3 | [1][4][5][21] |
| Initial Access | T1190 | Exploit Public-Facing Application | S2, S4 | [18][22] |
| Initial Access / Persistence / Privilege Escalation / Stealth | T1078 | Valid Accounts | S1, S2, S3 | [1][12][13] |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation | S1 | [1][5] |
| Credential Access | T1555 | Credentials from Password Stores | S3 | [13][14] |
| Discovery | T1087 | Account Discovery | S1 | [1][19] |
| Discovery | T1016 | System Network Configuration Discovery | S1 | [1] |
| Collection | T1005 | Data from Local System | S2 | [2][17] |
| Execution | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | S1 | [20] |
| Impact | T1486 | Data Encrypted for Impact | S1 | [1][19][20] |
| Impact | T1490 | Inhibit System Recovery | S1 | [1][8][20] |
| Impact | T1498 | Network Denial of Service | S5 | [13][14] |

**Row rationale (tied to the analyst's scenarios):**

- **T1566.001 (S1, S3):** the documented 2019 initial-access vector — two phishing emails opened on two workstations on 15–16 October 2019 [1][4][5] — and the recurring bulk/targeted credential phishing in S3 [21].
- **T1190 (S2, S4):** S4's exploitation of internet-facing edge/VPN/remote-access infrastructure (Ivanti KEV entries, UNC5221 exploitation of CVE-2025-22457 [22]); also the VPN/edge-device access path in S2's state-actor espionage, consistent with ENISA's record of initial access brokers trading "low-cost, high-volume VPN and RDP access" [13] and the Salt Typhoon scanning of TU Delft [18].
- **T1078 (S1, S2, S3):** the 2019 attacker collected "usernames and passwords of multiple accounts" and operated with them undetected for ten weeks [1]; S2's stolen federated credentials [2][17]; S3's compromised-credential vector (21% of higher-ed attacks per Sophos [12]) and infostealer-derived credentials [13].
- **T1068 (S1):** on 21 November 2019 the attacker "using a server with missing security updates, managed to obtain full rights within the Client's infrastructure" [1][5].
- **T1555 (S3):** infostealers — named by SURF as a top Dutch education threat [14] and by ENISA as part of 87.3% of recorded criminal intrusions [13] — steal stored credentials, which is the S3 mechanism.
- **T1087 (S1):** Fox-IT found traces that the attacker collected usernames and passwords of multiple accounts [1]; Account Discovery is also listed for TA505 [19].
- **T1016 (S1):** traces show the attacker collected network topology and architecture information [1].
- **T1005 (S2):** the espionage end-goal of S2 — collecting research data, datasets and literature-access material from compromised hosts at Dutch knowledge institutions [2][17]. (In the 2019 case itself, Fox-IT found no traces of bulk data collection within scope, though it could not exclude data viewing/theft [2][3] — this row is grounded in S2, not in a completed exfiltration at UM.)
- **T1059.003 (S1):** Clop (S0611) executes via the Windows command shell (cmd.exe) [20].
- **T1486 (S1):** Clop encrypted 267 Windows servers with AES/RSA/RC4 and the ".clop" extension on 23 December 2019 [1][19][20].
- **T1490 (S1):** the attacker encrypted online backup snapshots of critical systems [1][8]; Clop is documented on the T1490 page as deleting volume shadow copies and disabling recovery options via bcdedit [20].
- **T1498 (S5):** the DDoS/hacktivist disruption scenario — DDoS is a top-three Dutch education threat [14] and the dominant hacktivist tool in the EU [13].

**Deliberate exclusions.** No exfiltration-technique row (e.g., T1041 or T1567) is included: Fox-IT found no traces of bulk data theft within the scope of the 2019 investigation [2][3], and the espionage scenario S2 is evidenced at intent level but not at a documented exfiltration method at UM. No Lateral Movement technique row (e.g., T1021) is included: the 2019 sources document that "several servers" were compromised over ten weeks [1] but do not record the specific lateral-movement mechanism, and adding one would be inference rather than evidence. S6 (AI-enabled attacks) is covered by T1566.001/T1566 — AI changes the effectiveness of phishing, not the technique; S7 (insider knowledge transfer) and S8 (regulatory compliance) have no ATT&CK technique because the collected evidence does not document a specific technical method for either at UM.

### MITRE ATLAS (AI-system threats)

The specification allows a second table with MITRE ATLAS technique IDs (`AML.T…`) if AI-system threats apply. The collector found **no MITRE ATLAS case studies tied to universities or to UM**, and no public evidence of AI systems at UM beyond general usage (evidence gap recorded in 01_evidence.md; echoed in the analyst's S6, where the AI-target side is rated Low/UNVERIFIED and supported only by SURF's general 2025 assessment [14]). Per the mapping rules — no technique without a plausible, evidenced path — no ATLAS table is included. The AI-enabled *attack* side of S6 (AI-crafted phishing) maps onto the ATT&CK table above (T1566.001) rather than onto ATLAS, since it concerns attacks facilitated by AI, not attacks on AI systems. If future evidence emerges (PIR 7), an ATLAS table should be added in a future edition of this report.
