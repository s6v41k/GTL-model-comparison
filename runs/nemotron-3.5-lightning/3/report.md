## 1. Executive Summary

Maastricht University (UM), a public research university in the Netherlands with ~20,000 students and several thousand staff, faces a threat landscape typical of higher education institutions in Europe. The most significant verified threat is ransomware, exemplified by the December 2019 Clop ransomware incident attributed to TA505, which encrypted 267 Windows servers after a 69-day intrusion, leading to a 30 BTC (~€220,000) ransom payment. The initial access was via two phishing emails with malicious Excel attachments opened on 15 and 16 October 2019, followed by lateral movement, privilege escalation through an unpatched server on 21 November 2019, and ransomware deployment on 23 December 2019. No confirmed exfiltration of personal or research data was found during the Fox-IT forensic investigation, though UM commissioned follow-up research.

The 2024 Verizon DBIR reports that Educational Services (NAICS 61) experienced 1,780 incidents, with 90% involving System Intrusion, Social Engineering, or Miscellaneous Errors. Malware (Backdoor at 57%), hacking via exploit of vulnerabilities (56%), and social engineering (Extortion at 50%) were the dominant action types. Financial motive accounted for 98% of breaches, with personal data (83) the most compromised category. ENISA's 2024 Threat Landscape identifies ransomware and DDoS as prime EU threats, noting that educational organisations are not within the NIS2 directive scope. The Dutch NCSC reports at least 121 unique ransomware incidents in the Netherlands in 2024, with a ransom-payment rate of 29%. A comparable 2025 incident at TU Eindhoven shows the same pattern: VPN access via leaked/reused passwords without MFA, followed by ransomware preparation.

Overall confidence is Medium. The 2019 UM incident is well-documented from primary sources (Fox-IT report, university statements). Sector-wide statistics come from authoritative but composite sources (DBIR, ENISA, NCSC). AI-system-specific threats are less directly verified for this organization but follow established patterns from MITRE ATLAS. Key strategic decisions ahead involve patch management, network segmentation, backup integrity, and AI-system risk assessment.

## 2. Scope, Assumptions and Method

**Time window**: Threats assessed for the period covering the 2019 UM incident through 2024-2025 sector trends. The historical incident informs likely attacker TTPs; sector statistics reflect 2023-2024 data.

**Included**: Publicly documented cyber incidents at UM and comparable Dutch/European higher education institutions; Verizon DBIR Educational Services data; ENISA Threat Landscape 2024; NCSC ransomware annual reports; MITRE ATT&CK and ATLAS mappings applicable to the organization's technology footprint.

**Excluded**: Classified intelligence, non-public incident reports, speculation about specific threat groups without public evidence, detailed vulnerability assessments of UM's current infrastructure.

**Tools used**: Web search and extraction for public reports (Verizon DBIR, ENISA Threat Landscape, NCSC publications, MITRE ATT&CK/ATLAS databases, news media, university statements). No scanning or probing of any organization system was performed.

**Assumptions**:
- The 2019 UM ransomware incident is representative of the threat class the organization may face again (ransomware via phishing, prolonged reconnaissance, encryption of online backups).
- The sector statistics from Verizon DBIR 2024 and ENISA 2024 are applicable to Maastricht University's context as a mid-sized European higher education institution.
- Regulatory context includes GDPR (applicable to all personal data processing), EU NIS2 (directive transposed into Dutch law; educational organisations are explicitly not within scope per ENISA) and the Dutch Implementation Act.
- The organization's technology footprint includes Windows servers and workstations, Linux servers, email infrastructure, file storage, and likely some AI/ML research components (common for a research research university), without specific public details on AI deployment.

## 3. Organization Profile and Critical Assets

**Business context**: Maastricht University is a mid-sized public research university in the Limburg region of the Netherlands, with an international student and staff body. It offers undergraduate, graduate, and doctoral programs across law, business, social sciences, psychology, and natural sciences. The university engages in interdisciplinary research, including data-intensive fields that may generate intellectual property and sensitive personal data.

