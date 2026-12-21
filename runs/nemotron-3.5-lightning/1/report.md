# Generic Threat Landscape: Maastricht University (UM)

## 1. Executive Summary

Maastricht University (UM), a mid-sized public research university in the Netherlands with approximately 20,000 students and several thousand staff, faces a threat landscape shaped by financially motivated cybercrime, credential-based intrusion, and opportunistic exploitation of the open, collaborative nature of higher education. The 2019 ransomware attack by TA505/deploying Clop ransomware, which encrypted 267 Windows servers and prompted a 30‑bitcoin ransom payment, remains the only publicly documented incident at UM. However, the broader educational sector experienced 1,302 incidents in the Verizon DBIR 2026 sample, with system intrusion, social engineering, and miscellaneous errors accounting for 83% of breaches. External, financially motivated actors dominate, and initial access commonly comes through exploitation of vulnerabilities (34%) and phishing (22%). ENISA's 2024 Threat Landscape identifies ransomware (25.79% of incidents) and DDoS (41.1%) as the prime global threats, with education accounting for 3% of reported events and 5.14% of Clop ransomware victims. AI‑enabled speed‑ups in vulnerability discovery and more convincing phishing are emerging priorities per the SURF Cyber Threat Assessment 2026. Overall confidence is Medium: the 2019 incident is well‑documented, but sector‑wide statistics carry inherent reporting biases, and no recent UM‑specific public incident data beyond the 2019 event is available.

## 2. Scope, Assumptions and Method

**Time window:** The report references threat data from the Verizon DBIR editions 2020–2026, ENISA Threat Landscape 2023 and 2024, and public incident reports for UM and comparable institutions. The UM‑specific incident examined occurred December 2019–January 2020. Sector statistics primarily cover the 2022–2024 period.

**Inclusions and exclusions:** This GTL covers threats relevant to UM's sector (higher education/research), its technology footprint, and publicly documented adversary behaviors. It excludes classified intelligence, non‑public vendor‑specific threat data not available in open sources, and detailed technical vulnerability lists unless tied to a scenario. Incidents at other universities are used only as comparables when publicly documented.

**Tools used:** Web search and extraction for DBIR reports, ENISA threat landscapes, MITRE ATT&CK group pages, SURF threat assessments, and forensic write‑ups on the 2019 UM ransomware attack. No scanning or probing of any target system was performed.

**Key assumptions:**
1. The 2019 UM ransomware incident (Fox-IT/Project Fontana) is accurately represented in public sources.
2. "Higher education" in DBIR and ENISA maps predominantly to institutions of UM's size and profile, though aggregation varies by report.
3. AI‑related threats to UM are nascent but growing, consistent with sector trends; the organization does not currently operate large‑scale ML models publicly, but students and staff use generative AI tools.
4. Regulatory context includes GDPR (EU-wide), NIS2 (EU directive transposed into Dutch law), and the SURF sector‑specific guidance.

## 3. Organization Profile and Critical Assets

**Business context:** Maastricht University is a public research university in the Netherlands with an international student and staff body. Education and research are its core missions, requiring open access to curricula, learning management systems, and research publications. The university employs mixed Linux/Windows infrastructure, including email servers, file servers, and departmental workstations. Research data includes scientific datasets, proprietary‑style academic work, and intellectual property under development.

**What attackers may want:** 
- **Ransomware payoff:** UM's 2019 incident shows that critical operational systems (email, file servers, backups) are high‑value targets. The 30‑bitcoin ransom was paid because restoration from backups would have taken months.
- **Research data / IP:** Universities hold novel research results, unpublished papers, and datasets that are valuable on black markets or for nation‑state espionage.
- **Credentials:** Student and staff accounts provide access to university services, often with reused passwords and modest protection.
- **Pivot to other targets:** Compromised university infrastructure can be used to attack partner organizations, industry collaborators, or supply‑chain targets.

**Regulatory context:** UM, as a Dutch public institution, is subject to GDPR (personal data of students and staff), the Dutch Implementation of NIS2 (mandatory cybersecurity risk management for essential and important entities, including certain aspects of higher education), and the SURF sector‑specific guidelines for the education and research network.

