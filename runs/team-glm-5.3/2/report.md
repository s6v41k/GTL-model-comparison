# Generic Threat Landscape — Maastricht University (UM)

## 1. Executive Summary

Maastricht University (UM) is a mid-sized Dutch public research university (22,933 students and €704M revenue in 2025) [9] whose defining threat event is the December 2019 Clop ransomware attack: phishing-delivered access in mid-October 2019, ten weeks of undetected activity, encryption of 267 Windows servers, ended by a 30-bitcoin ransom payment [1][2][5][6]. That incident remains the best-documented evidence of what threatens UM specifically: ransomware entering through phishing and unpatched servers and exploiting weak segmentation and shared admin credentials [1][2].

The current landscape is broader. Ransomware is still the most impactful EU threat [13] and the top education-sector breach pattern [11]; Dutch intelligence assesses that state actors (China foremost, then Russia, Iran, North Korea) actively target Dutch knowledge institutions for research and know-how [17][18]; and the sector body SURF names DDoS, infostealers/ransomware, phishing and AI-enabled attacks as the dominant 2025 threats to Dutch higher education [14]. UM's federated, cloud-heavy public footprint (ADFS/SURFconext, Microsoft 365, Canvas, remote desktop) [23] exposes it to edge-device exploitation of the kind tracked in CISA's KEV catalog [22].

The most important strategic decisions are: (1) whether UM's 2019-era commitments — 24/7 SOC, segmentation, offline backups, separated admin accounts [1][8] — are verifiably sustained in 2026 (UNVERIFIED); (2) preparation for NIS2 obligations under the Dutch Cyberbeveiligingswet, in force since 15 August 2026 [15][16]; and (3) defending research data and knowledge against state espionage. Overall confidence is Medium-High for the 2019 baseline and sector statistics, and Low for UM's current internal posture.

## 2. Scope, Assumptions and Method

**Included.** Publicly documented incidents at UM (the 2019 ransomware event, its forensic and regulatory record), UM's publicly known organization profile and technology footprint, sector statistics (Verizon DBIR 2025, Sophos 2025, ENISA ETL 2025), Dutch national and sector threat assessments (NCSC/AIVD/NCTV, SURF), the Dutch regulatory context (GDPR, NIS2/Cyberbeveiligingswet), and selected ATT&CK/KEV technical grounding.

**Excluded.** Any scanning, probing or interaction with UM systems (per task rules); internal UM security posture (not public); vulnerability assessment of specific UM hosts; faculty-specific or financial-aid details beyond what public sources state.

**Time window.** Evidence spans December 2019 (incident) to December 2026 (access dates), with statistics from 2024–2025 reporting cycles (DBIR sample period Nov 2023–Oct 2024 [11]; Sophos 2025 [12]; ENISA ETL 2025 [13]; SURF 2025 [14]). The regulatory outlook extends to expected designation in March 2027 and the duty-of-care horizon ~2029–2030 [15][16].

**Tools and method.** This report is built from a collector-prepared evidence file of 23 numbered sources [1]–[23], all gathered via web search and page extraction in this session; the analyst and critic used no additional live web fetches and added no new references. Facts carry numbered citations; the authors' own judgements are labelled ASSESSMENT with a confidence level; claims the evidence cannot back are labelled UNVERIFIED.

**Assumptions.** (a) UM's publicly described 2019 infrastructure (1,647 servers, 7,307 workstations [1]) is of the same order today, modernized but not fundamentally smaller. (b) UM remains a funded university and will be designated an "important entity" under the Cyberbeveiligingswet as planned [15][16]. (c) No publicly reported post-2019 major incident at UM means none occurred at comparable severity — this is weakly supported (absence of evidence only; see section 11).

## 3. Organization Profile and Critical Assets

**Business context.** UM is a public research university in Maastricht, Limburg, Netherlands, with a strongly international population: 22,933 enrolled students (2025), 61% foreign students, 128 student nationalities, 2,728 FTE academic and 2,054 FTE support staff, 437 PhD degrees and €704M total revenue in 2025, of which €427M government funding [9][10]. This scale is comparable to the 2019 attack era (then ~18,000 students and ~4,500 employees per press reporting [5]).

**What attackers want.**
- *Personal data:* student and staff records (22,933 students plus staff and 69,960 alumni in the Netherlands [9]) — relevant to GDPR exposure and financially motivated data theft. DBIR education-sector breaches compromise Personal data in 58% of cases [11].
- *Credentials:* UM accounts federated through SURFconext/eduGAIN via an ADFS identity provider [23] — a single compromised credential can reach not only UM services but, via federated single sign-on, partner services; the Dutch Inspectorate noted state actors seeking "login data for scientific literature" at Dutch institutions [2].
- *Research data and intellectual property:* research datasets (including DataverseNL research data hosting [23]) and the knowledge itself. Dutch intelligence assesses state actors run "large-scale (digital) activities to acquire knowledge in the Netherlands" against knowledge institutions, with China the greatest threat and Iran showing "far-reaching interest in Dutch technical universities" [17].
- *Continuity of teaching and research:* exams, salary payments, the learning management system — the 2019 attack endangered exactly these, and the ransom was paid partly to avoid delaying exams and salary payments [5]. ENISA and the Dutch regulator both note that education/research disruption cascades into society [13][16].