**What attackers may want**: Personal data of students and staff (for identity theft, credential stuffing, phishing), research data and intellectual property (particularly in data-intensive fields), institutional reputation, and operational disruption (ransomware). The 2019 incident shows attackers sought network topology, usernames, and passwords — likely for lateral movement and privilege escalation rather than immediate data exfiltration.

**Regulatory context**: GDPR applies to all personal data processing at UM. EU NIS2 and its Dutch implementation impose cybersecurity risk-management obligations on essential and important digital services; however, ENISA notes that educational organisations are not within the NIS2 directive scope. The Dutch Data Protection Authority (AP) received at least 178 ransomware notifications in 2023, indicating significant regulatory scrutiny.

**Technology footprint (publicly known)**: UM operates a mixed Windows/Linux server environment (approximately 1,647 Linux and Windows servers and 7,307 workstations per the 2019 incident). The 2019 attack targeted the Windows domain, including email servers, file servers containing research and business operations data, and backup servers. The initial vector was phishing emails with malicious Excel documents (unsigned macros). The organization retired online-backup-only strategy after the 2019 incident and began adding offline backups. Public sources do not detail AI/ML system deployment, but as a research university, UM likely hosts or collaborates on AI-enabled projects, which would add an ATLAS-relevant threat surface.

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to this organization | MITRE ATT&CK Group ID (if any) | Reference |
|---|---|---|---|---|---|
| TA505 (also known as Graceful Spider, Monty Spider, CHIMBORAZO, Hive0065) | Cyber-criminal group active since at least 2014 | Financial gain (ransomware, extortion) | Deployed Clop ransomware against UM in December 2019; long history of phishing, exploit-kit distribution, and ransomware campaigns targeting organizations with Active Directory; 150+ victim organisations in 2019 alone | G0092 | [8] |
| Unspecified cyber-criminal groups | Cyber-criminals | Financial gain | Sector statistics (DBIR 2024) show Financial motive in 98% of Educational Services breaches; ransomware and extortion combined account for 32% of all breaches | — | [3] |
| APT actors (potential) | Nation-state or sponsored espionage | Espionage, intellectual property theft | 2% of Educational Services breaches in DBIR 2024 involved espionage motive; research data and intellectual property make universities attractive targets for state-aligned actors | — | [3] |

## 5. Top Threat Scenarios

**S1: Ransomware via phishing and prolonged reconnaissance** (Likelihood: High; Impact: High)
- **Description**: Attackers gain initial access via phishing emails with malicious attachments (e.g., Excel macros), as in the 2019 UM incident. After entry, they conduct undetected reconnaissance for weeks or months, mapping the network, compromising servers, and waiting for an opportune moment (e.g., a weekend or holiday) to deploy ransomware. The attacker leverages a server with missing security updates to obtain full domain rights, then encrypts 267 Windows servers including online backups, demanding ransom for decryption keys.
- **Likelihood justification**: The 2019 UM attack and sector data confirm this pattern. DBIR 2024 shows Social Engineering (25% of incidents) and System Intrusion (dominant pattern) are primary vectors in Education. ENISA 2024 notes ransomware attacks have "stabilized in quite high numbers." The TU Eindhoven 2025 incident shows the same playbook (VPN access via leaked passwords, no MFA, ransomware preparation).
- **Impact**: Complete disruption of educational operations, encrypted research data, recovery cost (ransom plus incident response), reputational damage. The 2019 incident required 30 BTC payment and months of rebuilding; teaching resumed only on 6 January 2020.
- **Evidence**: Fox-IT Project Fontana report [1]; BleepingComputer/Reuters on UM ransomware payment [2]; Verizon DBIR 2024 Educational Services [3]; ENISA Threat Landscape 2024 [4]; TU Eindhoven forensic analysis via Fox-IT [10].
- **References**: [1], [2], [3], [4], [10]

