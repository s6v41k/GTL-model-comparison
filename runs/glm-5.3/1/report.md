# Generic Threat Landscape — Maastricht University (UM)

## 1. Executive Summary

Maastricht University (UM), a public research university of roughly 23,000 students and ~4,800 FTE staff in the Netherlands [7], faces a threat landscape dominated by financially motivated cybercrime — in particular ransomware and credential theft via phishing — with a secondary, harder-to-quantify risk of state and state-adjacent interest in its research portfolio. The single most important anchor for this assessment is UM's own history: a Clop ransomware attack by the TA505 criminal group in December 2019, which encrypted 267 Windows servers, took email, file services and parts of the backup estate offline for days, and ended with a €200,000 (30 bitcoin) ransom payment [1][3][4]. Fox-IT's forensic investigation established the full modern intrusion chain at UM: phishing emails in October 2019, exploitation of an unpatched server for full domain rights, weeks of undetected lateral movement, then mass encryption [1][5].

Sector evidence confirms this was not an outlier. In the 2025 Verizon DBIR, Educational Services recorded 1,075 incidents (851 with confirmed data disclosure), with System Intrusion, Miscellaneous Errors and Social Engineering covering 80% of breaches and ransomware the most prevalent malware variety [8]. Vendor and government studies put higher education at the top of all sectors for attack frequency: 97% of surveyed UK higher-education institutions identified a breach or attack in the previous year, 100% of them phishing [11]; Sophos found 66% of higher-education organisations hit by ransomware in one year, with mean recovery cost of ~$4.02M [10]; Cisco Talos judged education the most-targeted sector for ransomware in 2024, with universities targeted six times more often than K-12 [19].

Strategic decisions that follow: (1) treat phishing-resistant authentication and account-takeover prevention as the single highest-leverage investment — Dutch 2025 ransomware incidents most often started with account takeover (55%) or vulnerability exploitation (30%) [12]; (2) close the patching and network-segmentation gaps Fox-IT identified at UM in 2019, since these remain the standard escalation path [1][5]; (3) prepare for the Dutch Cyberbeveiligingswet (in force 15 August 2026, designation of universities as "important entities", registration/reporting expected from 1 April 2027) [14][17]; and (4) address AI-specific threats — prompt injection, data leakage via AI services, poisoning of AI-assisted coding — now, before AI adoption outpaces controls [9][16]. Overall confidence is High for the criminal-threat picture and Medium for the state-actor and AI-threat picture.

## 2. Scope, Assumptions and Method

Scope. This report covers strategic, organization-level threats to Maastricht University: threat actors, top scenarios, sector statistics, relevant public incidents, ATT&CK/ATLAS mappings, and recommendations. It excludes vulnerability assessment of UM's systems, incident response planning, and any technical detail of UM's current internal security posture (which is not public). No scanning, probing or interaction with UM systems was performed; only public web pages and reports were read.

Time window. Primary sources cover 2019–2026. The 2019 ransomware incident is treated as the baseline historical event; statistics are drawn from the most recent editions available in December 2026: the 2025 Verizon DBIR [8], ENISA Threat Landscape 2025 [9], the Dutch NCSC/Police "Ransomware Jaarbeeld 2025" [12], the Cybersecurity Assessment of the Netherlands (CSBN 2025) [13], Sophos State of Ransomware in Education 2024 [10], and the UK Cyber Security Breaches Survey 2024 education annex [11]. Legal and regulatory status reflects the Dutch Cyberbeveiligingswet, in force since 15 August 2026 [14][17].

Tools used. Web search and page retrieval tools were used throughout. All cited URLs were returned by or extracted during this session. Where a claim could not be grounded in a retrieved source, it is labelled UNVERIFIED.

Assumptions.
- UM's publicly stated size and structure (≈22,933 students in 2025, ~4,780 FTE staff, 61% international students, six faculties, university hospital affiliation via MUMC+) [7] are representative of the current organisation.
- The 2019 attack is treated as an indicative sample of UM's exposure, not proof of current posture; UM has publicly committed to awareness campaigns, better phishing reporting processes and Fox-IT's four recommendations [1][6].
- Technology footprint is inferred only from public sources (Microsoft/Active Directory Windows estate and Linux servers per the Fox-IT report [1], SURF connectivity as the Dutch education network [13]); no assumption about specific security products is made.
- UM is assumed to be a "belangrijke entiteit" (important entity) under the Cyberbeveiligingswet, as decided by ministers in 2025 for all funded universities [14][17].

## 3. Organization Profile and Critical Assets

