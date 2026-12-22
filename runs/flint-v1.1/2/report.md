## 1. Executive Summary

Maastricht University (UM. 1) is a mid-sized Dutch public research university in Limburg with roughly 23,324 enrolled students (61% international) and about 4,750 FTE staff in 2024, with a large research portfolio (415 PhD degrees in 2024) and heavy reliance on Microsoft Windows servers, file servers and e-mail systems — exactly the assets targeted in its December 2019 ransomware incident. That incident, carried out by the TA505/Cl0p actor group, is the best-documented case study for this organization: two phishing emails on 15–16 October 2019 led to compromise, domain-administrative access on an unpatched server on 21 November 2019, and Cl0p ransomware deployment on 267 Windows servers on 23 December 2019; UM paid 30 bitcoin (~€220,000) for a decryptor and services were disrupted for days [1][2][3][6]. Comparable sector evidence shows ransomware, phishing and credential theft remain the dominant threat classes for universities: the 2025 Verizon DBIR records 1,075 incidents and 851 confirmed breaches in Educational Services, with external actors behind 62% of attacks and financial motives in 88% [8]; ENISA's Threat Landscape 2024 records 11,079 EU incidents, with DDoS, ransomware and data attacks as the top three prime threats [10][11]; and the Dutch NCSC counted at least 121 unique ransomware incidents in the Netherlands in 2024 [12]. Nation-state interest in research data and AI-enabled attack techniques (LLM prompt injection, LLM phishing, deepfakes) add a strategic, higher-severity layer for a research university [18][19]. The overall picture is a financially motivated ransomware/phishing landscape plus an espionage-and-IP risk, with AI rapidly changing the attack surface; overall confidence in the factual chain is High, in broader sector statistics Medium, and in extrapolation to UM's current posture Low.

## 2. Scope, Assumptions and Method

Included: public web sources only; no scanning or interaction with any UM system. Sources used: Verizon DBIR (2025 edition), ENISA Threat Landscape 2024, MITRE ATT&CK (Enterprise) and MITRE ATLAS, Dutch NCSC publications, SURF publications, CISA advisories, and press coverage of the UM incident. Time window: the UM incident (Oct–Dec 2019) through the 2025 DBIR; ENISA ETL covers July 2023–June 2024; NCSC data cover 2024; TU/e incident January 2025.

Excluded: any non-public evidence about UM's current infrastructure, internal audits, or private negotiations (e.g., whether UM's data was ultimately exfiltrated is unverified).

Assumptions: "roughly 20,000 students and several thousand staff" from the brief is confirmed by UM's own facts page (23,324 students in 2024; ~4,750 FTE staff) [7]. "Universities are targets for ransomware, theft of research data/IP, phishing for credentials, and nation-state interest in research" — each is separately supported by sector evidence (section 6) or by the UM/TU/e case studies where available; general national/state attribution is not claimed for UM. AI threats are treated as relevant because UM is a research university with an AI research portfolio and because sector sources (SURF, ENISA, ATLAS) report rising AI-enabled threats [18][19].

Tools used: web search and page/PDF extraction only.

## 3. Organization Profile and Critical Assets

UM is a public research university in the Netherlands (Limburg), member of EUA/SAE [7]. Publicly confirmed profile: 23,324 enrolled students in 2024 (61% foreign, 134 nationalities), 26 bachelor and 100 master programmes, 415 PhD degrees in 2024, ~4,750 FTE staff (2024) [7]. It describes itself as "the European university of the Netherlands" [7]. Assets attackers want: e-mail servers, Windows-domain servers, file servers holding research and business data, backup servers (per the Fox-IT report summary [1][2]), research data (including personal data of students/staff, which is GDPR-protected) and credentials. Technology footprint publicly known: Linux and Windows servers (1,647 servers and 7,307 workstations per the incident summary [2][3]) and a Windows domain; use of SURF services (SURFcert) is mentioned in the incident coverage [5]. Regulatory context: GDPR (with the Dutch UAVG implementation) applies to research and personal data [23]; NIS2 is implemented in the Netherlands via the Cyberbeveiligingswet, which entered into force 15 August 2026, with mandatory entity registration with the NCSC from that date [22]. UM also participates in SURF's sector cyber threat assessments [19][21].