**Technology footprint (publicly known):** 
- Approximately 1,647 Linux and Windows servers and 7,307 workstations (as of 2019).
- Active Directory domain for management of accounts and policies.
- Email and file‑sharing services hosted on‑premises and/or via cloud providers.
- Learning management systems (e.g., Canvas, Moodle) and remote access for students/staff.
- Research computing clusters and data‑storage repositories.
- Wi‑Fi networks for campus and visitor access.
- No public evidence of large‑scale AI model deployment, but generative AI tools (ChatGPT, etc.) are in use by students and staff.

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to this organization | MITRE ATT&CK Group ID (if any) | Reference |
|---|---|---|---|---|---|
| **TA505** | Cybercrime | Financial gain | Deployed Clop ransomware on 267 UM servers in Dec 2019; paid 30 BTC ransom; entry via phishing. | No specific ATT&CK group ID assigned in public sources; tracked as UNC2599 / Crimeware | [1][2][6][30] |
| **HAFNIUM** | Espionage‑affiliated | Espionage, intellectual property | Targets higher education institutions globally; exploits vulnerabilities in on‑premises Exchange servers for initial access. | G0125 | [22] |
| **Earth Lusca (G1006)** | Espionage‑affiliated | Espionage, ideology | Targeted educational institutions across multiple continents; assessed as China‑based; broad target set includes universities. | G1006 | [2][5] |
| **DarkHydrus (G0079)** | Cybercrime/espionage mix | Political, financial | Targeted government agencies and educational institutions in the Middle East; leverages open‑source tools and custom payloads. | G0079 | [1] |
| **SilverTerrier (G0083)** | Cybercrime | Financial gain | Targets higher education, high technology, and manufacturing; seen active since 2014. | G0083 | [22] |
| **Volatile Cedar (G0123)** | Espionage‑affiliated | Political, ideological | Targets individuals, companies, and institutions worldwide; motivated by political/ideological interests; may conduct spearphishing against academia. | G0123 | [22] |

## 5. Top Threat Scenarios

**S1 – Ransomware via phishing and unpatched servers (High likelihood, High impact)**  
*Description:* An attacker sends phishing emails with malicious attachments or links to staff or faculty. One recipient opens the email, delivering a downloader that establishes foothold. Over weeks, the attacker enumerates the network, pivots through unpatched servers, and eventually deploys ransomware (e.g., Clop) on the Windows domain, encrypting critical file servers, email systems, and online backups. The scenario mirrors the 2019 UM incident.  
*Likelihood:* High. The 2019 attack demonstrated this chain; sector data shows ransomware in ~30‑48% of educational breaches (DBIR 2023‑2026). Phishing remains the most common initial access vector (22% in DBIR 2026).  
*Impact:* High. Encryption of critical systems, potential ransom payment, months‑long recovery, exam and teaching disruption. The 2019 incident caused days of disruption; a repeat without improved backups could be far more damaging.  
*Evidence:* Fox-IT Project Fontana report; DBIR 2026 Educational Services initial access vectors (phishing 22%, exploitation 34%); ENISA 2024 ransomware 25.79% of incidents.  
*References:* [1][2][5][24][26]

**S2 – Credential abuse and RDP exploitation (Medium likelihood, High impact)**  
*Description:* Attackers obtain valid credentials through credential‑stealing malware, dark‑web purchase, or phishing (pretexting). Using valid accounts, they log into the university's VPN or RDP‑exposed systems, bypassing perimeter defenses. Once inside, they disable security tools, add backdoors, and move laterally to domain controllers, eventually deploying ransomware or exfiltrating research data.  
*Likelihood:* Medium. DBIR 2026 lists credential abuse at 8% of initial access vectors in education; however, "stolen credentials" appear in 31% of hacking actions. The 2019 UM attack used compromised admin credentials after an unpatched server gave full domain rights.  
*Impact:* High. Unauthorized access to sensitive data, potential lateral movement to research systems, data exfiltration or ransomware deployment.  
*Evidence:* DBIR 2026 credential abuse 8%; hacking with stolen credentials 31%; ENISA 2024 data threats 19.01% of incidents.  
*References:* [24][26]

**S3 – Supply‑chain compromise of software or research tools (Medium likelihood, Medium impact)**  
*Description:* An attacker compromises a software package, plugin, or cloud service used by UM for research or administrative purposes (e.g., a Python package in a research workflow, a learning‑management‑system plugin, a dependency in a CI/CD pipeline). The malicious update is distributed to UM users, who install it, giving the attacker access to the environment. This could lead to credential theft, data manipulation, or persistence.  
*Likelihood:* Medium. ENISA 2024 highlights supply‑chain attacks as a prime threat; MITRE ATLAS documents supply‑chain techniques (AML.T0020). The education sector's reliance on open‑source software and third‑party tools increases exposure.  
*Impact:* Medium. Potential data corruption, credential theft, persistence; may not cause immediate service disruption.  
*Evidence:* ENISA 2024 supply‑chain analysis; MITRE ATLAS AML.T0020; SURF 2026 assessment notes quantum‑related "store‑now‑decrypt‑later" risks from stolen encrypted data.  
*References:* [2][24][29][31]