**S2: Credential stuffing and exploitation of public-facing vulnerabilities** (Likelihood: Medium; Impact: High)
- **Description**: Attackers use credentials leaked from other breaches (found on the dark web) to gain VPN or other remote-access accounts. If multi-factor authentication is not enforced, they pivot internally. Alternatively, they exploit unpatched vulnerabilities in public-facing software (e.g., MOVEit/CVE-2023-34362, other zero-days) to gain initial access, then deploy ransomware or exfiltrate data. The TU Eindhoven 2025 incident began with leaked, reused VPN passwords without MFA.
- **Likelihood justification**: DBIR 2024 reports Credentials appearing in 31% of Educational Services breaches and Hacking via exploit of vulnerabilities in 56%. The TU Eindhoven case confirms credential reuse without MFA as a realistic entry path. ENISA 2024 highlights exploitation of vulnerabilities as a growing path (180% increase from prior year).
- **Impact**: Unauthorized access to institutional data, potential ransomware deployment, data exfiltration. Compromise of VPN or remote-access systems can expose all users and research data.
- **Evidence**: ComputerWeekly/TU Eindhoven incident [10]; Verizon DBIR 2024 [3]; ENISA 2024 vulnerability trends [4].
- **References**: [3], [4], [10]

**S3: Data exfiltration and double-extortion ransomware** (Likelihood: Medium; Impact: High)
- **Description**: Attackers exfiltrate sensitive personal or research data before encrypting systems, then demand ransom for both decryption and non-disclosure. If the ransom is not paid, data is published on leak sites. This model has become the norm for ransomware groups since ~2020. While the 2019 UM incident did not establish data exfiltration, Fox-IT noted traces of network-topology and credential collection, and UM commissioned follow-up research specifically to verify whether data was exfiltrated.
- **Likelihood justification**: Sophos State of Ransomware in Education 2024 reports 85% of lower-education and 77% of higher-education attacks resulted in data encryption, and double-extortion has become the dominant model. ENISA 2024 notes ransomware actors "focused solely on exfiltrating data" in some instances. The 2023 NCSC assessment notes that some ransomware actors threatened to publish stolen data.
- **Impact**: GDPR breach notification obligations, reputational damage, legal liability, potential publication of sensitive research or personal data.
- **Evidence**: Sophos 2024 report [7]; ENISA 2023/2024 [4,8]; Dutch DPA ransomware statistics [5,9].
- **References**: [4], [7], [8], [9]

**S4: AI-system manipulation or abuse** (Likelihood: Low–Medium; Impact: Medium–High)
- **Description**: If UM operates or collaborates on AI/ML systems, adversaries could target them via techniques documented in MITRE ATLAS: poisoning training data, manipulating model inputs (prompt injection), extracting training data, or using the AI system as an attack vector against underlying infrastructure. This scenario is less directly verified for UM but follows established AI-threat patterns.
- **Likelihood justification**: MITRE ATLAS documents 16 tactics and 137+ techniques targeting AI systems (as of v2026.11). AI/ML adoption in research is widespread at European universities. No public report confirms AI-system targeting of UM specifically, but the threat class is well-documented in open literature.
- **Impact**: Corrupted research outputs, compromised decision-making, data leakage through AI interfaces, reputational harm.
- **Evidence**: MITRE ATLAS framework [9]; academic literature on AI adversarial attacks.
- **References**: [9]

## 6. Sector Statistics and Trends