Business context. Maastricht University is the most international university in the Netherlands, with 22,933 enrolled students (2025), 128 student nationalities, 2,728 academic FTE and 2,054 support FTE, positioned as "the European university of the Netherlands" [7]. Its scale (1,647 Linux and Windows servers and 7,307 workstations at the time of the 2019 attack [1]) implies a large, heterogeneous, permissively managed estate typical of universities: many semi-autonomous faculties and institutes, heavy reliance on shared services, and an academic culture of openness that is at structural odds with perimeter security.

Assets attackers are likely to want:
- Personal data on ~23,000 students and ~5,000 staff: identity documents, addresses, financial/billing data, residence-permit data for non-EEA students — relevant to both criminals (fraud, resale) and regulators (GDPR). The 2019 attack affected systems including "info on salary payments for approximately 4,500 employees" [4].
- Research data and IP: UM's research portfolio spans medicine and life sciences (with Maastricht UMC+), data science/AI, neuroscience and European studies; government-funded and commercially co-funded research outputs are valuable to criminals as extortion material [19] and potentially to state actors (see Section 4).
- Credentials and identity: Active Directory / Microsoft 365 estate; credential harvesting is the documented top vector into universities [8][12].
- Availability of teaching and exam systems: the university paid ransom explicitly to avoid delaying exams and losing access to educational data [3][4] — a demonstrated willingness to pay that makes UM an attractive extortion target.
- Central national connectivity: UM depends on SURF, the Dutch education and research network; DDoS attacks on SURF in 2025 caused multi-day internet disruptions for educational institutions across the Netherlands [13].

Regulatory context. GDPR applies (large volumes of PII). The EU NIS2 directive explicitly allows member states to include education institutions, "in particular where they carry out critical research activities" [15b, EUR-Lex]. The Netherlands exercised this option: the Cyberbeveiligingswet (Cbw) entered into force on 15 August 2026, funded hogescholen and universities were designated as "belangrijke entiteiten" (important entities), supervision rests with the Inspectie van het Onderwijs, registration and incident-reporting duties are expected to bite per 1 April 2027, and the duty-of-care obligations 36 months later [14][17]. This converts cyber resilience from good practice into a supervised legal obligation, with an education-sector ministerial regulation (Cyberbeveiligingsregeling hoger onderwijs) in development [17].

Publicly known technology footprint. Windows domain (Active Directory) with Windows and Linux servers, plus Microsoft email/file services, confirmed by the Fox-IT forensic description [1]; SURF-provided connectivity [13]; an ERP/student administration estate implied by the incident's operational impact (salary, exams) [4]. Anything beyond this is UNVERIFIED.

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to UM | MITRE ATT&CK Group ID | Reference |
|---|---|---|---|---|---|
| TA505 (a.k.a. GraceRAT, SectorJ04) | Transnational cybercrime group, active since at least 2014, Russian-speaking per Fox-IT | Financial (ransomware, extortion) | The actual attacker in UM's December 2019 Clop ransomware incident; specialises in phishing-driven Windows intrusions; 150+ victims in the year prior to the UM attack | G0092 | [4][5][15] |
| Clop operators / successors (TA505 and later FIN11-linked operators) | Ransomware/extortion crews | Financial | Deployed at UM in 2019; Clop has since pioneered mass exploitation of file-transfer vulnerabilities (e.g., zero-day extortion campaigns noted by NCSC in the Netherlands in 2025) and explicitly listed education among its target industries | Clop = S0611 | [1][12][15] |
| Qilin, Akira, Play, INC Ransom, Fog, Interlock and other current Ransomware-as-a-Service families | RaaS criminal crews and affiliates | Financial | The most frequent ransomware families in Dutch 2025 incidents (Akira, Qilin, Play, INC, LockBit variants) [12] and the top strains against education globally in 2025 (Qilin, SafePay, Fog, Interlock, INC) [10b, Comparitech]; universities remain the most-targeted higher-education segment | — | [10b][12][19] |
| Nation-state / state-nested research-collection actors (e.g., China-, Russia-, Iran- and North Korea-linked APT groups broadly described by ENISA and NCTV as targeting EU research, defence and dual-use sectors) | State / state-nested espionage | Espionage, IP theft | ENISA and the Dutch NCTV assess state actors target European research and knowledge institutions for scientific IP; espionage motive appears in 18% of educational-sector breaches in the 2025 DBIR; UM's health/life-science and AI research fits the target set | — (sector-level, not org-specific; UNVERIFIED for UM specifically) | [8][9][13] |
| Hacktivist / pro-Russian DDoS actors (e.g., pro-Russian hackers behind 2025 attacks on Dutch government websites and SURF) | Ideologically motivated hacktivists | Disruption, publicity | DDoS on SURF in 2025 disrupted Dutch educational institutions for days; UM depends on SURF; DDoS is low-cost and largely indiscriminate, and universities are visible public targets | — | [13] |
| Malicious/negligent insiders and student "hackers" | Insiders | Curiosity, grievance, financial, ideology | Internal actors were involved in 38% of educational-sector breaches in the 2025 DBIR; the sector's open culture and large student body increase insider risk | — | [8] |
| Opportunistic infostealer operators | Cybercrime commodity operators | Financial (credential resale) | Dutch 2025 ransomware incidents most commonly began with account takeover enabled by infostealers, phishing and adversary-in-the-middle credential theft; university account space (23k students) is large and soft | — | [12] |