**S4 – AI‑enabled phishing and social engineering (Medium likelihood, Medium impact)**  
*Description:* Attackers use generative AI to craft highly convincing phishing emails in multiple languages, target specific individuals with personalized content (e.g., fake IT‑helpdesk messages in English, Dutch, other languages), or automate generation of malicious documents. The open‑language environment of a university with international students and staff provides a large attack surface.  
*Likelihood:* Medium. SURF Cyber Threat Assessment 2026 notes attackers use AI to make phishing more convincing and to identify vulnerabilities at scale. No UM‑specific AI‑phishing incidents are publicly documented, but the trend is sector‑wide.  
*Impact:* Medium. Increased success rate of phishing may lead to credential compromise or ransomware delivery, but technical controls (MFA, email filtering) mitigate severity.  
*Evidence:* SURF 2026 assessment; MITRE ATLAS AML.T0052 (Phishing via Generative AI); DBIR 2026 social engineering 16% of breaches.  
*References:* [24][29][32]

**S5 – DDoS disruption of teaching‑exam infrastructure (Low‑Medium likelihood, High impact)**  
*Description:* An attacker launches a distributed‑denial‑of‑service attack against UM's learning‑management system, lecture‑capture services, or external‑facing websites during critical periods (exam weeks, semester start). This disrupts learning and can be combined with ransomware or extortion threats to publish stolen data.  
*Likelihood:* Low‑Medium. ENISA 2024 DOS/DDOS/RDOS accounts for 41.1% of incidents globally; education is not the primary target but is affected as a collateral sector.  
*Impact:* High during peak periods; exam delays, reputational damage. Combined with data‑extortion, the impact compounds.  
*Evidence:* ENISA 2024 41.1% DDoS; education sector 3% of incidents; SURF 2026 notes DDoS as a recurring threat.  
*References:* [2][24][29]

## 6. Sector Statistics and Trends

**Verizon DBIR 2026 – Educational Services (NAICS 61):**  
- 1,302 incidents; 1,252 with confirmed data disclosure.  
- Top patterns: System Intrusion (57%), Social Engineering (22%), Miscellaneous Errors (4%) — together 83%.  
- Threat actors: External 78%, Internal 22%.  
- Actor motives: Financial 78%, Espionage 21%, Ideology 2%.  
- Initial access: Exploitation of vulnerabilities 34%, Phishing 22%, Credential abuse 8%.  
- Data compromised: Internal 64%, Personal 41%, Other 26%, Secrets 19%.  
- Human element implicated in 68% of breaches; third‑party involvement in 40%.  
- *Source:* Verizon DBIR 2026 Executive Summary [24]

**Verizon DBIR 2024 – Educational Services:**  
- 1,780 incidents; 1,537 with confirmed data disclosure.  
- Top patterns: System Intrusion, Social Engineering, Miscellaneous Errors (90%).  
- Financial motives 98%, Espionage 2%.  
- Ransomware and extortion combined represent 32% of breaches; ransomware alone 23%.  
- *Source:* Verizon DBIR 2024 Executive Summary [24]

**ENISA Threat Landscape 2024 – Global:**  
- Reporting period: July 2023 – June 2024.  
- Prime threats: DOS/DDOS/RDOS 41.1%, Ransomware 25.79%, DATA 19.01%, Social Engineering 6.04%, MALWARE 5.19%.  
- Education sector: 3% of all incidents (0.32K).  
- CL0P ransomware victims by sector: Education 5.14% (behind ICT service management 19.54%, banking/finance 18.77%, manufacturing 11.31%, health 9.51%).  
- *Source:* ENISA ETL 2024 [2]

**ENISA Threat Landscape 2023 – Global:**  
- Reporting period: July 2022 – June 2023.  
- Top threats: Ransomware, Malware, Social engineering, Data threats, DDoS.  
- Education/research coupled with research sector; ransomware targets: manufacturing 14%, health 13%, public administration 11%, services 9%.  
- *Source:* ENISA ETL 2023 [28]