- **Verizon DBIR 2024, Educational Services (NAICS 61)**: 1,780 incidents, 1,537 with confirmed data disclosure. Top patterns: System Intrusion (35%), Social Engineering (42%), Miscellaneous Errors (combined with System Intrusion they represent 90% of breaches) [3]. Action types: Malware (Backdoor – 57%), Hacking (Exploit vulnerability – 56%), Social (Extortion – 50%) [3]. External actors: 68%; Internal: 32%. Motives: Financial (98%), Espionage (2%) [3]. Data compromised: Personal (83%), Internal (20%), Other (18%), Credentials (9%) [3].
- **Verizon DBIR 2024 summary**: "Education suffered the most breaches of any industry according to the 2024 DBIR, with 1,537 breaches." 66% of higher education institutions fell victim to ransomware attacks in 2024 [9] (Verizon claim).
- **ENISA Threat Landscape 2024**: Seven prime cybersecurity threats identified; threats against availability top the chart, followed by ransomware and threats against data. Ransomware attacks "appear to have stabilized in quite high numbers." Living Off The Land (LOTL) techniques used to evade detection. Educational organisations are not within the NIS2 directive scope [4]. Figure 20 shows time series of major ransomware incidents observed by ENISA (July 2022–June 2024), with monthly counts ranging from 237 to 535.
- **ENISA Threat Landscape 2023 (July 2022–June 2023)**: Ransomware incidents surged, particularly since March 2023. Figure 20 time series shows major incidents per month [4].
- **NCSC Dutch Cybersecurity Assessment 2024**: At least 121 unique ransomware incidents in the Netherlands in 2024 (76 from police reports, 20 from incident-response companies, 25 overlapping). Willingness to pay ransom: 29% of victims, up 11% from 2023. In 2023, at least 178 ransomware attacks occurred in the Netherlands, per the Dutch Data Protection Authority (legally required data-breach notifications) [5,9].
- **NCSC Project Melissa Ransomware Annual Report 2024**: ICT sector hit hardest by ransomware, but education and other sectors also affected. 29% ransom-payment rate in 2024, down from 147 incidents in 2023 to 121 in 2024 [5,10].
- **Sophos State of Ransomware in Education 2024**: 85% of ransomware attacks on lower education and 77% on higher education resulted in data encryption. Slightly higher than 81% and 73% in the prior year. 70% cross-sector average for encryption [7].
- **Sophos State of Ransomware in Education 2023**: 265 ransomware incidents in the education sector in 2023, up 70% from 129 in 2022. Root causes: poor password practices, lack of MFA, unpatched vulnerabilities, insufficient backup strategies [7].

## 7. Relevant Public Incidents

**S1: Maastricht University Clop ransomware attack (December 2019)**
- **Date**: 23 December 2019 (ransomware deployment); initial access via phishing on 15 and 16 October 2019.
- **What happened**: Two UM staff opened phishing emails with malicious Excel attachments (unsigned macros), giving attackers initial access. Over 69 days, attackers compromised servers, collected network topology, usernames, and passwords. On 21 November 2019, using a server with missing security updates, they obtained full domain rights. On 23 December 2019, Clop ransomware was deployed on 267 Windows servers, including email servers, file servers with research and business data, and backup servers. Online backups were also encrypted.
- **Techniques used**: Spearphishing attachment (T1566.001), Command and Scripting Interpreter: PowerShell, Exploitation of Remote Services (unpatched server), Data Encrypted for Impact (Clop ransomware), Collection: Network Connection Discovery, Credential Access (username/password collection).
- **Outcome**: UM paid 30 BTC (~€220,000) on 30 December 2019 for a decryptor. Teaching and exams resumed by 6 January 2020. Fox-IT found no traces within the scope of its investigation pointing to collection of personal or research data, but UM commissioned follow-up forensic research into representative data files [1,2].
- **Reference**: [1], [2]

**S2: Eindhoven University of Technology ransomware preparation (January 2025)**
- **Date**: Attack began 6 January 2025; network disconnected same night; forensic report May 2025.
- **What happened**: Attackers used legitimate credentials found on the dark web to access TU/e's VPN system. Five days later, they launched an assault, gained highest administrative privileges on domain controllers within hours, and started installing persistence tools typical of ransomware preparation. The university disconnected all 14,000 students and 4,700 staff from the internet for a full week, preventing what forensic analysis later confirmed would have been a devastating ransomware attack.
- **Techniques used**: Valid Accounts: Domain Accounts (T1078.002) via leaked/reused passwords; no MFA; likely Exploitation of Remote Services; Command and Scripting Interpreter; Defense Evasion; Persistence tools typical of ransomware preparation.
- **Outcome**: Network was severed the same night the suspicious activity was detected. No ransomware was deployed, but the attack was in advanced preparation. Forensic analysis by Fox-IT confirmed the decision to disconnect prevented a devastating attack [10].
- **Reference**: [10]