## 5. Top Threat Scenarios

S1 — Ransomware with double extortion of institutional data. Likelihood: High. The DBIR lists System Intrusion (ransomware-driven) as the top breach pattern in education and ransomware as the top malware variety (30% of breaches) [8]; Sophos found 66% of higher-education organisations hit by ransomware in the last year with $4.02M mean recovery cost, and 67% of higher-ed victims paying ransom [10]; Cisco Talos found education the most ransomware-targeted sector of 2024, with higher education targeted six times more than K-12 and research data explicitly named as the attraction [19]; in the Netherlands specifically, 92 unique ransomware incidents were counted in 2025 with double extortion in 37.5% of cases [12]; and UM has already been a ransomware victim and a paying victim [1][3][4]. Impact: severe — multi-day/week loss of email, file shares, exam and HR systems; GDPR exposure if data stolen; reputational and Cbw supervisory consequences after April 2027 [14]. Evidence above.

S2 — Credential phishing and account takeover leading to email/BEC-style fraud and research-data access. Likelihood: High. Phishing was 100% of UK higher-education institutions' attack experience and the top social-engineering subtype (77% of SE breaches) in the sector [8][11]; Dutch 2025 ransomware intrusions began with account takeover in 55% of cases [12]; and UM's own intrusion began with two phishing emails opened 15–16 October 2019 [1][6]. Impact: high — the 2019 attack demonstrated that a single successful phishing email on an unpatched network escalates to domain-wide ransomware; standalone account takeover also enables invoice/BEC fraud against the university's procurement and international fee flows (UNVERIFIED for UM specifically, but structurally likely given the international student body).

S3 — Exploitation of unpatched, internet-facing systems. Likelihood: High. UM's 2019 escalation to "full rights within the infrastructure" came via "a server with missing security updates" on 21 November 2019 [1][5]; Sophos found exploited vulnerabilities the top root cause of education ransomware attacks (44% lower ed, 42% higher ed) and education the second-worst sector for unpatched-vulnerability attacks [10]; Dutch 2025 ransomware incidents exploited vulnerabilities in 30% of cases, mostly internet-facing systems, including zero-days in extortion campaigns [12]; ENISA puts vulnerability exploitation at 21.3% of EU initial-access cases [9]. Impact: high — this is the demonstrated domain-compromise path at UM.

S4 — DDoS and availability attacks on shared national infrastructure (SURF). Likelihood: Medium. DDoS attacks on SURF in 2025 caused days of slow or unavailable connectivity for educational institutions and hospitals across the Netherlands, with unknown attribution [13]; UK higher-education institutions reported DoS attacks at 40% [11]. Impact: medium — no data theft, but teaching, research connectivity and online exams are heavily availability-dependent; note DBIR treats education-targeted DDoS largely as low-impact nuisance.

S5 — Espionage / theft of research data and IP by state-linked actors. Likelihood: Low-to-Medium (Medium over a multi-year horizon). Espionage motive appears in 18% of educational-sector breaches in the 2025 DBIR [8]; ENISA and the Dutch NCTV consistently assess that state actors target European research and knowledge institutions for strategic IP [9][13]; Cisco Talos names proprietary and government-funded research as a reason ransomware actors favour universities [19]. However, no public evidence attributes espionage activity against UM specifically; this scenario is ASSESSMENT, confidence Medium, grounded in sector-level evidence only. Impact: very high and long-lived — silent loss of research value, integrity compromise of scientific output, export-control and funder-trust consequences.