**Regulatory context.** GDPR (AVG) measures were taken in 2018–19 [1]. The Dutch Cyberbeveiligingswet, implementing NIS2, entered into force 15 August 2026; funded higher education is expected to be formally designated in March 2027, with NCSC registration and significant-incident reporting obligations expected from 1 April 2027 and the security duty of care three years after designation [15][16]. As of November 2026, 44 of 54 funded universities and hogescholen had registered with the NCSC portal [16] — whether UM is among them is UNVERIFIED from this evidence.

**Publicly known technology footprint.** UM's 2019 estate was 1,647 Linux/Windows servers and 7,307 workstations, with ~100,000 updates/year to process [1]. Publicly known current services (from UM ICTS pages [23]): Microsoft 365/Office 365, Teams/OneDrive, SURFdrive/SURFfilesender, Student Desktop Anywhere remote desktop, Canvas LMS (Instructure tenant), an ADFS identity provider federated via SURFconext into eduGAIN, DataverseNL for research data, Elsevier Pure CRIS, and self-hosted GitLab [23]. The Windows server estate remains a known target class — in 2019, 267 Windows servers of the domain were encrypted [1][5]. Edge/VPN remote-access infrastructure of the kind UM runs (SDA, federated access) matches the intrusion surface highlighted in CISA KEV additions for edge devices [22].

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to this organization | MITRE ATT&CK Group ID (if any) | Reference |
|---|---|---|---|---|---|
| TA505 | Cybercrime group (active since ≥2014, Russia-nexus per press) | Financial (ransomware) | Linked by press and MITRE to Clop, the ransomware that hit UM in Dec 2019; uses spearphishing (T1566.001/.002) and ransomware (T1486), exactly the UM chain. Formal attribution of the UM attack to TA505 could not be confirmed from primary sources (UNVERIFIED). | G0092 | [5][19][20][6] |
| Clop operators / RaaS ecosystem | Ransomware-as-a-Service operators and affiliates | Financial | Clop (S0611, first seen Feb 2019) targeted education among other sectors; ENISA 2025 records RaaS proliferation and initial access brokers lowering entry barriers across the EU. | — (software S0611; group G0092) | [7][13][20] |
| China-nexus state actors | State-sponsored | Espionage, knowledge acquisition | "China poses the greatest threat to Dutch knowledge security"; Dutch knowledge institutions explicitly targeted [17]. The Dutch national assessment records Salt Typhoon scanning TU Delft (unsuccessfully), showing universities are in scope for state tooling [18]. | — | [17][18] |
| Iran-nexus state actors | State-sponsored | Espionage, credential/literature access | "Far-reaching interest in Dutch technical universities"; digital espionage against universities for educational material and scientific-literature logins [17]; the UM Inspectorate report records the same Iranian activity against Dutch higher education [2]. | — | [2][17] |
| Russia / DPRK state programs | State-sponsored | Espionage, sabotage | Offensive cyber programs targeting Dutch interests; sabotage assessed as potentially the highest-impact threat to Dutch society; relevant to a university as critical-research and societal infrastructure [18]. | — | [18] |
| Opportunistic commodity criminals (phishers, infostealer operators, DDoS-for-hire, hacktivists) | Cybercrime / hacktivism | Financial, disruption, attention | SURF names DDoS, infostealers and phishing as the most relevant threats to Dutch education in 2025 [14]; ENISA records hacktivist DDoS (NoName057(16) responsible for over 60% of claims) against EU public-facing sectors [13]; UM itself reported blocking thousands of attack attempts daily in 2019 [1]. | — | [1][13][14] |
| Insiders / foreign-influence insiders | Insider (state-coerced or ideologically motivated) | Knowledge transfer | DBSA 2 flags foreign students/researchers with scholarship return obligations and academic collaboration as knowledge-transfer channels relevant to Dutch knowledge security [17]. DBIR education sector: 38% internal actors [11]. | — | [11][17] |

## 5. Top Threat Scenarios

**S1 — Ransomware with multi-week dwell via phishing and unpatched servers (repeat of the 2019 pattern).**
Description: an employee opens a phishing mail (T1566.001), credential-stealing malware or manual exploitation follows; the attacker moves laterally, escalates on an unpatched server to domain-admin level, discovers the network topology and account credentials, then deploys ransomware broadly and hits online backup snapshots.
Likelihood: **High** — this is not a hypothetical but UM's own documented experience: two phishing mails opened 15–16 October 2019, admin rights via an unpatched server on 21 November, Clop on 267 Windows servers on 23 December, online backups of critical systems encrypted [1][2][4][5]. Sophos 2025 shows exploited vulnerabilities (35%) and malicious email (24%) as the top higher-education attack causes [12], and the DBIR names System Intrusion the top education pattern [11]. Ransomware remains the most impactful EU threat [13] and a top Dutch education threat per SURF [14].
Impact: **Severe** — full domain encryption halted education and research for days and would have meant months of recovery without payment [2]; encrypted systems included mail, file and research-data servers and backup servers [6]; 58% of higher-ed ransomware victims suffer data encryption and a third of those also exfiltration [12].
Evidence: [1][2][4][5][6][8][11][12][13][14][19][20].