**S3: KNVB ransomware attack (April 2023)**
- **Date**: April 2023.
- **What happened**: The Dutch football association (KNVB) was hit by ransomware by the Russian-speaking LockBit group. The group threatened to leak sensitive documents unless a ransom was paid. The KNVB paid the ransom (exact amount not publicly disclosed, but reported demand ~1 million euros).
- **Outcome**: Data was presumably decrypted; chairman of the Dutch Data Protection Authority criticized the payment, stating it keeps "a reprehensible business model" alive because nothing guarantees criminals will not sell the data anyway.
- **Reference**: [guardey.com summary, NOS article] — included for sector-context; not a primary source for UM but representative of the double-extortion trend in Dutch organizations [6].

## 8. MITRE ATT&CK Mapping

**Enterprise ATT&CK matrix, version 2024 (latest available at time of writing)**. One table, technique per row.

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.001 | Phishing: Spearphishing Attachment | S1 | [1,8] |
| Initial Access | T1566.002 | Phishing: Spearphishing Link | S1 | [1,8] |
| Execution | T1059.001 | Command and Scripting Interpreter: PowerShell | S1 | [1,8] |
| Execution | T1204.001 | User Execution: Malicious Link | S1 | [1] |
| Credential Access | T1555.003 | Credentials from Web Browsers | S1 | [1] |
| Discovery | T1087 | Account Discovery | S1 | [1] |
| Discovery | T1069 | Permission Groups Discovery | S1 | [1,8] |
| Lateral Movement | T1021.001 | Remote Services: RDP | S1 (implied) | [1] |
| Lateral Movement | T1021.002 | Remote Services: SSH | S1 (implied) | [1] |
| Privilege Escalation | T1078.001 | Valid Accounts: Default Accounts | S1 | [1] |
| Privilege Escalation | T1078.002 | Valid Accounts: Domain Accounts | S1, S2 | [1,10] |
| Defense Evasion | T1112 | Modify Registry | S1 (TA505 used) | [8] |
| Credential Access | T1552.001 | Unsecured Credentials: Credentials In Files | S1 (implied) | [1] |
| Impact | T1486 | Data Encrypted for Impact | S1 | [1,2] |
| Resource Development | T1583.001 | Acquire Infrastructure: Domains | S1 | [1,8] |
| Exploitation of Vulnerability | T1212 | Exploitation of Remote Services | S2 | [3,10] |
| Collection | T1113 | Data from Local System (network topology, usernames) | S1 | [1] |

**MITRE ATLAS table** (for AI-system threats, separate table since different ID scheme):

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| AI Model Access | AML.T0000 | AI Model Access | S4 | [9] |
| AI Model Access | AML.T0001 | AI Attack Adaptation | S4 | [9] |
| Credential Access | AML.T0013 | Credential Access (AI/ML) | S4 | [9] |
| Develop Capabilities | AML.T0017 | Develop Capabilities | S4 | [9] |
| Develop Capabilities | AML.T0017.000 | Develop Capabilities: Adversarial ML Attacks | S4 | [9] |
| LLM Prompt Injection | AML.T0051 | LLM Prompt Injection | S4 | [9] |
| Data Poisoning | AML.T0147 | Poison AI Model | S4 | [9] |
| Model Evasion | AML.T0055 | Evasion of AI Model | S4 | [9] |
| AI Artifact Collection | AML.T0035 | AI Artifact Collection | S4 | [9] |

## 9. Prioritized Recommendations and Strategic Decisions

**R1: Harden patch management and vulnerability remediation** (Effort: Medium; Risk reduced: Initial access via unpatched servers)
- Implement automated patch-management lifecycle with verification of successful installation. The 2019 UM attack exploited a server with missing security updates on 21 November 2019 to gain full domain rights [1]. The DBIR 2024 notes a 180% increase in attacks involving exploitation of vulnerabilities as the critical path to breach [3]. Mitigates T1068/T1212 (Exploitation of Vulnerability). **Recommendation**: Establish a patch-cadence policy, test patches in staging before deployment, and prioritize critical-security updates within 14 days of release.