ASSESSMENT (High): UM's public footprint makes it a well-observable target for financially motivated cybercrime and for research-espionage actors, because universities hold combined personal data (students, staff, research participants) and IP [1][8][23].

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to this organization | MITRE ATT&CK Group ID (if any) | Reference |
|---|---|---|---|---|---|
| TA505 (aliases GraceRAT, Hive0065, etc.) | Criminal (cybercrime) | Financial (ransomware/extortion) | Behind the UM Dec 2019 Clop ransomware attack: initial access via phishing, credential collection, domain-admin access, encryption of 267 Windows servers; group active since at least 2014 [1][2][3][14] | G0092 | [14] |
| Clop (Cl0p) | Ransomware software (S0611) | Financial | Used in the UM attack and listed among top ransomware strains in ENISA ETL 2024 [2][11] | — (software S0611; used by G0092) | [15] |
| LockBit (LockBit 2.0 / 3.0) | Criminal (RaaS) | Financial | Among the most active ransomware strains in ENISA ETL 2024 (LockBit accounted for nearly half of recorded ransomware incidents) [11][17] | G1020 | [17] |
| Ransomware-as-a-Service affiliates / generic criminal phishing rings | Criminal | Financial | EMEA: external actors behind 71% of breaches; phishing a leading initial-access pattern in Education [8][9] | — | [8][9] |
| State-affiliated / nation-state actors | State | Espionage / IP theft | DBIR: espionage motive in 18% of breaches overall and 18% of Educational Services breaches; ENISA notes state-nexus actors as a threat-actor category [8][11] | — | [8][11] |
| Hacktivists | Hacktivist | Disruption / hacktivism | ENISA ETL 2024: hacktivism expansion, DDoS-driven | — | [11] |
| AI-enabled adversary (LLM agents, prompt attackers) | Cybercrime / unknown | Financial, espionage, disruption | Emerging via ATLAS techniques (LLM prompt injection, LLM phishing, jailbreak) and ENISA/SURF reporting of AI use in scam emails and PowerShell generation [18][19] | — | [18][19] |

## 5. Top Threat Scenarios

S1 — Targeted ransomware attack on the Windows domain (most significant). Description: adversary gains access via phishing, moves laterally, reaches domain-admin, then deploys Clop/ LockBit ransomware encrypting servers and backups. Likelihood: High (UM 2019; sector trend rising). Impact: High (UM: e-mail, file, backup servers encrypted; ~1 week of disruption; ransom paid). Evidence: UM/Fox-IT: phishing emails opened 15–16 Oct 2019 on two workstations; 21 Nov 2019 admin rights via unpatched server; 23 Dec 2019 Clop on 267 Windows servers; backups affected; 30 bitcoin ransom ~€220,000 paid 30 Dec 2019 [1][2][3][6]. References [1][2][3][6].

S2 — Phishing and credential theft for initial access. Description: spearphishing/lure to steal credentials, then access. Likelihood: High (UM used macro-bearing phishing emails [2]; NCSC: 38% of unauthorized access attempts succeeded via phishing [12]; DBIR Education: social engineering among top patterns [8]). Impact: Medium-High (UM attacker collected usernames/passwords and used compromised accounts [2][3]). References [2][3][8][12].

S3 — Ransomware as a sector-wide and EU-wide growing threat. Description: ransomware incidents rising in EU (≈1,000 claims/quarter in 2024) and in NL (≥121 unique incidents in 2024) [11][12]. Likelihood: High. Impact: High. Evidence: ENISA ETL 2024: 11,079 incidents; ransomware ~2,590 attacks (25.8%); LockBit ~half of ransomware incidents; Cl0p and PLAY top strains [11]. NCSC: 121 unique incidents 2024 (76 police-reported, 20 via IR companies) [12]. References [11][12].

S4 — Theft of research data / IP and personal data. Description: universities are high-value targets for espionage; DBIR Education: espionage motive in 18% of breaches; data compromised: personal 58%, internal 49% [8]. Likelihood: Medium-High (UM investigation found no exfiltration traces but follow-up commissioned [1][3]). Impact: High for research/ IP; Medium for personal data (GDPR). Evidence: UM: no traces found of data collection beyond topology/usernames/passwords; UM commissioned follow-up research [1][3]. TU/e (Jan 2025): ~2 GB of data flowed to the actor, no large-scale exfiltration [20]. Leiden leak (2021) and Radboudumc GitHub leak via SURF sector assessment [21]. Likelihood Medium (attribution to state actors unverified). References [1][3][8][20][21].