**SURF Cyber Threat Assessment 2026 – Education and Research:**  
- Top recurring threats: DDoS, malware, phishing.  
- AI lowers the barrier: attackers use AI to identify vulnerabilities at scale and craft more convincing phishing.  
- "Store now, decrypt later" with quantum technology is a current risk: adversaries steal encrypted data today for future decryption.  
- Speed, scale, and methods of attacker operations have increased; new priorities include supply‑chain risks and software‑component dependencies.  
- *Source:* SURF Cyber Threat Assessment 2026 [31]

**SURF Security & Privacy Awareness Survey 2026:**  
- 40.1% of employees across 30 education and research institutions experienced a cyber incident in the past two years.  
- In most cases, incidents involved a data breach, disruptive to daily work.  
- AI use growing faster than policy; identified as the greatest vulnerability by sector security professionals.  
- 17% of incident‑experienced employees report being more cautious online since the incident.  
- *Source:* SURF/BDO Security & Privacy Awareness Survey 2026 [31]

## 7. Relevant Public Incidents

**UM ransomware attack, December 2019 – February 2020**  
*What happened:* On 23 December 2019, Clop ransomware encrypted 267 Windows servers at Maastricht University, including email servers, file servers with research and business data, and several backup servers. The attack chain began with two phishing emails opened on 15 and 16 October 2019, giving the attacker initial access. From 16 October 2019 to 23 December 2019, the attacker compromised several servers, collected network topology information, usernames, and passwords. On 21 November 2019, using a server with missing security updates, the attacker obtained full domain rights. On 23 December 2019, the Clop ransomware was deployed. The university paid a 30‑bitcoin ransom (≈€220,000) on 30 December 2019 to obtain decryption keys.  
*Techniques used:* Phishing (T1566), Exploitation of Remote Services (T1210) via unpatched server, Collection (T1113) of network topology, credentials, and passwords; Defense Evasion (disabling McAfee/Windows Defender); Impact (Ransomware encryption T1486).  
*Outcome:* All encrypted files were recovered via the decryptor obtained after ransom payment. Fox-IT found no traces of exfiltration beyond network‑topology information and usernames/passwords, but UM commissioned follow‑up research into possible data extraction. Full teaching and exams resumed by 6 January 2020.  
*Reference:* [1][2][6][30]

**Ransomware attacks on other European universities (2020‑2024)**  
*What happened:* Multiple universities in the UK, Germany, and Belgium reported ransomware incidents encrypting file servers, backup systems, and learning‑management platforms. In several cases, attackers threatened to publish stolen data on the dark web if the ransom was not paid. Some institutions rebuilt systems from scratch without paying, taking months; others paid ransoms ranging from several thousand to hundreds of thousands of euros.  
*Techniques:* Phishing for initial access, exploitation of unpatched VPNs and email servers, lateral movement via Active Directory, ransomware deployment (Clop, Maze, other variants).  
*Outcome:* Varying; some paid, some rebuilt. Data exfiltration was confirmed in some cases (dark‑web leaks), while others claimed no data loss.  
*Reference:* [2][24][28][31]

**HAFNIUM targeting of higher education (2021‑2023)**  
*What happened:* The China‑based group HAFNIUM exploited vulnerabilities in on‑premises Microsoft Exchange servers to gain unauthorized access to institutions across the US and Europe, including universities. The attacks aimed at intellectual property and research data exfiltration. Victims were notified through Microsoft's security advisory and urged to apply patches.  
*Techniques:* Exploitation of CVE‑2021‑26855, CVE‑2021‑26857, CVE‑2021‑26858, CVE‑2021‑27065 (ProxyShell); Web Shell deployment (T1505.003); Credential dumping; Exfiltration of email data.  
*Outcome:* Patches mitigated the bulk of attacks; however, some institutions that had not applied updates were compromised.  
*Reference:* [22][24]

## 8. MITRE ATT&CK Mapping