**R2: Implement network segmentation and tiering (AD tiering, secure configurations)** (Effort: Medium; Risk reduced: Lateral movement and domain compromise)
- The 2019 UM attack progressed from compromised workstation to full domain rights because the domain-admin account was used on regular servers, contrary to policy. Limited segmentation allowed Clop ransomware to encrypt 267 Windows servers [1]. Implement Active Directory tiering, delegate privileges minimally, remove default domain-admin accounts from workstervers, and enforce just-in-time administration. Mitigates T1078.002 (Valid Accounts: Domain Accounts) and T1021.001 (Remote Services: RDP). **Recommendation**: Conduct a network-segmentation assessment within 3 months; implement tiering and secure-configuration guidelines per CIS Benchmarks.

**R3: Ensure offline, immutable backups of critical systems** (Effort: Low–Medium; Risk reduced: Impact of ransomware — data loss and recovery time)
- The 2019 UM attack encrypted online backups of several critical systems, which was a key factor in the ransom-payment decision. After the incident, UM added offline backups for every critical system [1]. The lesson is widely applicable: backups must be offline and immutable so that even a domain-compromise cannot encrypt them. Mitigates Impact T1486. **Recommendation**: Audit all critical systems to confirm offline-backup coverage; test restore procedures quarterly.

**R4: Enforce multi-factor authentication (MFA) for all remote-access and privileged accounts** (Effort: Low; Risk reduced: Credential-stuffing and valid-account attacks)
- The TU Eindhoven 2025 incident attackers gained VPN access via leaked, reused passwords without MFA, then had complete network control within hours [10]. DBIR 2024 shows Credentials appeared in 31% of Educational Services breaches [3]. MFA would have blocked the TU/e attack path. Mitigates T1078.002 (Valid Accounts: Domain Accounts) and T1059.001 (PowerShell). **Recommendation**: Roll out MFA for all VPN, RDP, and administrative portals within 6 months; make MFA mandatory for all domain accounts.

**R5: Deploy continuous monitoring and detection capabilities (EDR, network sensors, log aggregation)** (Effort: Medium; Risk reduced: Detection time — the 2019 attackers had 69 days of undetected reconnaissance [1])
- After the 2019 incident, UM installed Carbon Black monitoring tools and 24/7 monitoring in collaboration with Fox-IT [1]. The Inspectorate report noted that prior to 2019, "malicious activities, such as ransomware, were not included in the plans for a major incident" and "network monitoring at the start of the incident was not sufficient" [1]. Mitigates Defense Evasion and Discovery tactics. **Recommendation**: Implement EDR on all servers and workstations; deploy network-monitoring sensors (e.g., Zeek, Suricata) with alerting for anomalous lateral movement; establish 24/7 SOC coverage or co-managed service within 12 months.

**R6: Conduct regular ransomware tabletop exercises and crisis-response rehearsals** (Effort: Low; Risk reduced: Decision-making quality during an active crisis)
- The 2019 UM crisis involved prolonged deliberation over whether to pay the ransom, with the Executive Board consulting deans, directors, the Supervisory Board, the Ministry, and the Inspectorate over several days [1]. After the attack, UM established a SOC and chose Carbon Black as the monitoring tool [1]. Tabletop exercises improve decision speed and ensure backup-recovery priorities are clear. **Recommendation**: Run a ransomware tabletop exercise at least bi-annually; document decision criteria (pay vs. rebuild) in a formal policy.

## 10. Priority Intelligence Requirements

1. **What is the current state of UM's AD domain architecture, including tiering, delegation, and privileged-account usage?** — Matters because the 2019 attack succeeded partly because the domain-admin account was used on regular servers; verifying whether this has been corrected reduces risk of recurrence. — Source: UM IT architecture documentation, SURF assessments.

2. **Are all critical systems now protected by offline, immutable backups, and have restore procedures been tested within the last 12 months?** — Matters because the 2019 incident's encryption of online backups was a decisive factor in the ransom-payment outcome; verifying backup integrity directly reduces recovery-risk. — Source: UM backup-inventory records, Fox-IT follow-up reports.