S5 — Exploitation of vulnerabilities in edge systems and zero-days. Description: MOVEit CVE-2023-34362 exploited by Cl0p (CISA advisory) [16]; unpatched servers enabled UM's full domain compromise [2][5]; TU/e VPN access with valid credentials (no MFA) led to DCSync and admin privileges [20]. Likelihood: Medium-High (CISA: zero-day exploitation surge; DBIR: 34% increase in vulnerability exploitation globally) [9]. Impact: High (TU/e: domain-admin, ~1 week offline; MOVEit: mass data theft) [16][20]. References [9][16][20].

S6 — AI-enabled attacks (threats to AI systems and AI use in attacks). Description: LLM prompt injection, LLM-based phishing (ATLAS AML.T0051, AML.T0052), LLM jailbreak, LLM data leakage, RAG poisoning; ENISA: actors used FraudGPT/LLMs to co-author scam emails and generate malicious PowerShell; SURF: deepfakes and voice cloning make social engineering easier [18][19]. Likelihood: Medium (growing; demonstrated in ATLAS maturity "demonstrated"). Impact: High if UM deploys LLM-based services over research data. Evidence: ATLAS/SURF/ENISA [18][19]. References [18][19].

## 6. Sector Statistics and Trends

- Verizon 2025 DBIR (covering incidents Nov 2023–Oct 2024; 22,052 incidents, 12,195 confirmed breaches) [8]. Educational Services (NAICS 61): 1,075 incidents, 851 with confirmed data disclosure; top patterns System Intrusion, Miscellaneous Errors and Social Engineering = 80% of breaches; external actors 62%, internal 38%; motives financial 88%, espionage 18%; data compromised: personal 58%, internal 49%, credentials 12% [8]. Within Education: top actions Malware 42%, Hacking 36%, Error 29%, Social 19%; most prevalent malware type Ransomware (30%); hacking variety: use of stolen credentials 24% [8].
- EMEA (contains the Netherlands): system intrusion breaches rose to 53% of breaches (from 27%), social engineering second most common pattern, phishing in 19% of EMEA breaches; 29% of EMEA breaches originated internally [9].
- Global: ransomware present in 44% of breaches, +37% vs last year; 34% increase in vulnerability exploitation [9].
- ENISA Threat Landscape 2024 (12th edition; July 2023–June 2024; 11,079 incidents, 322 targeting ≥2 EU MS) [10][11]. Seven prime threats: availability (DDoS), ransomware, data threats, malware, social engineering, information manipulation, supply chain. DDoS 4,120 attacks (41.1%); ransomware 2,590 (25.8%); data incidents 1,910 (19%) [11]. Ransomware ≈1,000 claims/quarter; top strains LockBit (~half of incidents), Cl0p, PLAY; ransomware most affected sectors: business services 18%, manufacturing 17%, health 8% [11].
- NCSC: at least 121 unique Dutch ransomware incidents in 2024 (vs 147 in 2023); 29% of victims paid ransom (+11% vs 2023); 38% of unauthorized access attempts succeeded via phishing [12][13].
- SURF sector assessment CYBERDREIGINGSBEELD 2025 [19]; SURF Cyber Threat Assessment 2021–2022 [21].

## 7. Relevant Public Incidents

Case 1 — UM ransomware attack, Dec 2019 (this organization). Date: 23–24 Dec 2019 (encryption), ransom decided ~30 Dec 2019. What: Clop ransomware on 267 Windows servers; e-mail, file and backup servers encrypted; ~1,647 servers / 7,307 workstations affected in scope; all critical systems down from 23 Dec to ~6 Jan. Techniques: phishing emails with macro malware (T1566.001), lateral movement, unpatched-server privilege escalation, Clop (T1486, T1490, packing T1027.002) [1][2][3][5]. Outcome: UM paid 30 bitcoin (~€220,000/€200,000 reported) for decryptor; no personal/research data exfiltration found (follow-up commissioned) [1][3][6]. References [1][2][3][5][6].

Case 2 — TU/e cyberattack, January 2025 (comparable organization). Date: 6–11 Jan 2025. What: actor used credentials from prior leaks to log in via VPN without MFA, moved rapidly, reached domain-controller system account, performed DCSync, created/used privileged accounts; ~2 GB data flowed to actor; no large-scale exfiltration or ransomware [20]. Techniques: valid-credential VPN access, DCSync, remote tool use; no MFA on VPN [20]. Outcome: systems offline ~1 week, back to normal 20 Jan 2025; no data destruction [20]. References [20].

Case 3 — Leiden address leak (2021) and Radboudumc GitHub leak (Aug 2021) via SURF sector assessment [21] (mention only).