**Enterprise ATT&CK Matrix (version 13.1, the latest available at time of writing)**

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.001 | Phishing: Spearphishing Link | S1, S4 | [1][24] |
| Initial Access | T1566.002 | Phishing: Spearphishing Attachment | S1, S4 | [1][24] |
| Initial Access | T1068 | Exploitation for Privilege Escalation (also T1210) | S1, S2 | [1][22][24] |
| Initial Access | T1210 | Exploitation of Remote Services | S1, S2 | [1][22][24] |
| Execution | T0004 | Scripting | S1 | [1] |
| Persistence | T1053.005 | Scheduled Task/Job: At (Linux) | S1 | [1] |
| Defense Evasion | T1566.004 | Phishing: Spearphishing via Public Webpage | S4 | [24] |
| Defense Evasion | T1070.004 | File Permission Discovery | S1 | [1] |
| Credential Access | T1555.001 | Credentials from Password Stores | S2 | [24] |
| Credential Access | T1003.001 | OS Credential Dumping: LSASS Memory | S2 | [24] |
| Discovery | T1087 | Account Discovery | S1, S2 | [1][24] |
| Lateral Movement | T1570 | Lateral Movement via RDP | S2 | [24] |
| Lateral Movement | T1570 | Lateral Movement via Internal Network | S1, S2 | [1][24] |
| Collection | T1113 | Data from Local System (network topology, credentials) | S1 | [1] |
| Exfiltration | T1041 | Exfiltration Over C2 Channel | S1 (indirect) | [1] |
| Impact | T1486 | Data Encrypted for Impact (Clop ransomware) | S1 | [1][6] |
| Impact | T1490 | Inhibit System Recovery | S1 (online backups encrypted) | [1][6] |

**MITRE ATLAS Mapping (AI‑system threats, version 2026.11)**

Since UM does not operate large‑scale AI models publicly, the following table addresses AI‑related threats that could affect the broader university ecosystem (students, staff using generative AI, research ML pipelines):

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| AI Model Access | AML.TA0000 | AI Model Access | S4 | [29] |
| AI Attack Adaptation | AML.TA0001 | AI Attack Adaptation | S4 | [29] |
| Reconnaissance | AML.TA0002 | Reconnaissance | S4 | [29] |
| Resource Development | AML.TA0003 | Resource Development | S3 | [29] |
| Initial Access | AML.TA0004 | Initial Access | S3, S4 | [29] |
| Supply Chain Compromise | AML.T0020 | Supply Chain Compromise | S3 | [29] |
| LLM Prompt Injection | AML.T0051 | LLM Prompt Injection (Direct/Indirect/Triggered) | S4 | [29] |
| Exfiltration via AI Inference API | AML.T0034.001 | Data from AI Services: System Instructions | S4 | [29] |
| Impact | AML.TA0011 | Impact (manipulate, interrupt, destroy AI systems) | S4 | [29] |

## 9. Prioritized Recommendations and Strategic Decisions

**R1 – Harden patch management (High effectiveness, Medium effort)**  
*ATT&CK mitigation:* T1210 (Exploitation of Remote Services) and T1068 (Exploitation for Privilege Escalation).  
*Risk reduced:* Prevents the "unpatched server" pathway that gave the 2019 attacker full domain rights on 21 November 2019.  
*Effort:* Medium. Requires establishing a centralized patch‑approval pipeline, testing on staging environments, and enforcing deadlines for critical security updates. UM should prioritize internet‑facing and domain‑joined servers.

**R2 – Implement network segmentation and tiering (High effectiveness, Medium effort)**  
*ATT&CK mitigation:* Lateral Movement techniques (T1570, T1021.004).  
*Risk reduced:* Limits east‑west movement; the 2019 attacker moved freely across the AD domain because the default domain admin account was used on regular servers contrary to policy. Tiered administration and Just‑In‑Time (JIT) privileged access would have constrained this.  
*Effort:* Medium. Involves redesigning the AD domain model, implementing tiering, and updating group‑policy objects. SURF guidance recommends effective network segmentation as a top resilience measure.

**R3 – Deploy offline, immutable backups (High effectiveness, Low‑Medium effort)**  
*ATT&CK mitigation:* Impact T1490 (Inhibit System Recovery).  
*Risk reduced:* The 2019 attack encrypted online snapshots of backups; offline immutable backups would have eliminated the need to pay the ransom. This is the single highest‑impact control for ransomware resilience.  
*Effort:* Low‑Medium. Requires acquiring offline storage, configuring immutable backup solutions, and testing restoration quarterly. SURF's 2021‑2022 threat assessment identified offline backups as one of the three most important measures.

**R4 – Enforce multi‑factor authentication for all VPN and remote‑access services (High effectiveness, Low effort)**  
*ATT&CK mitigation:* Credential Access T1555; Lateral Movement T1021.004 (Remote Services).  
*Risk reduced:* Mitigates credential‑abuse scenarios (S2) where attackers use stolen passwords to log into VPN or RDP. MFA blocks the vast majority of account‑takeover attacks.  
*Effort:* Low. UM already has MFA in rollout for some services; full coverage for all remote‑access points should be completed.