**S2 — State-sponsored espionage against research data and knowledge.**
Description: a state-nexus actor (China, Russia, Iran per Dutch assessments) gains access via stolen federated credentials, VPN/edge-device exploitation, or an insider channel, and quietly exfiltrates research data, datasets, IP or literature access rather than disrupting.
Likelihood: **Medium-High** — Dutch intelligence explicitly states Dutch knowledge institutions and scientists are being targeted at scale, with China the greatest threat and Iran focused on technical universities [17]; the Inspectorate's UM report independently records Iranian state hackers seeking educational material and literature logins at Dutch higher-education institutions [2]; NCSC assesses four state actors run offensive programs against Dutch interests [18]. ASSESSMENT (High confidence that the intent is real; Medium confidence that UM specifically is a priority target — UM is research-intensive but not a "technical university" in the TU-Delft sense).
Impact: **High and chronic** — loss of research value, IP and competitive funding position; GDPR consequences if personal research data is taken; largely invisible in the short term. Note the 2019 attacker collected topology, usernames and passwords, but Fox-IT found no traces of bulk data theft within the scope of the investigation — while not excluding it [1][3].
Evidence: [1][2][3][17][18].

**S3 — Credential phishing and infostealer-driven account compromise across the federated estate.**
Description: bulk or targeted phishing (T1566) harvests UM credentials; infostealers on endpoints capture stored credentials and session tokens; because UM accounts federate via ADFS/SURFconext/eduGAIN to cloud services (M365, Canvas, SURFdrive), one credential yields wide reach; attackers monetize access or use it as a foothold.
Likelihood: **High** — phishing is a constant: UM reported ~20% of users open phishing mails (UM-cited research, 2019) [1]; Sophos puts compromised credentials at 21% of higher-ed attacks [12]; credentials are among the compromised data classes in DBIR education breaches [11]; infostealers are a top Dutch education threat [14]; ENISA ties infostealers into 87.3% of recorded criminal intrusions together with ransomware and banking trojans [13]. UM offers MFA [23], which mitigates — deployment breadth across all services is UNVERIFIED.
Impact: **Medium-High** — account takeover, mail fraud, research-data and personal-data access, pivot into S1/S2.
Evidence: [1][11][12][13][14][23].