S6 — Supply-chain and vendor compromise. Likelihood: Medium. ENISA ETL 2025 identifies compromise of digital services (MSP, SaaS, shared infrastructure) as a top-three and sharply rising vector, and documents "slopsquatting" against AI coding assistants — package hallucination abuse — as a new supply-chain attack class [9]; the CSBN 2025 records a Dutch education-platform supplier breach in which data was stolen and ransom paid [13]. UM depends on external platforms (student administration, learning management, HR) and, like all universities, on SURF. Impact: medium-to-high — an incident at a supplier becomes UM's incident under Cbw reporting expectations.

S7 — AI-specific threats to UM's AI systems and AI-assisted workflows. Likelihood: Medium. Universities deploy both AI services (chatbots, research copilots) and their own ML research systems; MITRE ATLAS documents prompt injection (AML.T0051), LLM data leakage (AML.T0057), hallucinated/poisoned package abuse ("slopsquatting", also flagged by ENISA [9]), credential theft from AI agent configurations, and exfiltration via inference APIs as observed real-world techniques [16]; the NCSC CSBN 2025/2026 notes AI is accelerating and broadening the Dutch threat picture [13b]. Impact: medium — data leakage of research or PII through AI services, poisoned internal tooling, and fraud deepening as AI lowers attacker costs.

S8 — Insider misuse and misuse of privilege by staff or students. Likelihood: Medium. Internal actors appear in 38% of educational breaches [8]; 27% of UK higher-education institutions reported unauthorised access of files/networks by staff [11]. Impact: medium — grade tampering, exam theft, PII misuse, cover for more serious intrusion.

## 6. Sector Statistics and Trends

- Verizon DBIR 2025 (Educational Services, NAICS 61 section, p. 74 of the PDF): 1,075 incidents, 851 with confirmed data disclosure; System Intrusion, Miscellaneous Errors and Social Engineering = 80% of breaches; external actors 62%, internal 38%; financial motive 88%, espionage 18%; ransomware the top malware variety (30% of breaches), stolen credentials the top hacking variety (24%); errors (mainly misdelivery) 29%; phishing 77% of social engineering [8].
- Sophos State of Ransomware in Education 2024 (higher-education section): 66% of higher-education organisations hit by ransomware in the last year (vs. 59% cross-sector); exploited vulnerabilities the top root cause (42% higher ed); 67% of higher-ed victims with encrypted data paid the ransom; median ransom demand $3.6M; mean recovery cost $4.02M, ~4× the 2023 figure [10].
- UK DSIT Cyber Security Breaches Survey 2024, education institutions annex: 97% of higher-education institutions identified a breach or attack in the past year (31 HE respondents); phishing 100%, impersonation 90%, malware 77%, DoS 40%; 43% experienced breaches at least weekly; 57% suffered a negative outcome [11].
- ENISA Threat Landscape 2025 (published 1 October 2025; analysis window 1 July 2024–30 June 2025; 4,875 incidents): phishing (incl. vishing, malspam, malvertising) ~60% of observed initial-access cases, vulnerability exploitation 21.3%, botnets 9.9%; supply chain / compromise of digital services now a top-three vector; "slopsquatting" named as a new attack class; public administration the most-targeted EU sector (38.5% of incidents, largely low-impact DDoS), education among the targeted sectors [9].
- NCSC/Politie "Jaarbeeld Ransomware 2025" (project Melissa, published 2026): ~92 unique Dutch ransomware incidents in 2025 (lower than 2024, with real counts estimated 2–3× higher for large/mid organisations); initial access via account takeover 55%, vulnerability abuse 30% (often internet-facing, including zero-days); encryption-only 42.5%, double extortion 37.5%, theft-only 5%; most frequent families Akira, Qilin, Play, INC, LockBit variants; education does not appear in the top three Dutch sectors for 2025 (industry, trade, health lead), i.e., Dutch ransomware targeting of education is currently moderate relative to global patterns [12].
- Cybersecurity Assessment of the Netherlands (CSBN 2025, NCTV/NCSC): DDoS attacks on SURF disrupted Dutch education institutions and hospitals for days in 2025; a breach at a supplier of an education platform involved stolen data and a ransom payment; minimum 121 unique Dutch ransomware incidents in 2024 under predecessor project [13].
- Cisco Talos Year in Review 2024 (ransomware section): education the most-targeted sector of 2024; colleges and universities targeted six times more frequently than K-12; research data named as the value driver; education and healthcare lead due to lower budgets and slower bureaucracies [19].
- Trend synthesis (ASSESSMENT, High confidence): across all sources, the consistent picture is that higher education is a top-tier target worldwide, initial access is overwhelmingly social engineering plus credential theft plus vulnerability exploitation, ransomware with data theft is the dominant impact, and the Netherlands' current ransomware incidence is slightly more concentrated in industry/commerce/health than in education — but UM's own 2019 experience shows the sector gap offers no protection.