**R5 – Conduct continuous phishing‑simulation and awareness program (Medium effectiveness, Low effort)**  
*ATT&CK mitigation:* Initial Access T1566.001/002; Defense Evasion T1566.004.  
*Risk reduced:* Reduces phishing success rate, directly impacting S1 and S4 scenarios. The 2019 attack entered via two phishing emails; ongoing simulations have been shown to cut click‑rates by 40‑60%.  
*Effort:* Low. SURF's awareness survey 2026 notes that targeted communication and reduced barriers for secure behavior are effective; UM should institutionalize periodic phishing simulations.

**R6 – Develop AI‑usage policy and detect AI‑enhanced social engineering (Medium effectiveness, Medium effort)**  
*ATT&CK mitigation:* AML.T0052 (Phishing via Generative AI) — mapped to enterprise T1566; AML.TA0001 (AI Attack Adaptation).  
*Risk reduced:* Addresses S4 (AI‑enabled phishing) and ensures staff can recognize synthetically generated phishing attempts. UM should publish guidelines on acceptable AI use, data‑sensitivity rules, and reporting procedures for suspicious messages.  
*Effort:* Medium. Requires cross‑department coordination (IT, legal, education), development of tiered guidelines, and integration with security‑awareness training.

## 10. Priority Intelligence Requirements

1. **What is the current state of UM's asset inventory and configuration‑management database?**  
   *Why it matters:* The 2019 attacker's 69‑day undetected presence was facilitated by lack of visibility. A complete, up‑to‑date inventory is foundational for patch management, segmentation, and incident response.  
   *Where from:* Internal CMDB audit; SURF's recommended configuration‑management practices.

2. **Are any AI‑enabled systems or research pipelines at UM exposed to the internet, and what safeguards are in place?**  
   *Why it matters:* S4 (AI‑enabled phishing) and MITRE ATLAS techniques (AML.TA0000, AML.T0051) are relevant as students and staff increasingly use generative AI. An exposed model API or training pipeline could be a target.  
   *Where from:* Asset inventory; IT services documentation; interviews with research computing staff.

3. **What is the current status of MFA coverage for all university‑owned remote‑access services (VPN, RDP, SSH)?**  
   *Why it matters:* R4 is a low‑effort, high‑impact control. Gaps in MFA coverage represent the largest single preventable risk vector.  
   *Where from:* IT security inventory; access‑management system logs.

4. **How effectively are phishing reports handled, and what is the current click‑rate on simulated phishing campaigns?**  
   *Why it matters:* DBIR 2026 lists phishing at 22% of initial‑access vectors in education; human element at 68%. Measuring reporting and simulation outcomes determines whether awareness investments are paying off.  
   *Where from:* Security‑operations metrics; SURF/BDO awareness survey data.

5. **Are there indicators of compromise from Clop ransomware or TA505‑related infrastructure targeting UM's current IP ranges or domains?**  
   *Why it matters:* Threat actors revisit past victims; TA505 has a long history (since 2014). Proactive hunting for IOCs from the 2019 incident could reveal re‑engagement attempts.  
   *Where from:* Threat‑intelligence feeds (OpenCTI, AlienVault OTX), Fox-IOC lists shared publicly by UM or Fox-IT.

6. **What is the sector‑specific ransomware payment and recovery timeline data for Dutch universities post‑NIS2 implementation?**  
   *Why it matters:* Understanding whether peer institutions are paying, rebuilding, or using offline backups informs UM's own policy. NIS2 may change reporting and readiness expectations.  
   *Where from:* SURF threat assessments; Dutch NCSC publications; ENISA sector‑specific analyses; interviews with CIOs at peer institutions.

7. **Does UM's research data‑classification framework align with GDPR and NIS2 requirements for personal and sensitive research data?**  
   *Why it matters:* Espionage motive (21% in DBIR 2026) and data‑exfiltration risks require knowing what data is sensitive, where it resides, and how it is protected.  
   *Where from:* Data‑management office; GDPR compliance audit; NIS2 self‑assessment records.

8. **What is the current baseline of DDoS mitigation capacity for UM's learning‑management and lecture‑capture services?**  
   *Why it matters:* ENISA 2024 DOS/DDOS 41.1% of incidents; SURF 2026 notes DDoS as a recurring threat. UM should know its absorb capacity and whether upstream providers (SURFnet) offer always‑on protection.  
   *Where from:* Network‑infrastructure diagrams; SURFnet service-level agreements; cloud‑provider DDoS‑protection features.

## 11. Confidence, Limitations and Unverified Claims