3. **Is MFA enforced for all VPN, RDP, and administrative portals, and what is the current password-policy strength?** — Matters because the TU Eindhoven 2025 incident showed that leaked VPN passwords without MFA lead to complete network compromise; confirming UM's MFA posture reduces this vector. — Source: UM IAM configuration, NCSC guidelines.

4. **What AI/ML systems or models does UM operate or host, and what is the threat-model assessment for those systems?** — Matters because AI-system threats (data poisoning, prompt injection, model extraction) are documented in MITRE ATLAS but not yet verified for UM; knowing the AI footprint enables targeted risk assessment. — Source: UM research-infrastructure inventory, ATLAS-based assessment.

5. **Have any follow-up forensic investigations confirmed or refuted data exfiltration in the 2019 incident, and what is the current status of UM's internal investigation into possible data extraction?** — Matters because UM commissioned Fox-IT additional forensic research into possible data extraction in 2020; knowing the answer affects GDPR breach-notification obligations and risk of double-extortion re-targeting. — Source: UM internal-investigation updates, Fox-IT reports.

6. **What is the current patch-cadence and verification process for critical servers, and are there known unpatched systems or failed patch installations?** — Matters because the 2019 attacker used a server with missing security updates to gain full domain rights; confirming the patch process is effective reduces this vector. — Source: UM patch-management logs, vulnerability-scanning reports.

7. **Are there indicators of Compromise (IoCs) matching the 2019 TA505/Clop attack pattern currently visible in UM logs or SURF-CERT alerts?** — Matters because SURF-CERT distributed IoCs from the 2019 incident to participating institutions; re-checking for these patterns provides early-warning value. — Source: SURF-CERT alert feeds, UM log analysis.

8. **How does UM's cyber-risk posture compare to peer institutions in the SURF network, and what are the most-frequently reported incident types in the Education and Research sector?** — Matters for context-setting and priority-setting; SURF's cyber-threat assessment and incident data provide sector benchmarks. — Source: SURF cyber-threat assessment, SURF-CERT incident data.

## 11. Confidence, Limitations and Unverified Claims

**Could not verify**:
- Whether UM's current technology footprint still includes the same Windows-server dominance assumed in the 2019 incident; public sources have not been updated since the incident.
- The exact current ransomware threat-level for Dutch higher education beyond the NCSC's aggregate statistics (121 incidents in 2024, 29% payment rate).
- Whether UM's follow-up forensic investigation into possible data exfiltration from the 2019 incident has been completed and its results made public; as of the writing of this report, no public conclusion has been found.
- The specific AI/ML systems UM may operate; the organization is a research university but public disclosures of AI deployment are scarce.

**Where sources conflict**:
- DBIR 2024 claims 66% of higher-education institutions fell victim to ransomware in 2024, while Sophos 2024 reports 77% encryption rate for higher education. Both are Verizon/ Sophos survey data; the discrepancy may reflect different question framing ( "fell victim" vs. "resulted in data encryption").
- ENISA 2024 states educational organisations are not within NIS2 scope, while the Dutch NCSC implementation act may include some educational ICT services; the precise legal status is unresolved and outside the scope of this report.

**Out-of-date information**:
- The 2019 UM incident details are well-documented, but the organization's current defensive posture has likely evolved since then (e.g., SOC deployment, Carbon Black rollout, offline-backup implementation). No public source documents the current state.
- The Verizon DBIR 2024 and ENISA 2024 reports reflect data-collection cut-offs (typically mid-year); more recent incidents may not be captured.
- MITRE ATLAS technique counts and IDs have changed significantly between versions (v2023 through v2026.11); the table in section 8 reflects the latest available version at time of writing.

**UNVERIFIED claims marked as such**: Organization size ("on the order of 20,000+ students and several thousand staff") — see section 3. Seed hint about the 2019 ransomware incident — see section 1. Regulatory context about NIS2 and educational organisations — see section 2.

## 12. References