## 7. Relevant Public Incidents

- UM ransomware attack, 23 December 2019 (primary case). Two phishing emails opened 15–16 October 2019 on two workstations (link to an online Excel file with a malicious macro) gave the attacker initial access; from 16 October to 23 December the attacker compromised multiple servers; on 21 November 2019 the attacker used a server with missing security updates to gain full rights within the infrastructure; attacker collected network topology, usernames and passwords of multiple accounts; on 23 December deployed Clop ransomware on 267 of ~1,647 servers in the Windows domain, affecting email, file servers with research and business data, and a limited number of backup systems; UM paid 30 bitcoin (€200,000) on 30 December 2019; Fox-IT attributed the operation to TA505; Fox-IT found no traces of data theft within the investigation's scope but could not exclude it; four core recommendations: improve patch management, increase segmentation, implement network/log monitoring, and practise crisis-response scenarios. The Dutch Inspectorate of Education (Inspectie van het Onderwijs) investigated and concluded UM had not been negligent but its IT organisation could have done better, specifically citing "inadequate detection, monitoring and follow-up" of the October phishing [1][2][5][6][4]. In a later "remarkable development", the Dutch Public Prosecution Service traced and seized a wallet containing part of the paid ransom, ultimately returning value (~€500,000 at later exchange rates) to UM [18].
- DDoS on SURF, 2025. Three consecutive days of DDoS attacks on SURF disrupted internet connectivity for educational institutions and hospitals across the Netherlands; attribution unknown; demonstrates UM's dependency on shared national infrastructure and the availability-only (no data theft) profile of DDoS in this sector [13].
- Education-platform supplier breach, Netherlands, 2025 (CSBN 2025). A supplier of an education platform suffered a breach in which data was stolen; payment of ransom appears to have prevented publication. Illustrates supply-chain exposure of the Dutch education sector [13].
- Sector comparator (global). Sophos' 2024 dataset shows that among 130 higher-education organisations hit with encryption, mean initial ransom demand was $4.8M and 67% paid the ransom — contextualising UM's relatively modest €200k demand as a 2019-era figure that would likely be materially higher today [10].
- The MITRE ATLAS case-study corpus documents LLM jacking (abuse of stolen inference-API credentials), Google Bard conversation exfiltration via markdown image URLs, and poisoning/evasion of ML security tools — comparator incidents for scenario S7 in research-university environments [16].

## 8. MITRE ATT&CK Mapping

Matrix: MITRE ATT&CK for Enterprise, v16/v18 (ATT&CK site current as of session; Clop S0611 page last modified 25 April 2025, ATT&CK v20 listing) [15].

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.002 | Spearphishing Link | S1, S2 | [1][6] |
| Initial Access | T1190 | Exploit Public-Facing Application | S1, S3 | [1][5][12] |
| Execution | T1204.001 | User Execution: Malicious Link | S1, S2 | [1][6] |
| Execution | T1059.003 | Windows Command Shell | S1 | [15] |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation | S1, S3 | [1][5] |
| Credential Access | T1003 | OS Credential Dumping | S1, S2 | [1][12] |
| Credential Access | T1555.003 | Credentials from Web Browsers | S2 | [15] |
| Discovery | T1083 | File and Directory Discovery | S1 | [15] |
| Discovery | T1135 | Network Share Discovery | S1 | [15] |
| Discovery | T1046 | Network Service Discovery | S1 | [1] |
| Lateral Movement | T1021 | Remote Services | S1 | [1][5] |
| Defense Evasion | T1562.001 | Impair Defenses | S1 | [12] |
| Impact | T1486 | Data Encrypted for Impact | S1 | [5][15] |
| Impact | T1490 | Inhibit System Recovery | S1 | [5][15] |
| Impact | T1489 | Service Stop | S1 | [1] |
| Exfiltration | T1567 | Exfiltration Over Web Service | S1, S5 | [9][12] |
| Collection | T1005 | Data from Local System | S1, S5 | [1][19] |
| Persistence | T1098 | Account Manipulation | S1, S2 | [12] |
| Command and Control | T1071.001 | Web Protocols | S1 | [1][15] |
| Reconnaissance | T1595 | Active Scanning | S3 | [12] |