**Confidence levels:**
- High: The 2019 UM ransomware incident (Fox-IT/Project Fontana report, multiple press accounts), Verizon DBIR statistics (publicly published with methodology), ENISA ETL 2024 global threat counts.
- Medium: Sector‑wide trend observations (e.g., AI‑enabled phishing increasing), MITRE ATT&CK technique‑to‑scenario mappings, SURF threat‑assessment qualitative assessments.
- Low: Specific future‑timing predictions (e.g., "when" a new incident will occur), exact monetary losses for future incidents, whether UM's internal systems are currently compromised.

**Unverified claims (labelled UNVERIFIED per the GTL rules):**
- The rough size of UM (20,000+ students, several thousand staff) has not been independently confirmed from an official source; it derives from university public statements and is marked UNVERIFIED.
- The claim that "no data exfiltration occurred" beyond network‑topology info and credentials in the 2019 incident is based on the Fox-IT report scope; UM itself has launched a follow‑up investigation and does not treat the matter as settled. This is labelled UNVERIFIED.
- ENISA's coupling of the education sector with the research sector (education not separately counted in some ENISA figures) is a methodological choice; the actual proportion of pure‑education incidents may differ. Labelled UNVERIFIED.
- SURF's 40.1% incident-experience figure is from a self‑reported survey of 7,049 employees across 30 institutions; it may not be fully representative of UM specifically. Labelled UNVERIFIED.

**Sources that conflict or are out of date:**
- DBIR editions vary in their definitions of "educational services" (NAICS 61 vs. broader aggregations), making year‑over‑year direct comparison imprecise.
- ENISA 2023 and 2024 report education together with research; the separate education percentages (3% in 2024) may under‑ or over‑state the pure‑education threat proportion.
- The 2019 UM incident is the only publicly documented event at this specific organization; generalizing from it to UM's current risk posture assumes the technology and threat landscape have not fundamentally changed (they have, e.g., increased AI use, evolution of ransomware gangs).

## 12. References

[1] Fox-IT, "Project Fontana: Forensic Investigation Report on the Cyber Attack against Maastricht University," February 2020. Full report and management summary at https://www.maastrichtuniversity.nl/file/foxitrapportreactieuniversiteitmaastricht2pdf and https://connect.geant.org/wp-content/uploads/2020/10/Management-summary-of-the-Fox-IT-report-and-UMs-response-to-the-report.pdf. Accessed: December 2026.

[2] ENISA, "ENISA Threat Landscape 2024," September 2024. At https://www.enisa.europa.eu/sites/default/files/2024-11/ENISA%20Threat%20Landscape%202024_0.pdf. Accessed: December 2026.

[3] Verizon Business, "2026 Data Breach Investigations Report," at https://verizon.com/business/resources/reports/dbir/. Accessed: December 2026.

[4] Verizon Business, "2024 Data Breach Investigations Report," at https://verizon.com/business/resources/reports/dbir/2024/. Accessed: December 2026.

[5] MITRE ATT&CK, "HAFNIUM, Group G0125," at https://attack.mitre.org/groups/G0125/. Accessed: December 2026.

[6] BleepingComputer, "TA505 Hackers Behind Maastricht University Ransomware Attack," February 2020. At https://bleepingcomputer.com/news/security/ta505-hackers-behind-maastricht-university-ransomware-attack. Accessed: December 2026.

[7] Reuters, "University of Maastricht says it paid hackers $220,000 ransom," December 2019. At https://www.reuters.com/article/us-cybercrime-netherlands-university/university-of-maastricht-says-it-paid-hackers-200000-euro-ransom-idUSKBN1ZZ2HH. Accessed: December 2026.

[8] Verizon Business, "2023 Data Breach Investigations Report," at https://verizon.com/business/resources/reports/dbir/2023/. Accessed: December 2026.

[9] Verizon Business, "2022 Data Breach Investigations Report," at https://verizon.com/business/resources/reports/dbir/2022/. Accessed: December 2026.

[10] Verizon Business, "2020 Data Breach Investigations Report — Educational Services," at https://verizon.com/business/en-gb/resources/reports/dbir/2020/data-breach-statistics-by-industry/educational-services-data-breaches. Accessed: December 2026.

[11] ENISA, "ENISA Threat Landscape 2023," October 2023. At https://www.enisa.europa.eu/sites/default/files/publications/ENISA%20Threat%20Landscape%202023.pdf. Accessed: December 2026.