**S4 — Exploitation of internet-facing edge/VPN/remote-access infrastructure.**
Description: attackers exploit a known-exploited vulnerability in UM's remote-access gateways or identity infrastructure (Student Desktop Anywhere, VPN, ADFS) to gain initial access, mirroring the unpatched-server escalation of 2019.
Likelihood: **Medium** — edge devices are a preferred intrusion point: CISA added Ivanti CVE-2025-0282 and CVE-2025-22457 to KEV on evidence of active exploitation; Ivanti is the most-KEV-listed edge-device vendor since 2024; UNC5221 (China-nexus) exploited one from mid-March 2025 [22]. UM runs remote desktop and federated access [23]. ASSESSMENT (Medium confidence: UM's specific edge vendors are not fully public; the vulnerability class is well evidenced).
Impact: **High** — direct pre-auth foothold bypassing the human layer; the 2019 lesson was precisely that one unpatched server gave domain-wide rights [1][5].
Evidence: [1][5][22][23].

**S5 — DDoS and hacktivist disruption of public services.**
Description: DDoS attacks (commodity or hacktivist, e.g. NoName057(16)-style) knock out the student portal, websites or remote access during exams or enrollment periods.
Likelihood: **Medium** — DDoS is one of the three most relevant Dutch education threats per SURF 2025 [14]; EU public-adjacent sectors are heavily hit by low-impact DDoS claims, over 60% attributed to NoName057(16) [13]; UM's public-facing services and national profile make it a plausible target. No public DDoS incident at UM was found (UNVERIFIED).
Impact: **Low-Medium** — disruption without breach; costly during critical academic periods.
Evidence: [13][14].

**S6 — AI-enabled attacks and threats to UM's own AI systems.**
Description: attackers use AI to make phishing easier, more effective and more efficient — SURF calls AI a "tipping point" in the Dutch education threat landscape [14] — and, prospectively, target UM's own AI systems and research (prompt injection, data poisoning, model theft).
Likelihood: **Medium for AI-enabled attacks on UM** (supported by [14]); **Low/UNVERIFIED for attacks on UM's own AI systems** — the collector found no MITRE ATLAS case studies tied to universities, and no evidence of AI systems at UM beyond general usage. ASSESSMENT (Low confidence on the AI-target side).
Impact: **Medium** — better-targeted phishing raises S1/S3 likelihood; AI-system compromise could damage research integrity.
Evidence: [14] (AI-enabled attack side only; AI-target side UNVERIFIED).

**S7 — Insider-enabled knowledge transfer or data loss.**
Description: a student, staff member or externally funded researcher transfers research results or personal data contrary to policy, wittingly or under foreign-sponsorship pressure.
Likelihood: **Medium** — DBSA 2 explicitly flags foreign scholarship return obligations and academic collaboration as knowledge-security channels for Dutch institutions [17]; DBIR education shows internal actors in 38% of breaches [11]. No UM-specific insider case is public (UNVERIFIED).
Impact: **Medium-High** — strategic knowledge loss and regulatory exposure, hard to detect.
Evidence: [11][17].

**S8 — Data-loss/compliance incident under the new NIS2/Cyberbeveiligingswet regime.**
Description: any of S1–S4 occurs and UM fails to meet the new obligations (NCSC registration, significant-incident reporting, duty of care), converting a technical incident into a supervisory and reputational event.
Likelihood: **Medium** — obligations are new: law in force 15 August 2026, registration/reporting expected 1 April 2027, duty of care ~36 months after designation [15][16]; sector registration stood at 44/54 in November 2026 [16]. Whether UM has registered is UNVERIFIED.
Impact: **Medium** — regulatory enforcement, publication and liability on top of the incident itself.
Evidence: [15][16].

## 6. Sector Statistics and Trends

- **Verizon DBIR 2025** (published April 2025; sample period Nov 2023–Oct 2024; over 12,000 breaches analyzed; figures from the Educational Services sector section of the executive summary): Educational Services — 1,075 incidents, 851 with confirmed data disclosure; System Intrusion, Miscellaneous Errors and Social Engineering represent 80% of breaches; actors External 62% / Internal 38%; motives Financial 88% / Espionage 18%; data compromised Personal 58%, Internal 49%, Other 35%, Credentials 12%. "System Intrusion is far and away the top pattern, and it is driven by financially motivated External actors." Global ransomware appeared in 44% of breaches (up from 32%); median ransom paid $115,000; 64% of victim organizations did not pay [11].
- **Sophos State of Ransomware in Education 2025** (vendor survey; vendor bias noted; higher-education section): higher-ed root causes — exploited vulnerabilities 35%, malicious email 24% (up from 21%), compromised credentials 21%; data-encryption rate 58% (four-year low, down from 77%); 33% of victims with encrypted data also had exfiltration; median ransom demanded fell $3.55M → $697K, median paid $4.41M → $463K; average recovery cost fell 77% from $4.02M to $0.90M; 59% recovered within a week; only 47% of victims used backups [12].
- **ENISA Threat Landscape 2025** (published October/November 2025; ransomware and threat-actor sections): ransomware "remains the most impactful threat in the EU" despite a reported 11% decrease; ransomware + banking trojans + infostealers account for 87.3% of recorded intrusions; 68.6% of intrusions led to data breaches leaked on criminal forums; 82 ransomware variants seen against EU organizations (Akira 11.6%, SafePay 10.1%, Qilin 7.5%); RaaS and initial access brokers lower barriers, trading "low-cost, high-volume VPN and RDP access"; public administration is the most targeted EU sector (≈38%), dominated by hacktivist DDoS; education appears among the targeted sectors in the sector breakdown (exact share not captured from the PDF) [13].
- **SURF Cyber Threat Assessment education & research 2025** (October 2025, Dutch): "DDoS, malware (infostealers, ransomware) en phishing zijn en blijven de meest relevante dreigingen" (DDoS, malware including infostealers/ransomware, and phishing remain the most relevant threats) for Dutch education/research; IoT devices under-maintained; AI has created a tipping point making attacks easier, more effective and more efficient; quantum-decryption risk and digital-sovereignty dependence flagged as forward-looking concerns [14].
- **Dutch national context**: CSAN 2025 (NCSC with AIVD/MIVD, document dated 2 December 2025): Russia, China, Iran and North Korea run offensive cyber programs against Dutch interests; sabotage potentially the greatest societal impact; TU Delft was (unsuccessfully) scanned by Salt Typhoon [18]. DBSA 2 (November 2022): China the greatest threat to Dutch knowledge security; Iran's far-reaching interest in Dutch technical universities [17]. The 2019 UM regulator report cited a then-recent Iranian state-hacking campaign against Dutch higher-education institutions and a 2018 CBS figure of 1.2 million individual victims of digital crime in the Netherlands [2].

**Trend read** (ASSESSMENT, Medium confidence): sector statistics and national assessments are mutually consistent — education is structurally a System Intrusion / ransomware / phishing target with a meaningful espionage overlay, and the EU trend toward lower ransom demands but persistent exfiltration-extortion keeps the sector's risk profile high even as per-incident costs fall.

## 7. Relevant Public Incidents

**Maastricht University, December 2019 — Clop ransomware (the anchor case).**
- **Date:** phishing emails opened 15–16 October 2019; domain-admin escalation 21 November 2019; ransomware deployed 23 December 2019; ransom paid 30 December 2019 [1][5][7].
- **What happened:** two phishing emails opened on two workstations gave initial access; over ~10 weeks the attacker compromised several servers, exploited one with missing security updates to gain full rights within UM's infrastructure, and collected topology data, usernames and passwords [1], then deployed Clop on 267 Windows servers of a 1,647-server / 7,307-workstation estate, including mail and file servers with research data and backup servers [1][6][7]. UM's CERT shut down the network on detection around 22:30 on 23 December; SURF, NCSC and the police High Tech Crime Team engaged; the CISO negotiated via his private email, validated decryption with test files, and paid 30 BTC (~€197K–220K; exact conversion UNVERIFIED, see section 11) [5][6][7][8].
- **Techniques:** spearphishing attachment (T1566.001) → credential/access foothold → exploitation of an unpatched server for privilege escalation → account and network discovery → data-encrypted-for-impact (Clop, T1486) with AES/RSA/RC4 and the ".clop" extension, and command-shell execution [19][20][21].
- **Outcome:** days of outage; the Inspectorate judged crisis management adequate and the danger to education/research limited by adequate intervention; self-recovery would have cost "many times" the ransom and could have taken months [2]. Fox-IT found no traces of bulk data theft within the scope of the investigation but could not exclude data viewing/theft [2][3]. Before the attack, ransomware was not on UM's incident plans; "there was no overall view or oversight of the IT organisation"; follow-up after the phishing emails was insufficient [2]. Post-incident: segmentation, 24/7 SOC (two staff started a week early, on 23–24 December [8]), CMDB, offline and online backups for every critical system, awareness campaigns, admin-account separation [1][8].
- **Reference:** [1][2][4][5][6][7][8].

**Comparable-organization case — TU Delft scanned by Salt Typhoon (2025, per CSAN 2025).** The Dutch national assessment confirms a Chinese-nexus state actor scanned Delft University of Technology without an actual attack — direct evidence that Dutch universities are enumerated by state tooling [18].

**Sector backdrop — Iranian state hackers vs. Dutch higher education (2019–20).** The Inspectorate's UM report records that Iranian state hackers sought educational material and literature logins at various Dutch higher-education institutions around the time of its inquiry [2], corroborated by national intelligence assessments [17].

## 8. MITRE ATT&CK Mapping

**Matrix and version:** MITRE ATT&CK for Enterprise (matrix: Enterprise; source: attack.mitre.org, website v20.1, pages accessed 2026-12-23). Every technique ID and name below was checked against the official ATT&CK technique pages (and, for Clop/TA505-related rows, against the ATT&CK software and group pages [19][20][21]). Rows are tied to the scenarios from section 5 (S1–S8) and to the numbered references; where the 2019 UM incident itself evidences a technique, the reference is the source documenting that step of the attack chain.

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.001 | Phishing: Spearphishing Attachment | S1, S3 | [1][4][5][21] |
| Initial Access | T1190 | Exploit Public-Facing Application | S2, S4 | [18][22] |
| Initial Access / Persistence / Privilege Escalation / Defense Evasion | T1078 | Valid Accounts | S1, S2, S3 | [1][12][13] |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation | S1 | [1][5] |
| Credential Access | T1555 | Credentials from Password Stores | S3 | [13][14] |
| Discovery | T1087 | Account Discovery | S1 | [1][19] |
| Discovery | T1016 | System Network Configuration Discovery | S1 | [1] |
| Collection | T1005 | Data from Local System | S2 | [2][17] |
| Execution | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | S1 | [20] |
| Impact | T1486 | Data Encrypted for Impact | S1 | [1][19][20] |
| Impact | T1490 | Inhibit System Recovery | S1 | [1][8][20] |
| Impact | T1498 | Network Denial of Service | S5 | [13][14] |

**Row rationale (tied to the scenarios):**

- **T1566.001 (S1, S3):** the documented 2019 initial-access vector — two phishing emails opened on two workstations on 15–16 October 2019 [1][4][5] — and the recurring bulk/targeted credential phishing in S3 [21].
- **T1190 (S2, S4):** S4's exploitation of internet-facing edge/VPN/remote-access infrastructure (Ivanti KEV entries, UNC5221 exploitation of CVE-2025-22457 [22]); also the VPN/edge-device access path in S2's state-actor espionage, consistent with ENISA's record of initial access brokers trading "low-cost, high-volume VPN and RDP access" [13] and the Salt Typhoon scanning of TU Delft [18].
- **T1078 (S1, S2, S3):** the 2019 attacker collected "usernames and passwords of multiple accounts" and operated undetected for ten weeks [1]; S2's stolen federated credentials [2][17]; S3's compromised-credential vector (21% of higher-ed attacks per Sophos [12]) and infostealer-derived credentials [13].
- **T1068 (S1):** on 21 November 2019 the attacker "using a server with missing security updates, managed to obtain full rights within the Client's infrastructure" [1][5].
- **T1555 (S3):** infostealers — named by SURF as a top Dutch education threat [14] and by ENISA as part of 87.3% of recorded criminal intrusions [13] — steal stored credentials, which is the S3 mechanism.
- **T1087 (S1):** Fox-IT found traces that the attacker collected usernames and passwords of multiple accounts [1]; Account Discovery is also listed for TA505 [19].
- **T1016 (S1):** traces show the attacker collected network topology and architecture information [1].
- **T1005 (S2):** the espionage end-goal of S2 — collecting research data, datasets and literature-access material from compromised hosts at Dutch knowledge institutions [2][17]. (In the 2019 case itself, Fox-IT found no traces of bulk data collection within scope, though it could not exclude data viewing/theft [2][3] — this row is grounded in S2, not in a completed exfiltration at UM.)
- **T1059.003 (S1):** Clop (S0611) executes via the Windows command shell (cmd.exe) [20].
- **T1486 (S1):** Clop encrypted 267 Windows servers with AES/RSA/RC4 and the ".clop" extension on 23 December 2019 [1][19][20].
- **T1490 (S1):** the attacker encrypted online backup snapshots of critical systems [1][8]; Clop is documented on the T1490 page as deleting volume shadow copies and disabling recovery options [20].
- **T1498 (S5):** the DDoS/hacktivist disruption scenario — DDoS is a top-three Dutch education threat [14] and the dominant hacktivist tool in the EU [13].

**Deliberate exclusions.** No exfiltration-technique row (e.g., T1041 or T1567) is included: Fox-IT found no traces of bulk data theft within the scope of the 2019 investigation [2][3], and the espionage scenario S2 is evidenced at intent level but not at a documented exfiltration method at UM. No Lateral Movement technique row is included: the 2019 sources document that several servers were compromised over ten weeks [1] but do not record the specific lateral-movement mechanism, and adding one would be inference rather than evidence. S6 (AI-enabled attacks) is covered by T1566.001/T1566 — AI changes the effectiveness of phishing, not the technique; S7 (insider knowledge transfer) and S8 (regulatory compliance) have no ATT&CK technique because the collected evidence does not document a specific technical method for either at UM.

**MITRE ATLAS (AI-system threats).** No MITRE ATLAS case studies tied to universities or to UM were collected, and no public evidence of AI systems at UM beyond general usage exists (evidence gap recorded in section 11). Per the mapping rules — no technique without a plausible, evidenced path — no ATLAS table is included. The AI-enabled *attack* side of S6 (AI-crafted phishing) maps onto the ATT&CK table above (T1566.001) rather than onto ATLAS, since it concerns attacks facilitated by AI, not attacks on AI systems.

## 9. Prioritized Recommendations and Strategic Decisions

1. **Verify and evidence the post-2019 control set (segmentation, 24/7 SOC, offline backups, admin separation) as a standing capability, not a one-off project.** The 2019 commitments [1][8] have no public verification since (UNVERIFIED current state). Ties to S1/S4; reduces the blast radius of the T1486/T1490-style encryption that produced 267 encrypted servers. Effort: Medium (evidence: [1][2][8]).
2. **Close the unpatched-server attack path: enforce a vulnerability-management SLA with risk-ranked patch windows for internet-facing and identity-critical systems, aligned to CISA KEV.** The 2019 pivot to full domain rights came from one unpatched server [1][5]; exploited vulnerabilities remain the top higher-ed attack cause (35% [12]); KEV additions for edge/VPN devices are the live analogue [22]. Reduces S1/S4 likelihood. Effort: Medium.
3. **Make phishing-resistant authentication universal across the federated estate (M365, Canvas, SURFconext/ADFS, VPN) and deploy infostealer-aware endpoint monitoring.** UM offers MFA [23]; ensure FIDO2/passkeys for staff and admin roles given ~20% phishing-open rates historically [1] and credential theft as a top vector [11][12][13][14]. Ties to S2/S3. Effort: Medium.
4. **Protect backups as the last line: immutable/offline copies, regular restore tests, and — decisively — keep backup credentials and consoles out of the production domain.** Online snapshots were encrypted in 2019 [1][8], and only 47% of higher-ed victims restored from backups [12]. Ties to S1 (T1490); reduces impact even if encryption recurs. Effort: Medium.
5. **Stand up NIS2/Cyberbeveiligingswet compliance now — NCSC registration, incident-reporting playbook and duty-of-care gap assessment ahead of the expected April 2027 obligations.** Legal obligations have applied since 15 August 2026 [15][16]; a ransomware or espionage event in 2027 without a reporting capability compounds harm. Ties to S8. Effort: Medium-High (organizational).
6. **Build a research-security / knowledge-security program (insider risk, export-control awareness, screening of high-risk partnerships) jointly with the CISO and research office.** Dutch intelligence names knowledge institutions a priority state target and flags foreign-scholarship insider channels [17]; the regulator and CSAN echo it [2][18]. Ties to S2/S7. Effort: High.
7. **Harden and monitor edge/remote-access infrastructure (SDA, VPN, ADFS) as tier-0 assets: asset inventory, virtual patching/WAF where possible, and detection tuned to pre-auth exploitation.** Evidence: the KEV/Ivanti pattern of active edge-device exploitation [22]; UM's remote-access estate [23]. Ties to S4 (T1190). Effort: Medium.
8. **Prepare for AI-enabled attacks: assume AI-crafted phishing raises S1/S3 and invest in detection of anomalous authentication and mail flow rather than only awareness training.** SURF 2025 assesses AI as a tipping point for attacks on Dutch education [14]. Effort: Low-Medium (monitoring tuning).

## 10. Priority Intelligence Requirements

1. **PIR 1:** Is UM's current security posture (SOC coverage, segmentation completion, backup architecture) demonstrably meeting its own 2019 commitments, and what does its internal/SURF audit show? *Decision:* where to invest continuation budget (Rec. 1/4). *Source:* UM internal audits, SURFaudit results (currently not public per institution), CIO/CISO reporting.
2. **PIR 2:** Which specific edge/VPN and identity products does UM run, and are any on CISA KEV or under active exploitation? *Decision:* emergency patch/replacement priorities (Rec. 3/7). *Source:* CISA KEV catalog, vendor advisories, UM ICTS asset data [22][23].
3. **PIR 3:** Is UM among the higher-education institutions that have registered with the NCSC, and is it on track for designation and duty-of-care compliance by March/April 2027? *Decision:* compliance program resourcing (Rec. 5). *Source:* NCSC / Inspectie van het Onderwijs publications [15][16].
4. **PIR 4:** What is the current state targeting of Dutch universities by Chinese, Iranian and Russian services — any shift toward UM-relevant disciplines (medicine, life sciences, AI, behavioural economics)? *Decision:* research-security prioritization and vetting depth (Rec. 6). *Source:* NCSC/AIVD annual assessments (CSAN, DBSA), NCTV knowledge-security guidance [17][18].
5. **PIR 5:** Are infostealer-derived UM credentials (session tokens, M365 logins) appearing in criminal markets or bot logs? *Decision:* forced-credential-reset and token-revocation policy (Rec. 3). *Source:* commercial credential-leak monitoring feeds, NCSC/SURFcert reports [13][14].
6. **PIR 6:** What were the final "crown jewels" forensic findings from the 2019 incident — was data exfiltrated or not? *Decision:* whether long-term monitoring for misuse of 2019-exfiltrated data is needed; retention/notification posture. *Source:* UM/Fox-IT follow-up, regulator files [2][3].
7. **PIR 7:** Which AI systems (institutional copilots, research ML pipelines) does UM operate, and are there documented ATLAS-class attacks against comparable institutions? *Decision:* whether an AI-security control set is warranted (Rec. 8 / S6). *Source:* MITRE ATLAS case studies, SURF Security Expertise Centre, peer-university disclosures [14].
8. **PIR 8:** Is hacktivist/DDoS targeting of Dutch education trending up around geopolitical events, and which UM services are DDoS-resilient? *Decision:* CDN/scrubbing investment for exam periods (S5). *Source:* SURF DDoS-FI service reports, ENISA ETL hacktivist sections [13][14].

## 11. Confidence, Limitations and Unverified Claims

**What is well-evidenced (High confidence).** The 2019 incident timeline, techniques and outcome, triangulated across UM's own response [1], the national Inspectorate [2], Parliament's letter [4] and multiple independent press accounts [5][6][7]; UM's size, revenue and internationalization [9][10]; its public service portfolio [23]; sector statistics from the DBIR, Sophos, ENISA and SURF [11][12][13][14]; the NIS2/Cyberbeveiligingswet timeline [15][16]; state-actor interest in Dutch knowledge institutions [17][18].

**Conflicts.**
- *Ransom value:* 30 BTC is confirmed everywhere; the fiat figure conflicts (≈€200,000 via Reuters as cited by Bleeping Computer [5]; €197,000 per Computer Weekly [6]; ≈$217,000–$220,000 per PortSwigger [7]). UNVERIFIED which conversion is authoritative.
- *UM's own attack-volume figures:* "1,000 attack attempts per day" vs. "30,000 per second" (with 1,400 malware attacks/day) appear in the same document [1] and are internally inconsistent; treat both with caution.
- *Attribution of the 2019 attack:* press links Clop to TA505 (G0092) [5][19]; Computer Weekly says "Russian attackers" per Fox-IT [6]. Formal attribution of the UM incident to TA505 could not be confirmed from primary sources. UNVERIFIED.

**Gaps and out-of-date material.**
- The original Fox-IT "Project Fontana" report was not opened; all technical detail is mediated through UM's response [1] and the Inspectorate [2].
- The Tweede Kamer letter [4] was found via a search snippet only; full text not opened.
- UM's post-2019 security posture (SOC staffing, segmentation completion, current CISO priorities) has no recent public evidence; this analysis assumes the 2019 commitments were implemented and largely retained — UNVERIFIED.
- Whether Fox-IT's follow-up ("crown jewels") research ever resolved the exfiltration question is unknown [2][3].
- No MITRE ATLAS case evidence tied to universities was collected; AI-system threats (S6, the ATLAS table) rest only on SURF's general assessment [14].
- UM-specific NVD/trend data for its exact stack (Windows Server, ADFS, M365, Canvas) was not collected; the KEV evidence [22] is class-level, not UM-specific.
- No post-2019 public incidents at UM were found — absence of reporting, not evidence of absence.
- DBSA 2 dates from 2022 [17]; state-actor judgments are refreshed by CSAN 2025 [18], but the knowledge-security detail is from the older document.

**Overall confidence.** Medium-High on the threat landscape and sector risk; Medium on UM-specific likelihoods (they extrapolate a 2019 baseline); Low on UM's current internal controls. The 2019 case is unusually strong evidence for one organization, but seven years old.

## 12. References

[1] Response of Maastricht University to FOX-IT report — Maastricht University — 05-02-2020 — https://www.maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf — accessed 2026-12-23
[2] Cyber attack on Maastricht University (Institutioneel onderzoek) — Dutch Inspectorate of Education (Onderwijsinspectie) — May 2020 — https://securitydelta.nl/media/com_hsd/report/550/document/report-cyberattack-maastricht-university-complete.pdf — accessed 2026-12-23
[3] Cyberaanval Universiteit Maastricht (Dutch original) — Inspectie van het Onderwijs — 12 June 2020 — https://www.onderwijsinspectie.nl/site/binaries/site-content/collections/documents/2020/06/12/rapport-cyberaanval-universiteit-maastricht/Rapport+Cyberaanval+Universiteit+Maastricht.pdf — accessed 2026-12-23 (found via search, not separately opened)
[4] Kamerbrief over cyberaanval Universiteit Maastricht — Tweede Kamer der Staten-Generaal — early 2020 — https://www.tweedekamer.nl/downloads/document?id=2020D06397 — accessed 2026-12-23 (search snippet only)
[5] TA505 Hackers Behind Maastricht University Ransomware Attack — Bleeping Computer — February 2020 — https://www.bleepingcomputer.com/news/security/ta505-hackers-behind-maastricht-university-ransomware-attack — accessed 2026-12-23
[6] Maastricht University pays €200,000 to Russian hackers — Computer Weekly — 06 Feb 2020 — https://www.computerweekly.com/news/252477997/Maastricht-University-pays-200000-to-Russian-hackers — accessed 2026-12-23
[7] Ransomware attack: Maastricht University pays out $220,000 to cybercrooks — PortSwigger / The Daily Swig — February 2020 — https://portswigger.net/daily-swig/ransomware-attack-maastricht-university-pays-out-220-000-to-cybercrooks — accessed 2026-12-23
[8] Maastricht University ransomware: behind the scenes — SURF — 22 November 2023 — https://www.surf.nl/en/case-study/maastricht-university-ransomware-behind-the-scenes — accessed 2026-12-23
[9] Facts & figures — Maastricht University — current page (2025 figures) — https://www.maastrichtuniversity.nl/about-um/organisation/facts-figures — accessed 2026-12-23
[10] Jaarverslag 2024 (Annual Report 2024) — Maastricht University — 2025 — https://www.maastrichtuniversity.nl/file/250626-jaarverslag-2024-definitief-publicatiepdf — accessed 2026-12-23 (via search snippet)
[11] 2025 Data Breach Investigations Report (Executive Summary) — Verizon Business — April 2025 — https://verizon.com/business/resources/reports/2025-dbir-executive-summary.pdf — accessed 2026-12-23
[12] Sophos State of Ransomware in Education 2025 — Sophos — 2025 — https://assets.sophos.com/X24WTUEQ/at/5s8hqqszx4kckr3m5rhjp54/sophos-state-of-ransomware-in-education-2025.pdf — accessed 2026-12-23 (via search snippet)
[13] ENISA Threat Landscape 2025 — ENISA — October/November 2025 — https://enisa.europa.eu/sites/default/files/2025-11/ENISA%20Threat%20Landscape%202025.pdf — accessed 2026-12-23
[14] Cyberdreigingsbeeld onderwijs en onderzoek 2025 — SURF — October 2025 — https://surf.nl/files/2025-10/cyberdreigingsbeeld-onderwijs-en-onderzoek-2025.pdf — accessed 2026-12-23
[15] Cyberbeveiligingswet: stand van zaken, planning en gevolgen voor hoger onderwijs — SURF Security Expertise Centrum — 2026 (updated after July 2026) — https://sec.surf.nl/cyberbeveiligingswet-stand-van-zaken — accessed 2026-12-23
[16] Cyberbeveiligingswet brengt nieuwe verplichtingen met zich mee voor het hoger onderwijs — Inspectie van het Onderwijs — 18 August 2026 — https://onderwijsinspectie.nl/actueel/nieuws/2026/11/05/cyberbeveiligingswet-het-hoger-onderwijs-zet-al-stappen (companion item, 05-11-2026) — accessed 2026-12-23
[17] Threat Assessment State-sponsored Actors 2 (DBSA 2) — AIVD, MIVD, NCTV — November 2022 — https://english.loketkennisveiligheid.nl/latest/news/2023/01/17/dbsa-2-published (news summary, 17 January 2023) — accessed 2026-12-23
[18] Cybersecurity Assessment Netherlands 2025 (CSAN 2025) — NCSC Netherlands (with AIVD/MIVD) — 2 December 2025 — https://english.nctv.nl/site/binaries/site-content/collections/documents/2025/12/02/cybersecurity-assessment-netherlands-2025/Cybersecurity%2BAssessment%2BNetherlands%2B2025.pdf — accessed 2026-12-23 (via search snippet)
[19] TA505, Group G0092 — MITRE ATT&CK (Enterprise, website v20.1) — current page — https://attack.mitre.org/groups/G0092 — accessed 2026-12-23
[20] Clop, Software S0611 — MITRE ATT&CK (website v20.1, last modified 25 April 2025) — https://attack.mitre.org/software/S0611/ — accessed 2026-12-23
[21] Phishing, Technique T1566 — MITRE ATT&CK (website v20.1) — https://attack.mitre.org/techniques/T1566/ — accessed 2026-12-23
[22] CISA Adds Vulnerabilities to KEV Catalog (alerts of 08 January 2025 and 04 April 2025) — CISA — 2025 — https://www.cisa.gov/news-events/alerts/2025/01/08/cisa-adds-one-vulnerability-kev-catalog and https://www.cisa.gov/news-events/alerts/2025/04/04/cisa-adds-one-vulnerability-kev-catalog (context: https://cyberscoop.com/ivanti-exploited-vulnerabilities-network-edge-devices-kev-list/, 14 April 2025) — accessed 2026-12-23
[23] IT Support / ICT Facilities pages — Maastricht University (ICTS) — current pages — https://maastrichtuniversity.nl/it-support and https://maastrichtuniversity.nl/support/ict-facilities — accessed 2026-12-23