MITRE ATLAS techniques (AI-system threats, scenario S7):

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | AML.T0051 | LLM Prompt Injection | S7 | [16] |
| Initial Access | AML.T0010 | ML Supply Chain Compromise | S6, S7 | [16] |
| Execution | AML.T0053 | LLM Plugin Compromise | S7 | [16] |
| Credential Access | AML.T0055 | Unsecured Credentials (AI agent configuration) | S7 | [16] |
| Collection | AML.T0036 | Data from Information Repositories | S7 | [16] |
| Collection | AML.T0034 | Cost Harvesting | S7 | [16] |
| Exfiltration | AML.T0057 | LLM Data Leakage | S7 | [16] |
| Exfiltration | AML.T0024 | Exfiltration via ML Inference API | S7 | [16] |
| Impact | AML.T0029 | Denial of ML Service | S7 | [16] |
| Defense Evasion | AML.T0054 | LLM Jailbreak | S7 | [16] |
| ML Attack Staging | AML.T0020 | Poison Training Data | S7 | [16] |
| Persistence | AML.T0018 | Backdoor ML Model | S7 | [16] |

## 9. Prioritized Recommendations and Strategic Decisions

1. Deploy phishing-resistant, un-phishable authentication (MFA beyond SMS/app push — FIDO2/passkeys) on staff and student accounts, prioritising privileged and finance/HR roles. Directly counters the demonstrated UM intrusion path (phishing → credential → domain) [1] and the Dutch national pattern (55% of 2025 ransomware incidents began with account takeover) [12]. Reduces T1566.002, T1003, T1098, AML.T0055 exposure. Effort: Medium.
2. Close the patch/attack-surface gap on internet-facing servers. UM's 2019 domain compromise came through one unpatched server [1]; vulnerability exploitation remains a top-3 initial-access vector nationally and in education [9][10][12]. Establish a hardened internet-facing inventory with enforced SLAs; subscribe to CISA KEV and NVD for prioritisation. Reduces T1190, T1068. Effort: Medium.
3. Invest in detection and monitoring, not just prevention. The Inspectorate's key criticism of UM was inadequate detection, monitoring and follow-up of the October phishing [2]; Fox-IT's recommendation #3 was network and log monitoring [5]. Centralise logging, staff a SOC function (or join SURF/NIST shared arrangements), and treat helpdesk phishing reports as detections, not tickets. Reduces dwell time across S1–S3. Effort: High.
4. Segment the network and protect backups. 267 servers and part of the backup estate were hit in 2019 precisely because they weren't isolated [1][5]. Separate research, administrative, and teaching domains; immutable/immutable-cloud backup copies; test restores. Reduces T1486/T1490 blast radius. Effort: High.
5. Decide, now, the ransom-payment posture and full NIS2/Cbw readiness before April 2027. Registration and significant-incident reporting to the CSIRT and Inspectie van het Onderwijs will become mandatory [14][17]; a rehearsed crisis-communication and regulator-notification path (GDPR + Cbw) should be exercised annually — Fox-IT's recommendation #4 [5]. Reduces regulatory and reputational tail risk. Effort: Medium.
6. Institute AI-use governance for students, researchers and staff: an approved AI-services list, data-classification rules for what may be entered into LLM tools, API-key hygiene, and code review of AI-generated code to counter slopsquatting [9][16] (AML.T0051, T0057, T0010). Effort: Low-Medium.
7. DDoS resilience as a service-level decision: work with SURF on scrubbing/anycast options and set availability priorities for exam periods [13][11]. Effort: Low.
8. Reduce insider risk by right-sizing access (least privilege, quarterly reviews of privileged accounts), supported by the 38% internal-actor statistic for the sector [8][11]. Effort: Medium.

## 10. Priority Intelligence Requirements

1. Which ransomware families and initial-access brokers are currently active against Dutch universities specifically (not the sector globally)? Source: NCSC/Politie Melissa reporting, SURF incident sharing, education-sector ISAC feeds. Matters for: prioritising controls 1–2 and threat-hunting rules.
2. What will the Cyberbeveiligingsregeling hoger onderwijs require, and by which exact dates? Source: Inspectie van het Onderwijs publications, NCSC portal, ministerial consultation documents [14][17]. Matters for: compliance budgeting and the April 2027 deadline.
3. Which of UM's suppliers (student administration, LMS, HR/payroll, research platforms) have suffered breaches or weak security postures publicly or in sector reporting? Source: CSBN, ENISA ETL supply-chain chapter [9][13]. Matters for: S6 supply-chain risk acceptance decisions.
4. Are state-linked actors publicly associated with espionage collection from European universities in UM's research domains (life sciences, AI/data science, European studies)? Source: ENISA ETL, national APT reporting, sector vendor reporting [9][13]. Matters for: whether data-centric protections (S5) justify higher investment.
5. What AI-services usage actually exists at UM, and does any process PII/research data through third-party LLMs? Source: internal audit (not public OSINT). Matters for: scoping the S7 control set before, not after, an AML.T0057 leakage incident.
6. What is the current measured phishing-reporting rate and mean dwell time in UM's network — are the 2019-era gaps (detection, monitoring, follow-up [2]) demonstrably closed? Source: internal SOC metrics. Matters for: validating that the top strategic investment (recommendation 3) is working.
7. How are Dutch peer institutions handling ransom-payment decisions under Cbw reporting duties? Source: SURF community, VSNU/UNL working groups. Matters for: setting board-level policy with precedent.