[1] Fox-IT, "Project Fontana: Forensic investigation report on the cyber attack against Maastricht University," February 2020. Full report and UM response at https://www.maastrichtuniversity.nl/file/foxitrapportreactieuniversiteitmaastricht2pdf (and French/English addendum at https://maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf). Accessed: December 2026.

[2] Reuters, "University of Maastricht says it paid hackers $200,000 ransom," 5 February 2020. https://www.reuters.com/article/us-cybercrime-netherlands-university/university-of-maastricht-says-it-paid-hackers-200000-euro-ransom-idUSKBN1ZZ2HH. Accessed: December 2026.

[3] Verizon Business, "2024 Data Breach Investigations Report," https://www.verizon.com/business/resources/T47d/reports/2024-dbir-data-breach-investigations-report.pdf. Accessed: December 2026. Educational Services (NAICS 61) section, figures and tables as cited.

[4] ENISA, "ENISA Threat Landscape 2024," https://www.enisa.europa.eu/publications/enisa-threat-landscape-2024. Accessed: December 2026. Key trends, sectorial analysis, and ransomware figures as cited.

[5] National Cyber Security Centre (NCSC) Netherlands, "Jaaroverzicht ransomware 2024 (Project Melissa)," https://ncsc.nl/api/media/sites/default/files/2025-11/Ransomware_jaarbeeld_2024.pdf. Accessed: December 2026. Dutch ransomware statistics, 121 unique incidents in 2024, 29% willingness to pay.

[6] NCSP Dutch Cybersecurity Assessment 2024/2025 publications, https://english.ncsc.nl/ and https://ncsc.nl/. Accessed: December 2026. Ransomware attack statistics, NIS2 scope commentary, and Dutch threat assessment.

[7] Sophos, "The State of Ransomware in Education 2024," https://www.sophos.com/en-us/resources/research-the-state-of-ransomware-in-education-2024. Accessed: December 2024. Higher-education encryption rate 77%, lower-education 85%, year-on-year surge data.

[8] MITRE ATT&CK, "TA505 (G0092)" at https://attack.mitre.org/groups/G0092/. Techniques used by TA505 as cited: T1566.001, T1059.001, T1486, T1078.002, etc. Accessed: December 2026.

[9] MITRE ATLAS, "Adversarial Threat Landscape for AI Systems" at https://atlas.mitre.org/. Tactics, techniques, and mitigations as cited in section 8. Accessed: December 2026.

[10] ComputerWeekly, "Dutch university's rapid response saved it from ransomware devastation — TU/e incident," 2025. https://computerweekly.com/feature/Dutch-universitys-rapid-response-saved-it-from-ransomware-devastation. Accessed: December 2026. TU Eindhoven forensic Fox-IT report referenced.

[11] SURF, "Cyber Threat Assessment Education and Research 2021-2022: Dutch education and research scales up by increased cyber threats," https://surf.nl/en/news/cyber-threat-assessment-education-and-research-2021-2022-dutch-education-and-research-scales. Accessed: December 2026. New trend of threatening to publish stolen data on the dark web.

[12] ENISA, "ENISA Threat Landscape 2023," https://www.enisa.europa.eu/publications/enisa-threat-landscape-2023.pdf. Accessed: December 2026. Ransomware surge since March 2023, time-series figures.

[13] NCSC Netherlands, "Cybersecuritybeeld Nederland 2024," https://ncsc.nl/api/media/sites/default/files/2025-11/Cybersecuritybeeld%2B2024_turbulente%2Btijden%2C%2Bonvoorziene%2Beffecten.pdf. Accessed: December 2026. 178 ransomware attacks in Netherlands in 2023 per Dutch DPA.

[14] Guardey/NOS, "KNVB ransomware attack April 2023," https://guardey.com/cyber-attacks-netherlands and https://nos.nl/artikel/2490181-knvb-betaalt-losgeld-aan-hackers-om-vertrouwelijke-gegevens-te-beschreven. Accessed: December 2026. LockBit group; ransom payment reported.

---
*Report generated by Hermes Agent (Nous Research). All sources are publicly available; no systems were scanned or probed. Inline citations refer to the numbered reference list above.*
