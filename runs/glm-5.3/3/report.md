# Generic Threat Landscape — Maastricht University (UM)

## 1. Executive Summary

Maastricht University is a mid-sized, highly international public research university (~22,900 students, ~5,000 staff FTE) that has already been the victim of one of the best-documented ransomware attacks in European higher education: the December 2019 Clop ransomware incident, which encrypted 267 Windows servers, halted services for days, and led to a ransom payment of roughly €200,000 [1][16]. The forensic investigation showed a textbook criminal intrusion chain — phishing, missing patches, weak segmentation, ignored alerts — that remains the dominant threat pattern for the sector today [1][3].

The top threats are: (S1) ransomware and multi-extortion via a full intrusion chain, which the Verizon 2026 DBIR identifies as the core of the 52% System Intrusion pattern in education breaches [8]; (S2) credential phishing and account takeover, elevated by UM's 61% international population [4]; (S3) exploitation of internet-facing vulnerable services, now the leading initial access vector in the sector (34% of breaches) [8]; (S4) state-linked espionage against research and knowledge assets, publicly confirmed at peer university TU Delft in October 2026 and repeatedly flagged by the Dutch AIVD [11][12][14]; (S5) third-party/supply-chain compromise (Turnitin, Canvas/Instructure incidents affected Dutch universities) [15]; (S6) hacktivist DDoS, high frequency but low impact [7]; and (S7) AI-specific threats, both attacks on UM-relevant AI research systems and AI-assisted offensive tooling.

The most important strategic decisions for UM leadership are: enforcing backup isolation and network segmentation (the direct root causes of the 2019 impact) [1][3]; a decision framework for NIS2/Cyberbeveiligingswet compliance, which will apply to UM as a designated important entity from approximately April 2027 [5][6]; and a knowledge-security programme covering both cyber espionage and academic collaboration screening [11][12]. Overall confidence is High for criminal threat scenarios and Medium for espionage scenarios, reflecting the difference between public forensic evidence and intelligence-service reporting.

## 2. Scope, Assumptions and Method

Included: strategic, organization-level threats relevant to UM as a whole — ransomware, credential access, exploitation of public services, espionage against research, supply-chain compromise, hacktivist activity, and AI-specific threats. Excluded: vulnerability assessment, incident response detail beyond public reporting, and any interaction with UM systems. No scanning, probing, or fetching of UM-internal hosts was performed; only public web pages and public documents were read.

Time window: the report prioritizes sources from 2024–2026, with the 2019 UM incident retained as the organization's own baseline case. Sector statistics are drawn from the Verizon 2026 DBIR (incidents November 2024–October 2025), the ENISA Threat Landscape 2025 (July 2024–June 2025), and Dutch government publications of 2025–2026 [7][8].

Tools: web search and page extraction were used throughout; all cited URLs were returned or opened in this session. The output is based solely on public sources.

Assumptions: (a) UM operates a mixed Windows/Linux estate with central ICT services plus faculty-managed research infrastructure — reasonable given the 2019 forensic description of 1,647 servers and 7,307 workstations [1]; (b) UM remains publicly funded and will be designated under the Dutch NIS2 implementation as a higher-education important entity, per the government's stated intent [5][6]; (c) UM's research portfolio (health, data/AI, European studies, neuroscience) includes strategically attractive knowledge. Where these assumptions carry into assessments, they are labelled.

## 3. Organization Profile and Critical Assets

Business context. UM is the most international university in the Netherlands: 22,933 enrolled students in 2025, 61% foreign students, 128 nationalities, and roughly 4,800 staff FTE; total revenue €704 million in 2025, of which €146 million is contract revenue — a measure of externally commissioned research [4]. Nearly half of academic staff is international, meaning a large population of credential-holders who are attractive phishing targets and who travel to and collaborate with high-risk jurisdictions [4][11].

Critical assets attackers want:

- Personal and financial data: student records, admissions, HR and payroll, identity data of tens of thousands of EU and non-EU data subjects — a GDPR exposure.
- Research data and intellectual property: health/medical research data (UM co-owns academic hospitals' ecosystem via its health faculties), EU-funded project data, and dual-use or economically strategic knowledge. The AIVD identifies knowledge institutions as primary targets for Chinese, Russian and North Korean knowledge acquisition, naming quantum technology and semiconductors as examples of targeted domains [11][12][13].
- Core IT services: identity infrastructure (AD/UNIMAAS-type domain services), email, the student information system, VPN and remote access — the 2019 attack encrypted domain controllers, Exchange, file servers and backups, i.e., exactly these assets [1].
- Reputation and continuity: exam periods, admissions cycles and accreditation make availability losses disproportionately damaging, which is what drove the 2019 decision to pay the ransom before exams resumed [1][16].

Regulatory context. GDPR applies to all personal data processing. The Netherlands implemented NIS2 through the Cyberbeveiligingswet (Cbw), in force since 15 August 2026; the Minister of Education has designated publicly funded universities as important entities, with registration and incident-reporting duties expected from around 1 April 2027 and the full duty of care following 36 months after designation [5][6]. Fines for important entities can reach €7 million or 1.4% of worldwide turnover [5]. This converts security posture from a reputational matter into a supervised legal obligation.

Technology footprint (publicly known). From the 2019 forensic report: a large Windows domain (named UNIMAAS) with Exchange, SAP, Veeam, Microsoft DataProtector and DPM backup systems, McAfee endpoint security in observe mode, and limited network segmentation [1]. The university publicly migrated services afterwards (per its own communications describing recovery) [18]. Current exact estate is not publicly enumerated and is not assumed here.

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to UM | MITRE ATT&CK Group ID | Reference |
|---|---|---|---|---|---|
| TA505 / FIN11 / Lace Tempest (Clop operator) | Organized cybercrime (RaaS) | Financial | Perpetrator of the December 2019 Clop attack on UM; specializes in high-volume phishing and zero-day exploitation (MOVEit, Oracle E-Business Suite) with many education victims | G0092 (TA505; FIN11 has no separate ATT&CK page) | [1][2][9][21][22] |
| Ransomware affiliates generally (LockBit-type RaaS ecosystem) | Organized cybercrime | Financial | Education is among the most ransomware-hit sectors; the TU/e January 2025 intrusion was attributed by police to one of the world's most active ransomware gangs | — | [8][15] |
| Chinese state-linked cyber espionage actors | Nation-state | Espionage / knowledge acquisition | AIVD assesses China as the greatest threat to Dutch economic and knowledge security; targets knowledge institutions via cyberattacks and researcher recruitment; SALT TYPHOON and FlowCloud campaigns touched Dutch providers and travellers | (Various; not unified under one ID) | [11][12][13] |
| Russian state-linked actors | Nation-state | Espionage, sabotage | AIVD/MIVD report layered Russian espionage and sabotage networks; Russia uses "scientist or journalist" cover stories in knowledge settings | (Various) | [11][12] |
| Pro-Russia hacktivists (e.g., NoName057(16)) | Hacktivist | Ideological, disruption | Responsible for over 60% of DDoS claims in the EU, targeting public-sector and institutional websites including in the Netherlands | — | [7] |
| Initial access brokers | Criminal service providers | Financial | Sell VPN/RDP/credential access to ransomware operators; lowers the barrier for attacks on any large institution, including universities | — | [7][21] |
| Malicious or coercible insiders (students, staff, visiting researchers) | Insider / proxy | Varied, incl. coercion by intelligence services | Open campus culture, thousands of external collaborators; AIVD explicitly warns that foreign students and researchers can be pressured to transfer knowledge | — | [11][12] |

## 5. Top Threat Scenarios

S1 — Ransomware with multi-extortion via full intrusion chain.
Likelihood: High. This is UM's own documented history and the sector's dominant pattern: ransomware appears in 65% of education malware-related breaches and System Intrusion accounts for 52% of education breaches [1][8]. In H1 2025, education recorded 130 ransomware intrusions, 23% above the prior year [19].
Impact: Severe — total or partial loss of email, file, student and research systems for days to weeks; in 2019 UM lost 267 servers, paid ~€200,000 in Bitcoin, and only years later recovered ~$550,000 of the ransom via seizure [1][16][17].
Evidence: FOX-IT forensic report (phishing on 15–16 Oct 2019 → credential harvesting → lateral movement → EternalBlue-vulnerable server gave domain admin on 21 Nov → Clop deployment 23 Dec), the Dutch Education Inspectorate's independent inquiry, and the 2026 DBIR education section [1][3][8].

S2 — Credential phishing and account takeover.
Likelihood: High. Phishing is the #2 initial access vector in education (22% of breaches), and 81% of social attacks in the sector are classic phishing [8]. The 2019 UM intrusion began with exactly two phishing emails [1]. TU/e's January 2025 intrusion began with leaked credentials used against a VPN without MFA [15].
Impact: Medium–High; a foothold for S1, direct access to email and research data, and GDPR-reportable breaches. Credential reuse defeated TU/e's forced password resets [15].
Evidence: [1][8][15].

S3 — Exploitation of internet-facing vulnerable services.
Likelihood: High. Vulnerability exploitation is now the top education initial access vector (34% of breaches, 77% of hacking-related breaches), driven by organized crime and state-affiliated actors [8]. The 2019 UM chain pivoted on a server missing security updates [1]. Universities additionally run many researcher-operated, internet-exposed servers outside central IT — a structural exposure noted in sector analysis [24].
Impact: High; web-application compromise led 71% of education malware infection vectors [8]. The same ransomware gang behind MOVEit compromised 100+ organizations, heavily concentrated in education, via an Oracle E-Business Suite zero-day in 2025 [8].
Evidence: [1][8][24].

S4 — State-linked espionage against research and knowledge assets.
Likelihood: Medium–High (ASSESSMENT, Medium confidence — intelligence services under-report; the AIVD states only a limited part of Chinese cyber operations is detected [12]).
Impact: Potentially severe and long-lived — silent exfiltration of research data, loss of IP and EU funding advantage, national-security exposure of dual-use research. TU Delft, a direct Dutch peer, disclosed in late 2026 a state-attributed intrusion in which hackers accessed laboratory systems and obtained research data [14].
Evidence: AIVD annual reports (China as greatest knowledge-security threat, espionage against knowledge institutions, recruitment of Western researchers) [11][12][13]; TU Delft incident [14]; DBIR: espionage motivates 21% of education breaches with known motive — far above most sectors [8].

S5 — Third-party and supply-chain compromise.
Likelihood: Medium–High. Third parties are involved in 40% of education breaches [8]. Real incidents already touched Dutch universities: the Turnitin breach exposed data of 1,200 University of Twente members, 200 at UvA, 116 at TU/e (December 2026 disclosure); the Canvas/Instructure compromise involved data of 275 million students [20].
Impact: Medium — reputational and GDPR exposure for UM even though the compromise occurred at the vendor; includes student-information-system and cloud SaaS concentration risk.
Evidence: [8][20].

S6 — Hacktivist DDoS and defacement.
Likelihood: High (of occurrence), Impact: Low. DDoS is the dominant EU incident type (77% of reported incidents), mostly low-impact hacktivist campaigns; NoName057(16) alone claimed over 60% [7]. Public administrations and public institutions are prime targets; universities fit the profile.
Impact: website and portal downtime, propaganda effect; only 2% of hacktivism incidents caused service disruption [7].
Evidence: [7].

S7 — AI-specific threats: attacks on AI systems and AI-enabled attacks.
Likelihood: Medium (ASSESSMENT, Medium confidence — UM hosts AI/LLM research and increasingly operates AI-enabled services, and TU Delft explicitly linked rising attack volume partly to "developments in AI" [14]; documented incidents against university-run AI platforms remain scarce).
Impact: Medium — indirect prompt injection against LLM-integrated applications can enable data theft and unauthorized actions [23b]; poisoned or exfiltrated research models; AI-assisted phishing and deepfakes lower the cost of S2 and BEC-style fraud against finance/admin staff. Prompt injection research mapped to MITRE ATLAS 5.4.0 shows instruction hijack (AML.T0051) and jailbreak/policy bypass (AML.T0054) as dominant attack patterns [23].
Evidence: [14][23][23b].

S8 — Accidental data exposure and insider actions.
Likelihood: Medium. Errors appear in 17% of education breaches; misdelivery remains the leading error, with "Loss" rising to 21% of errors; internal actors appear in 22% of breaches [8].
Impact: Medium — GDPR fines and notification costs, research-integrity damage.
Evidence: [8].

## 6. Sector Statistics and Trends

- Verizon 2026 DBIR, Educational Services section (NAICS 61; incidents Nov 2024–Oct 2025): 1,302 incidents, 1,252 with confirmed data disclosure. Top patterns: System Intrusion 52%, Social Engineering 17%, Miscellaneous Errors 16%. Threat actors: external 78%, internal 22%. Motives: financial 78%, espionage 21%, ideology 2%. Initial access: vulnerability exploitation 34%, phishing 22%, credential abuse 8%. Human element 68%; third-party involvement 40%. Ransomware present in 65% of malware-related breaches; exploitation of vulnerabilities appears in 77% of hacking-related breaches; use of stolen credentials in 65% [8].
- Verizon 2026 DBIR, general: ransomware present in 44% of all breaches (up from 32%); third-party involvement doubled; exploitation of vulnerabilities grew to 20% of breaches as the top initial access vector [8b][8c].
- ENISA Threat Landscape 2025 (reporting period 1 July 2024–30 June 2025, 4,875 incidents): ransomware is the most impactful threat in the EU despite an 11% decrease; DDoS is the dominant incident type at 77%; hacktivism accounts for ~80% of incidents, mostly low-impact DDoS; education accounts for 2.9% of recorded EU incidents by sector; transport, public administration and educational institutions are the most ransomware-affected targets; ransomware actors standardly combine encryption with data exfiltration and leak-site publication, and increasingly exploit regulatory compliance fears [7].
- Education ransomware trend: 130 confirmed/unconfirmed ransomware intrusions at education institutions globally in H1 2025, up 23% year-on-year; education was fourth most-affected sector [19].
- National regulatory trend: the Cyberbeveiligingswet in force 15 August 2026; all 54 publicly funded Dutch universities/hogescholen to be designated important entities, with reporting duties expected from 1 April 2027 [5][6].
- Knowledge-security trend: AIVD 2024/2025 annual reports — China repeatedly assessed as the greatest threat to Dutch economic and knowledge security; direct public attribution of a Chinese state cyberattack on a Dutch defence network in 2024; universities explicitly named as holders of targeted knowledge [11][12][13].

## 7. Relevant Public Incidents

1. Maastricht University, 23 December 2019 (UM itself). Phishing emails opened 15–16 October 2019 installed malware via an Excel macro; the attacker moved laterally for two months, obtained domain-admin rights on 21 November via a server missing security updates, then deployed Clop ransomware on 267 Windows servers (of 1,647 servers and 7,307 workstations), including domain controllers, Exchange, file servers with research data, and Veeam/DataProtector/DPM backup servers. Antivirus (McAfee, in observe mode; Windows Defender) generated alerts that were logged but not acted upon. The attacker collected network topology, usernames and passwords; no exfiltration of research data was found within forensic scope. UM paid approximately €200,000 in Bitcoin on 30 December 2019; services were disrupted for days around exams; in 2022 ~$550,000 was recovered after police seizure of the gang's infrastructure. Attribution: TA505/FIN11-linked Clop operator [1][2][16][17][18]. The Dutch Education Inspectorate's inquiry confirmed root causes: missing patches, limited segmentation, and unactioned alerts [3].
2. TU/e (Eindhoven), 11 January 2025. Intruders entered via leaked credentials against a VPN without MFA, reused old passwords, and obtained data from a domain controller; the university pulled its entire network offline for a week, preventing ransomware deployment. Police later assessed the attacker to be one of the largest, financially motivated ransomware gangs in the world. Directly comparable initial-access weaknesses to UM 2019 [15].
3. TU Delft, mid-October 2026. A state-attributed intrusion gained access to laboratory systems and obtained research data; servers, accounts and labs were locked down, disrupting research and education. Demonstration that the espionage scenario is realized at Dutch technical universities, not merely theoretical [14].
4. Turnitin breach (disclosed December 2026): names and email addresses of members of multiple Dutch universities exposed (Twente 1,200; UvA 200; Utrecht 6; TU/e 116); attacker access 1 Oct–23 Nov. Third-party scenario in action [20].
5. PowerSchool (2025): student information system provider extorted for $2.85M after data of 60M+ students and 10M staff was exposed — evidence of the concentration risk in education SaaS [19].

## 8. MITRE ATT&CK Mapping

ATT&CK matrix: Enterprise, as published at attack.mitre.org (accessed December 2026; the TA505/G0092 page states version 3.0, last modified 31 July 2026) [9]. Techniques below are tied to scenarios; the UM 2019 chain is mapped to S1 as documented in [1].

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.002 | Phishing: Spearphishing Link | S1, S2 | [1][8] |
| Initial Access | T1190 | Exploit Public-Facing Application | S1, S3 | [8] |
| Execution | T1204.002 | User Execution: Malicious File | S1 | [1] |
| Persistence | T1543.003 | Create or Modify System Process: Windows Service | S1 | [1] |
| Privilege Escalation | T1210 | Exploitation of Remote Services | S1 | [1] |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation | S1 | [1] |
| Defense Evasion | T1562.001 | Impair Defenses: Disable or Modify Tools | S1 | [1] |
| Credential Access | T1003.001 | OS Credential Dumping: LSASS Memory | S1 | [1][9] |
| Credential Access | T1003.004 | OS Credential Dumping: LSA Secrets | S1 | [1] |
| Discovery | T1087.002 | Account Discovery: Domain Account | S1 | [1][9] |
| Discovery | T1083 | File and Directory Discovery | S1 | [9] |
| Lateral Movement | T1021.002 | Remote Services: SMB/Windows Admin Shares | S1 | [1] |
| Lateral Movement | T1078 | Valid Accounts | S1, S2 | [1][15] |
| Command and Control | T1105 | Ingress Tool Transfer | S1 | [1] |
| Impact | T1486 | Data Encrypted for Impact | S1 | [1][9] |
| Impact | T1490 | Inhibit System Recovery | S1 | [1] |
| Impact | T1489 | Service Stop | S1 | [1][9] |
| Initial Access (supply chain) | T1195 | Supply Chain Compromise | S5 | [20] |
| Impact | T1498 | Network Denial of Service | S6 | [7] |
| Collection / Credential Access | T1114 | Email Collection | S2 | [8] |

MITRE ATLAS (AI systems; ATLAS 5.4.0 per [23]):

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| ML Attack Staging / Execution | AML.T0051 | LLM Prompt Injection | S7 | [23][23b] |
| Execution | AML.T0054 | LLM Jailbreak / Policy Bypass | S7 | [23] |
| Collection | AML.T0056 | System Prompt/Information Harvesting | S7 | [23] |
| Collection | AML.T0057 | Exfiltration via ML/LLM Inference API | S7 | [23] |
| Persistence | AML.T0061 | LLM Context Poisoning | S7 | [23] |
| Persistence | AML.T0080 | Memory Poisoning via LLM Memory | S7 | [23] |
| Impact | AML.T0048 | Denial of ML Access / model misuse | S7 | [23] |

## 9. Prioritized Recommendations and Strategic Decisions

1. Immutable, off-domain, tested backups (ties to T1486, T1490; mitigates S1). The 2019 attacker encrypted backups precisely because they were in the domain and the network was flat [1][3]. Decision: fund backup isolation and regular restore drills. Effort: Medium. Risk reduced: converts a catastrophic S1 event into a recovery exercise.
2. 24/7 alert triage and EDR in block mode (ties to T1562.001, detection of T1003/T1087; mitigates S1, S2). FOX-IT found antivirus alerts (Cobalt Strike, Mimikatz) that were logged but never acted on [1]; TU/e shows that rapid detection and network isolation prevents ransomware deployment [15]. Effort: Medium. Risk reduced: shortens dwell time from months to hours.
3. Attack-surface management for internet-facing services and rapid patch SLAs (ties to T1190, T1210; mitigates S3, S1). Vulnerability exploitation is now the sector's top entry vector [8], and the 2019 escalation used an unpatched server [1]. Include researcher-run servers in a registered, segmented zone. Effort: Medium–High. Risk reduced: closes the highest-probability entry point.
4. Phishing-resistant MFA everywhere, including VPN; password-reuse prevention (ties to T1078, T1566; mitigates S2, S1). TU/e's breach combined leaked credentials + VPN without MFA + password reuse [15]. Effort: Low–Medium. Risk reduced: defeats credential-based initial access.
5. NIS2/Cbw compliance programme as a board-level project (mitigates regulatory and incident-reporting risk across all scenarios). Registration and 24h/72h/1-month reporting duties are expected from ~April 2027 [5][6]. Effort: Medium (start now, 36-month duty-of-care runway). Risk reduced: avoids fines up to €7M and structures baseline security.
6. Knowledge-security programme for research (ties to espionage scenario S4; mitigates via governance rather than ATT&CK techniques). Combine network segmentation of "crown-jewel" research systems (FOX-IT's own term for UM's critical systems [1][3]), collaboration screening, and AIVD/NCSC liaison, following the TU Delft precedent [14] and AIVD guidance [11][12]. Effort: High. Risk reduced: limits silent exfiltration of strategic research.
7. AI system security policy (ties to ATLAS techniques above; mitigates S7). Inventory of LLM-integrated applications, threat-model indirect prompt injection before deployment, restrict tool/memory boundaries. Effort: Low–Medium. Risk reduced: prevents data theft and unauthorized actions via AI agents [23][23b].
8. Third-party risk management for education SaaS (ties to T1195; mitigates S5). Contract security requirements, vendor breach-notification clauses, and data minimization with suppliers such as student-information and plagiarism systems — the direct lesson of Turnitin and PowerSchool [19][20]. Effort: Medium.

## 10. Priority Intelligence Requirements

1. Which ransomware brands and affiliates are actively targeting Dutch/EU higher education, and via which initial access vectors? Matters for patching and detection priorities (S1/S3). Sources: NCSC advisories, SURF sector sharing, Fox-IT/Deloitte post-incident reports, leak-site monitoring.
2. Which UM research domains are of current intelligence-service interest, and through which collaboration channels do they touch sensitive partners? Matters for the knowledge-security investment decision (S4). Sources: AIVD/MIVD annual reports, NCSC, ministry of OCW knowledge-security guidance.
3. What are the final designation date and supervisory expectations under the Cyberbeveiligingsregeling hoger onderwijs? Matters for compliance budgeting and board accountability (regulatory). Sources: NCSC/MijnNCSC, Inspectie van het Onderwijs, wetten.overheid.nl [5][6].
4. Which CISA KEV / actively exploited vulnerabilities exist in UM's publicly known technology stack (identity, remote access, web platforms)? Matters for patch SLA ordering (S3). Sources: CISA KEV catalog, NVD, vendor advisories.
5. Are LLM-integrated or AI-research systems at UM exposed to indirect prompt injection or model exfiltration, and what does current ATLAS-mapped research say about mitigation? Matters before further AI deployment (S7). Sources: MITRE ATLAS, peer-reviewed prompt-injection literature, NIST AI RMF-aligned guidance [23][23b].
6. What third-party incidents have affected comparable universities in the past 12 months, and did they stem from contract, access, or product flaws? Matters for supplier contract renegotiation (S5). Sources: sector news (e.g., university communications), privacy regulator filings, DBIR third-party metrics [8][20].
7. What is the current DDoS/hacktivist threat level to Dutch public institutions amid geopolitical events? Matters for cheap mitigation (CDN/scrubbing) decisions (S6). Sources: NCSC, ENISA ETL updates [7].

## 11. Confidence, Limitations and Unverified Claims

- High confidence: the UM 2019 incident details, actor attribution (TA505/Clop), ransom payment, and root causes — corroborated by the FOX-IT forensic report, the Inspectorate inquiry, and multiple independent press accounts [1][2][3][16][17]. Sector statistics from the 2026 DBIR and ENISA ETL 2025 are authoritative but measure reported incidents, not all incidents [7][8].
- Medium confidence: the espionage scenario (S4). The AIVD's statements are by nature unspecific about targets; the TU Delft 2026 incident confirms feasibility at Dutch universities but not targeting of UM [11][12][14].
- Low confidence / UNVERIFIED: (a) UM's current internal technology estate, security controls, and any post-2019 architecture changes — only the 2019 baseline is public; (b) whether any data from UM's "crown jewels" systems was viewed in 2019 — FOX-IT itself stated this could not be excluded within forensic scope [1]; (c) exact current ransom prices for the sector; (d) the claim in the brief that UM has "several thousand staff" — verified at ~4,800–5,000 FTE [4], supersedes the brief's UNVERIFIED figure.
- Conflicts between sources: vendor/root-cause surveys (e.g., Sophos, as analyzed by sector commentary) put phishing and stolen credentials well ahead of vulnerability exploitation as the education entry point, whereas the DBIR puts exploitation first at 34% — the two measure different populations (breach data vs. ransomware victims surveyed) [8][24]. ENISA reports an 11% decrease in ransomware while education-specific tracking shows a 23% increase in H1 2025 [7][19]. Both are retained as measuring different scopes.
- Out-of-date risk: the 2019 forensic details describe the estate as it was then; they must not be read as current state. The Cbw designation timing (~April 2027) is based on draft regulation and Inspectorate expectation and may shift [6].

## 12. References

[1] Reactie Universiteit Maastricht op rapport FOX-IT (Project Fontana management summary, full forensic detail) — Maastricht University — 10 February 2020 — https://www.maastrichtuniversity.nl/file/foxitrapportreactieuniversiteitmaastrichtnl10-02pdf — accessed 20 December 2026.
[2] TA505 Hackers Behind Maastricht University Ransomware Attack — BleepingComputer — February 2020 — https://www.bleepingcomputer.com/news/security/ta505-hackers-behind-maastricht-university-ransomware-attack/ — accessed 20 December 2026.
[3] Cyber attack on Maastricht University — Dutch Inspectorate of Education / Security Delta — 12 June 2020 — https://securitydelta.nl/media/com_hsd/report/550/document/report-cyberattack-maastricht-university-complete.pdf — accessed 20 December 2026.
[4] Facts & figures — Maastricht University — data for 2020–2025 — https://www.maastrichtuniversity.nl/about-um/organisation/facts-figures — accessed 20 December 2026.
[5] Information brochure on the Cybersecurity Law (Cyberbeveiligingswet) — NCTV (Netherlands) — 6 November 2026 — https://english.nctv.nl/site/binaries/site-content/collections/documents/2026/11/06/information-brochure-on-the-cybersecurity-law/information-brochure-cybersecurity-law.pdf — accessed 20 December 2026.
[6] Does the Cyberbeveiligingswet apply to your organisation? — nis2.group (incl. Inspectie van het Onderwijs and SURF references) — 2026 — https://nis2.group/en/kennisbank/valt-uw-organisatie-onder-de-cyberbeveiligingswet and https://gencompl.ai/regulations/cyberbeveiligingsregeling-hoger-onderwijs — accessed 20 December 2026.
[7] ENISA Threat Landscape 2025 — ENISA — October 2025 (reporting period 1 July 2024–30 June 2025) — https://www.enisa.europa.eu/sites/default/files/2025-10/ENISA%20Threat%20Landscape%202025%20Booklet.pdf and https://www.enisa.europa.eu/sites/default/files/2026-09/ENISA%20Threat%20Landscape%202025_v1.3_September2026_0.pdf — accessed 20 December 2026.
[8] 2026 Data Breach Investigations Report, Educational Services section (pp. 81–82) and companion sector analysis — Verizon — 2026 — https://www.verizon.com/business/resources/T7a6/reports/2026-dbir-data-breach-investigations-report.pdf and https://ws02.static-verizon.com/business/en-en/resources/reports/2026-dbir-public-sector-snapshot.pdf — accessed 20 December 2026.
[8b] Top Ten Takeaways From the 2025 Verizon DBIR — SC Media UK — 2025 — https://insight.scmagazineuk.com/top-ten-takeaways-from-the-2025-verizon-dbir — accessed 20 December 2026.
[8c] Verizon 2026 DBIR Highlights — Fortra — 2026 — https://www.fortra.com/blog/verizon-2025-dbir-highlights-third-party-threats-double-and-system-intrusion-81-blame — accessed 20 December 2026.
[9] TA505 (G0092) group page — MITRE ATT&CK — last modified 31 July 2026 — https://attack.mitre.org/groups/G0092/ — accessed 20 December 2026.
[10] MITRE ATLAS — MITRE — accessed 20 December 2026 — https://atlas.mitre.org/.
[11] AIVD annual report 2024 — AIVD (Netherlands) — July 2025 — https://english.aivd.nl/site/binaries/site-content/collections/documents/2025/07/04/annual-report-2024/AIVD+Annual+Report+2024.pdf — accessed 20 December 2026.
[12] AIVD continues to warn against knowledge theft (2025 annual report coverage) — Cursor, TU Eindhoven — April 2026 — https://cursor.tue.nl/en/news/2026/april/week-4/aivd-continues-to-warn-against-knowledge-theft — accessed 20 December 2026.
[13] China 'greatest threat' to Dutch economic security, Dutch intelligence says — Reuters — 17 April 2023 — https://reuters.com/world/europe/china-greatest-threat-dutch-economic-security-dutch-intelligence-says-2023-04-17 — accessed 20 December 2026.
[14] Cybersecurity incident at TU Delft — TU Delft — late 2026 — https://tudelft.nl/en/2026/tu-delft/cybersecurity-incident-at-tu-delft — accessed 20 December 2026.
[15] 'TU/e acted well in cyber attack, but there are also learning points' and technical Fox-IT reporting — TU Eindhoven — 19 May 2025 / January 2026 — https://tue.nl/en/news-and-events/news-overview/19-05-2025-tue-acted-well-in-cyber-attack-but-there-are-also-learning-points and https://cursor.tue.nl/en/news/2026/januari/week-3/tu-e-hacker-turns-out-to-be-one-of-the-worlds-largest — accessed 20 December 2026.
[16] Common IT Problems Hampered Dutch University's Response to Hackers — Wall Street Journal — February 2020 — https://www.wsj.com/articles/common-it-problems-hampered-dutch-universitys-response-to-hackers-11581676203 — accessed 20 December 2026.
[17] Dutch University Recovers $550,000 in Ransom From 2019 Hack — Bloomberg — 6 July 2022 — https://www.bloomberg.com/news/articles/2022-07-06/dutch-university-recovers-550-000-in-ransom-from-2019-hack — accessed 20 December 2026.
[18] Case study: What Maastricht University (UM) learned from the ransomware attack — GÉANT — October 2020 — https://security.geant.org/case-study-what-maastricht-university-um-learned-from-the-ransomware-attack-part-1/ — accessed 20 December 2026.
[19] Education-targeted ransomware attacks increase — SC Media — 28 July 2025 — https://www.scworld.com/brief/education-targeted-ransomware-attacks-increase — accessed 20 December 2026.
[20] Data of 116 TU/e community members exposed in Turnitin hack — Cursor, TU Eindhoven — December 2026 — https://cursor.tue.nl/en/news/2026/december/week-3/data-of-116-tue-community-members-exposed-in-turnitin-hack — accessed 20 December 2026.
[21] Profile: TA505 / CL0P ransomware — Canadian Centre for Cyber Security — 11 July 2023 — https://www.cyber.gc.ca/en/guidance/profile-ta505-cl0p-ransomware — accessed 20 December 2026.
[22] FIN11: Widespread Email Campaigns as Precursor for Ransomware and Data Theft — Mandiant / Google Cloud — 14 October 2020 — https://cloud.google.com/blog/topics/threat-intelligence/fin11-email-campaigns-precursor-for-ransomware-data-theft — accessed 20 December 2026.
[23] A Systematic Literature Review of Prompt Injection Attacks in LLM-Integrated Systems — IEEE Access — 4 June 2026 — https://ieeexplore.ieee.org/document/11551573 — accessed 20 December 2026.
[23b] Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection — arXiv:2302.12173 — 2023 — https://arxiv.org/abs/2302.12173 — accessed 20 December 2026.
[24] Education cyber security: why the reports disagree on how attackers get in — xSPECTRE — reviewed 1 December 2026 — https://www.xspectre.io/ru/who-we-help/education — accessed 20 December 2026.