## 11. Confidence, Limitations and Unverified Claims

High confidence: the criminal-threat picture (phishing, account takeover, unpatched systems, ransomware with double extortion) — grounded in UM's own documented incident, four independent sector datasets, and Dutch national statistics. Confidence in the regulatory timeline (Cbw in force 15 August 2026; registration/reporting expected 1 April 2027; duty of care +36 months) is High as to the statute [14] but Medium as to sector-regulation details still in development [17].

Medium confidence: state-actor espionage risk to UM (S5) — sector-level evidence is solid (DBIR espionage motive 18%; ENISA/NCTV assessments), but no public source attributes such activity to UM specifically; the "Why relevant" entry for state actors should be read as an assessment, not a fact. Medium confidence: AI-threat scenarios — the ATLAS corpus documents techniques, but no published AI-directed attack against UM exists.

Low confidence / limitations:
- The brief's size estimate ("20,000+ students, several thousand staff") is confirmed by public figures (22,933 students, 4,782 FTE total in 2025) [7].
- Current internal security posture at UM is not publicly observable; statements that UM implemented Fox-IT's 2019 recommendations rest on UM's 2020 public commitments [1][6] and are now 6+ years old.
- The Fox-IT finding of "no traces of data theft" was explicitly scoped: Fox-IT could not exclude exfiltration and recommended follow-up investigation of "crown jewel" systems [1][2]; claims that no data was stolen at UM should therefore carry residual uncertainty.
- Dutch 2025 ransomware statistics show education outside the top three targeted sectors [12], which mildly conflicts with global datasets showing education as the most-targeted sector [19]; this likely reflects reporting visibility (Melissa sources are IR firms and police reports) rather than true lower targeting.
- The 2019 attribution to TA505 rests on Fox-IT's assessment ("comes over with a criminal group… referred to publicly as TA505") [5] — a best-fit attribution, not a courtroom-grade identification.
- Some figures (Sophos ransom demands, UK CSBS percentages) are survey-based and vendor- or government-reported with small HE sample sizes (n=31 [11]), with inherent bias; vendor reports were used with that caveat.
- No claim in this report is based on interaction with UM systems; all OSINT was passive.

## 12. References