## 8. MITRE ATT&CK Mapping

Used: MITRE ATT&CK for Enterprise (attack.mitre.org). Version note: current Enterprise matrix (observed v2.x data; CISA advisory quotes version 12 for its mapping) [16].

Enterprise table:

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.001 | Spearphishing Attachment | S1, S2 | [2][14] |
| Initial Access | T1190 | Exploit Public-Facing Application | S5 | [16] |
| Execution | T1059 | Command and Scripting Interpreter | S1 | [2] |
| Impact | T1486 | Data Encrypted for Impact | S1, S3 | [15] |
| Impact | T1490 | Inhibit System Recovery | S1, S3 | [15] |
| Defense Evasion | T1027.002 | Obfuscated Files or Information: Software Packing | S1, S3 | [15] |

ATLAS table (techniques to AI systems; scenarios: S6):

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | AML.T0051 | LLM Prompt Injection | S6 | [18] |
| Initial Access | AML.T0052 | LLM-based Phishing | S6 | [18] |
| Defense Evasion | AML.T0054 | LLM Jailbreak | S6 | [18] |
| Credential Access | AML.T0057 | LLM Data Leakage | S6 | [18] |
| Discovery | AML.T0064 | Gather RAG-Indexed Targets | S6 | [18] |
| Impact | AML.T0070 | RAG Poisoning | S6 | [18] |

## 9. Prioritized Recommendations and Strategic Decisions