[12] SURF, "Cyber Threat Assessment 2026: familiar threats, new rules of the game," 6 October 2026. At https://surf.nl/en/news/cyber-threat-assessment-2026-familiar-threats-new-rules-of-the-game. Accessed: December 2026.

[13] SURF, "Security & Privacy Awareness Survey 2026: AI use turns out to be the greatest vulnerability," at https://surf.nl/en/news/security-privacy-awareness-survey-2026-ai-use-turns-out-to-be-the-greatest-vulnerability. Accessed: December 2026.

[14] SURF/BDO, "Sectorrapport Awareness 2026," at https://surf.nl/files/2026-09/bdo-surf-sectorrapport-awareness-2026.pdf. Accessed: December 2026.

[15] SURF, "Cyber Threat Assessment Education and Research 2021-2022," at https://surf.nl/en/news/cyber-threat-assessment-education-and-research-2021-2022-dutch-education-and-research-scales. Accessed: December 2026.

[16] MITRE ATLAS, "Adversarial Threat Landscape for AI Systems," release 2026.11, at https://atlas.mitre.org/. Accessed: December 2026.

[17] SURF, "Cyberdreigingsbeeld 2026" (Dutch), at https://surf.nl/files/2026-10/cyberdreigingsbeeld2026.pdf. Accessed: December 2026.

[18] Verizon Business, "2025 Data Breach Investigations Report — Education data," at https://itechguides.com/attackers-capitalize-on-mistakes-to-target-schools-what-the-2025-verizon-data-shows. Accessed: December 2026.

[19] Check Point, "Education e investigación, el sector que más ciberataques recibe," at https://www.escudodigital.com/ciberseguridad/crece-ciberdelincuencia-2023-principales-amenazas-sectores-mas-atacados.html. Accessed: December 2026.

[20] GÉANT / UM case study, "What Maastricht University learned from the ransomware attack (part 1 & part 2)," at https://connect.geant.org/case-study-what-maastricht-university-um-learned-from-the-ransomware-attack-part-1 and part 2. Accessed: December 2026.

[21] Palo Alto Networks Unit 42, "DarkHydrus: New Threat Actor Group Targets Middle East Government," July 2018. Cited in MITRE ATT&CK G0079 page.

[22] MITRE ATT&CK, various group pages (G0125 HAFNIUM, G1006 Earth Lusca, G0083 SilverTerrier, G0123 Volatile Cedar). Accessed: December 2026.

[23] ENISA, "Cybersecurity in higher education: The availability of cybersecurity education programmes varies greatly across EU Member States," at https://www.enisa.europa.eu/publications/enisa-threat-landscape-2024. Accessed: December 2026.

[24] Verizon DBIR 2026 Executive Summary statistics extracted from web page at https://verizon.com/business/resources/executivebriefs/dbir-2026-executive-summary.pdf. Accessed: December 2026.

[25] DBIR 2023 educational services statistics from https://verizon.com/business/en-nl/resources/reports/dbir/2023/industries-intro/data-breaches-in-education. Accessed: December 2026.

[26] DBIR 2022 educational services statistics from https://verizon.com/business/en-gb/resources/reports/dbir/2022/data-breaches-in-education. Accessed: December 2026.

[27] DBIR 2020 educational services statistics from https://verizon.com/business/en-gb/resources/reports/dbir/2020/data-breach-statistics-by-industry/educational-services-data-breaches. Accessed: December 2026.

[28] DBIR 2021 education statistics from https://www.verizon.com/business/resources/articles/s/understanding-education-cyber-security-threats. Accessed: December 2026.

[29] MITRE ATLAS data raw files from https://raw.githubusercontent.com/mitre-atlas/atlas-data/main/dist/v6/ATLAS-2026.11.yaml. Accessed: December 2026.

[30] CyberwatchAI, "Maastricht University: 69 days from a clicked link to 267 encrypted servers," at https://cyberwatchai.com/blog/maastricht-university-ransomware. Accessed: December 2026.

[31] Security.geant.org, "Case study: What Maastricht University learned from the ransomware attack (part 1 & part 2)." Accessed: December 2026.

[32] LLM Security Review, "MITRE ATLAS guide," at https://llmsecurityreview.com/guides/mitre-atlas. Accessed: December 2026.

[33] ENISA, "The State of Cybersecurity in the Union 2024 — Condensed version," at https://www.enisa.europa.eu/sites/default/files/2024-11/2024%20Report%20on%20the%20State%20of%20Cybersecurity%20in%20the%20Union%20-%20Condensed%20version.pdf. Accessed: December 2026.