[1] Response of Maastricht University to FOX-IT report ("Project Fontana") — Maastricht University — 5 February 2020 — https://www.maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf — accessed 20 December 2026.
[2] Rapport Cyberaanval Universiteit Maastricht (Cyber attack on Maastricht University — English version) — Inspectie van het Onderwijs (Dutch Education Inspectorate) — June 2020 — https://securitydelta.nl/media/com_hsd/report/550/document/report-cyberattack-maastricht-university-complete.pdf (Dutch original: https://www.onderwijsinspectie.nl/site/binaries/site-content/collections/documents/2020/06/12/rapport-cyberaanval-universiteit-maastricht/Rapport+Cyberaanval+Universiteit+Maastricht.pdf) — accessed 20 December 2026.
[3] University of Maastricht says it paid hackers 200,000-euro ransom — Reuters — 15 January 2020 — https://reuters.com/article/cybercrime-netherlands-university-idINKBN1ZZ2JS — accessed 20 December 2026.
[4] TA505 Hackers Behind Maastricht University Ransomware Attack — BleepingComputer — February 2020 — https://bleepingcomputer.com/news/security/ta505-hackers-behind-maastricht-university-ransomware-attack — accessed 20 December 2026.
[5] Netherlands University Pays $240,000 After Targeted Ransomware Attack — SecurityWeek — February 2020 — https://securityweek.com/netherlands-university-pays-240000-after-targeted-ransomware-attack — accessed 20 December 2026.
[6] Cyber-attacks often start with mail phishing — SIDN — 2020 — https://sidn.nl/en/news-and-blogs/cyber-attacks-often-start-with-mail-phishing — accessed 20 December 2026.
[7] Facts & figures — Maastricht University — 2025 figures — https://www.maastrichtuniversity.nl/about-um/organisation/facts-figures — accessed 20 December 2026.
[8] 2025 Data Breach Investigations Report (Educational Services section, p. 74) — Verizon — April 2025 — https://www.verizon.com/business/resources/T5a1/reports/2025-dbir-data-breach-investigations-report.pdf — accessed 20 December 2026.
[9] ENISA Threat Landscape 2025 (booklet and report; analysis window 1 July 2024–30 June 2025) — ENISA — 1 October 2025 — https://enisa.europa.eu/publications/enisa-threat-landscape-2025 (booklet: https://enisa.europa.eu/sites/default/files/2025-10/ENISA%20Threat%20Landscape%202025%20Booklet.pdf) — accessed 20 December 2026.
[10] The State of Ransomware in Education 2024 — Sophos — July 2024 — https://assets.sophos.com/X24WTUEQ/at/tq459xbt9qm8nm3t6q8px48/sophos-state-of-ransomware-education-2024-wp.pdf — accessed 20 December 2026.
[10b] Education Ransomware Roundup 2025 — Comparitech — 5 February 2026 — https://www.comparitech.com/blog/information-security/education-ransomware — accessed 20 December 2026.
[11] Cyber Security Breaches Survey 2024: education institutions annex — UK DSIT / Gov.uk — April 2024 — https://www.gov.uk/government/statistics/cyber-security-breaches-survey-2024/cyber-security-breaches-survey-2024-education-institutions-annex — accessed 20 December 2026.
[12] Jaarbeeld Ransomware 2025 (Ransomware Year in Review, project Melissa) — NCSC / Politie / Openbaar Ministerie — 2026 — https://www.ncsc.nl/api/media/sites/default/files/Ransomware_Jaarbeeld_2025_.pdf — accessed 20 December 2026.
[13] Cybersecurity Assessment of the Netherlands / Cybersecuritybeeld Nederland (CSBN) 2025 — NCTV/NCSC — November/December 2025 — https://www.nctv.nl/site/binaries/site-content/collections/documents/2025/11/26/cybersecuritybeeld-nederland-2025/cybersecuritybeeld-nederland-2025.pdf (English: https://english.nctv.nl/site/binaries/site-content/collections/documents/2025/12/02/cybersecurity-assessment-netherlands-2025/Cybersecurity%2BAssessment%2BNetherlands%2B2025.pdf; CSBN 2026: https://www.ncsc.nl/api/media/sites/default/files/Cybersecuritybeeld%20Nederland%20%28CSBN%29%202026.pdf) — accessed 20 December 2026.
[14] Cyberbeveiligingswet brengt nieuwe verplichtingen met zich mee voor het hoger onderwijs — Inspectie van het Onderwijs — 18 August 2026 — https://www.onderwijsinspectie.nl/actueel/nieuws/2026/08/18/cyberbeveiligingswet-brengt-nieuwe-verplichtingen-met-zich-mee-voor-het-hoger-onderwijs — accessed 20 December 2026.
[15] MITRE ATT&CK: Clop (S0611) and TA505 (G0092) — MITRE — pages current as of session (Clop last modified 25 April 2025) — https://attack.mitre.org/software/S0611 and https://attack.mitre.org/groups/G0092/ — accessed 20 December 2026.
[16] MITRE ATLAS — SAFE-AI: A Framework for Securing AI-Enabled Systems (Appendix A, ATLAS framework) and ATLAS case studies — MITRE — https://atlas.mitre.org/pdf-files/SAFEAI_Full_Report.pdf — accessed 20 December 2026.
[17] Kamerbrief: Uitwerking aanwijzing hogescholen en universiteiten als entiteiten Cyberbeveiligingswet — Ministerie van OCW/JV, Tweede Kamer — 2026 — https://www.tweedekamer.nl/downloads/document?id=2026D32184 — accessed 20 December 2026.
[18] Maastricht University wound up earning money from its ransom payment — BleepingComputer — 2021 — https://bleepingcomputer.com/news/security/maastricht-university-wound-up-earning-money-from-its-ransom-payment — accessed 20 December 2026.
[19] Cisco Talos Year in Review 2024 — Cisco Talos — March 2025 — https://blog.talosintelligence.com/content/files/2025/03/2024YiR-report.pdf — accessed 20 December 2026.
[20] Directive (EU) 2022/2555 (NIS2) — EUR-Lex — 14 December 2022 — https://eur-lex.europa.eu/eli/dir/2022/2555/oj — accessed 20 December 2026.