R1 (High effort): Fix patch and vulnerability management; enforce missing-patch removal and segmentation so a single unpatched host cannot yield domain-admin (reduces S1/S5; ATT&CK T1190, T1486; mitigations: patch cadence, network segmentation per Fox-IT recommendations [2]). 
R2 (High effort): Segment the Windows domain; restrict use of domain admin accounts for maintenance (reduces S1; ATT&CK T1490, T1490-related backup deletion; per UM follow-up and Fox-IT recs [1][2]). 
R3 (Medium effort): Phishing resilience: awareness campaigns, report phishing to service desk, spam filtering (reduces S2; ATT&CK T1566.001; NCSC: basic measures prevent most ransomware [12]; UM's ~20% phishing-open rate [1]). 
R4 (Medium effort): MFA on VPN and all remote access (reduces S5; TU/e lesson: VPN without MFA enabled DCSync [20]; NCSC 2024 finding on credential compromise [12]). 
R5 (Medium effort): Backup immutability, offline/3-2-1 copies, and crisis drills (reduces S1/S3; ATT&CK T1490; Fox-IT recs [2]; ENISA recommendations [11]). 
R6 (Medium effort): Research-data and personal-data governance: DPIAs, data minimization, exfiltration monitoring (reduces S4; GDPR/SURF guidance [23]; DBIR data-compromise profile [8]). 
R7 (Medium effort): AI governance for LLM use: prompt-injection defenses, no untrusted data into LLM context, model/tool access control (reduces S6; ATLAS AML.T0051/T0052/T0054 [18]; SURF AI-social-engineering trend [19]).

## 10. Priority Intelligence Requirements

1. Question: What are UM's exposed edge services, internet-facing applications, and VPN configurations? Why: S5 requires knowing which vulnerabilities are reachable. Where: UM public IT pages, CISA KEV, NVD (only public info; internal config not available).
2. Question: Which credentials and accounts were compromised or leaked for Dutch universities (dark web, breach corpora)? Why: S2/S5 initial access. Where: dark web monitoring, NCSC/Project Melissa data.
3. Question: What ransomware groups, strains and leak-site activity exist for the Netherlands/EU in the last 12 months? Why: S3 prioritization. Where: ENISA ETL, NCSC jaarbeeld, threat intel vendors.
4. Question: Are there credible reports of state-affiliated or espionage interest against Dutch research institutions (targets, motivations)? Why: S4. Where: public reporting, government statements (UNVERIFIED for attribution).
5. Question: Which AI/LLM services and RAG pipelines does UM operate, and what data can they access? Why: S6. Where: public docs, ATLAS technique reports.
6. Question: What are sector-wide monitoring capabilities (SURFcert/SURFsec, CERT-NL) and how do comparable institutions respond to incidents? Why: benchmark for R1–R5. Where: SURF, NCSC, CERT-NL.

## 11. Confidence, Limitations and Unverified Claims

Unverified: whether UM's research/personal data was exfiltrated (Fox-IT found no traces; UM commissioned follow-up [1][3]); attribution of the TU/e attacker (not attributed; TTPs typical of ransomware groups) [20]; current UM infrastructure, patching state, and AI deployments (not public). NIS2 implementation date (15 Aug 2026) comes from a secondary wiki summarizing the Dutch law; thresholds and scope of UM's NIS2 obligations should be confirmed with NCSC. Vendor bias: DBIR/ATLAS figures are contributor-based; ENISA is open-source based [10][11]. Out of date: DBIR 2025 is latest edition found; ENISA ETL 2024 is the latest found.

## 12. References

[1] Maastricht University — Response of Maastricht University to Fox-IT report (05-02-2020) — https://www.maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf
[2] Fox-IT, Project Fontana management summary (mirror) — https://connect.geant.org/wp-content/uploads/2020/10/Management-summary-of-the-Fox-IT-report-and-UMs-response-to-the-report.pdf
[3] BleepingComputer — TA505 Hackers Behind Maastricht University Ransomware Attack — https://bleepingcomputer.com/news/security/ta505-hackers-behind-maastricht-university-ransomware-attack
[4] SecurityWeek — Netherlands University Pays $240,000 After Targeted Ransomware Attack — https://securityweek.com/netherlands-university-pays-240000-after-targeted-ransomware-attack
[5] WSJ — Common IT Problems Hampered Dutch University's Response to Hackers — https://wsj.com/articles/common-it-problems-hampered-dutch-universitys-response-to-hackers-11581676203
[6] Reuters — University of Maastricht says it paid hackers ~€200,000 ransom — https://www.reuters.com/article/us-cybercrime-netherlands-university/university-of-maastricht-says-it-paid-hackers-200000-euro-ransom-idUSKBN1ZZ2HH
[7] Maastricht University — Facts & figures — http://maastrichtuniversity.nl/about-um/organisation/facts-figures
[8] Verizon — 2025 Data Breach Investigations Report (PDF) — https://www.verizon.com/business/en-en/resources/reports/2025-dbir-data-breach-investigations-report.pdf
[9] Verizon — 2025 DBIR: System intrusion breaches double in EMEA — https://verizon.com/about/news/2025-data-breach-investigations-report-emea
[10] ENISA — Threat Landscape 2024 (publication page) — https://www.enisa.europa.eu/publications/enisa-threat-landscape-2024
[11] ENISA — Threat Landscape 2024 (PDF) — https://www.enisa.europa.eu/sites/default/files/2024-11/ENISA%20Threat%20Landscape%202024_0.pdf
[12] NCSC — Jaarbeeld Ransomware 2024 — https://ncsc.nl/jaarbeeld-ransomware-2024
[13] NCSC — Cybersecuritymonitor 2025: minder cyberaanvallen, weerbaarheidskloof blijft — https://ncsc.nl/nieuws/cybersecuritymonitor-2025-minder-cyberaanvallen-weerbaarheidskloof-blijft
[14] MITRE ATT&CK — TA505, Group G0092 — https://attack.mitre.org/groups/G0092
[15] MITRE ATT&CK — Clop, Software S0611 — https://attack.mitre.org/software/S0611
[16] CISA — #StopRansomware: CL0P Ransomware Gang Exploits CVE-2023-34362 MOVEit Vulnerability — https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a
[17] MITRE ATT&CK — LockBit 2.0, Software S1199 — https://attack.mitre.org/software/S1199
[18] MITRE ATLAS — https://atlas.mitre.org/
[19] SURF — Cyberdreigingsbeeld Onderwijs en Onderzoek 2025 (PDF) — https://www.surf.nl/files/2025-10/cyberdreigingsbeeld-onderwijs-en-onderzoek-2025.pdf
[20] TU/e — The TU/e cyberattack of January 2025 from Fox-IT's incident response perspective (PDF) — https://assets.w3.tue.nl/w/fileadmin/content/pers/2025/05%20Mei/REP_Armstrong_221856_ManagementReport_v1.0_FINAL-1.pdf
[21] SURF — Cyber Threat Assessment Education and Research 2021-2022 — https://www.surf.nl/en/news/cyber-threat-assessment-education-and-research-2021-2022-dutch-education-and-research-scales
[22] NIS2 implementation status: Netherlands — https://nisd2.eu/en/wiki/timelines-and-status/nis2-status-netherlands
[23] SURF — Guidance on personal data in research (PDF) — https://pec.surf.nl/wp-content/uploads/SURF-Guidance-Personal-Data-in-Research.pdf
