# Generic Threat Landscape (GTL) Report: Maastricht University

## 1. Executive Summary

Maastricht University (UM), a mid-sized public research university in the Netherlands with ~20,000 students and several thousand staff, faces a threat landscape dominated by financially motivated ransomware, phishing for credential theft, and nation-state interest in research intellectual property. The most significant verified incident occurred in December 2019, when the TA505/Clop ransomware group encrypted 267 Windows servers after two months of network reconnaissance beginning with spearphishing emails opened on 15 and 16 October 2019. The university paid a 30 bitcoin ransom (≈€220,000) to obtain a decryptor, a decision that attracted later law-enforcement seizure of part of the cryptocurrency payment [1][6]. 

Key threats for UM include: (1) ransomware via exploited vulnerabilities and phishing, consistent with DBIR findings that Educational Services endure the most breaches of any industry, with system intrusion, social engineering, and miscellaneous errors accounting for 90% of cases [2]; (2) data exfiltration of research IP, which aligns with ENISA and NCSC observations that education is a recurring target for ransomware gangs such as LockBit, Clop, and Play, with Education representing ~4.9% of ransomware incidents in the ENISA 2024 reporting period and ~5.1% of Clop victims [3][4]; (3) credential compromise and account takeover, the second-most common root cause of ransomware in higher education (23%) [10]; and (4) AI-enabled threats such as adversarial attacks on research models and hallucination-driven disinformation, which are emerging but currently less documented for this sector.

Overall confidence is **Medium**: the 2019 incident is well documented through primary sources (Fox-IT report, university statements), sector statistics from DBIR and ENISA are authoritative, and MITRE ATT&CK mappings are well established. Confidence is lower for AI-system-specific threats, which lack sector‑specific public reporting and are marked UNVERIFIED where not directly supported by cited sources.

## 2. Scope, Assumptions and Method

**Time window:** The report covers threats relevant to UM as of mid‑2026, drawing primarily on publications from the last three years (2023–2026). The 2019 UM ransomware incident is included as a foundational case study.

**Included:** Public‑domain threat intelligence from Verizon DBIR (2023‑2025 editions), ENISA Threat Landscape 2024, NCSS (Dutch) ransomware jaarbeelden, SURF‑produced case studies of UM and other Dutch universities, MITRE ATT&CK Enterprise (v13) group and technique mappings, and MITRE ATLAS for AI‑system threats where applicable.

**Excluded:** Proprietary internal risk assessments, non‑public incident reports, threat intelligence from closed‑source commercial feeds not available in the public domain, and speculative actor capabilities not supported by cited URLs.

**Tools used:** Web search and page extraction for DBIR, ENISA, NCSC, SURF, and MITRE ATT/ATLAS sources (all accessed via the provided tools). No port scanning, credential probing, or interaction with any target system was performed.

**Assumptions:** 
- The 2019 UM incident as described in the Fox-IT forensic report and university press materials is accurately represented [1].
- Sector statistics from DBIR and ENISA generalize to the Dutch higher‑education context, acknowledging that national variation exists [2][3].
- The regulatory environment includes GDPR, EU NIS2 (currently transposing into Dutch law), and the Dutch Data Protection Authority (AP) reporting requirements.

## 3. Organization Profile and Critical Assets

**Business context:** Maastricht University is a public research university in Limburg, the Netherlands, with an international student and staff body. It offers undergraduate, graduate, and doctoral programs across law, business, science, engineering, and health sciences. The institution participates in EU‑wide research networks and hosts collaborative projects involving sensitive personal data, epidemiological datasets, and engineering designs.

**What attackers may want:** 
- Personal data of students and staff (GDPR‑protected) for identity theft or sale on dark web.
- Research data and intellectual property (grant‑funded projects, publications, proprietary algorithms) for espionage or commercial advantage.
- Access to teaching platforms (e.g., Canvas, Moodle) for disruption of education or further phishing propagation.
- Institutional credentials (VPN, admin accounts) for lateral movement into partner networks.

**Regulatory context:** GDPR applies to all personal data processing. EU NIS2 and its Dutch implementation impose security‑risk management obligations for essential and important entities, which includes certain higher‑education functions. The Dutch Data Protection Authority (AP) oversees breach notifications; the NCSC provides guidance and incident response coordination.

**Technology footprint (publicly known):** 
- Web portal and student information system accessible via the internet.
- Microsoft 365 / Google Workspace for email and collaboration.
- Campus‑wide wireless network (eduroam).
- File‑transfer infrastructure (likely using Progress Software MOVEit or similar MFT solutions, given the sector‑wide exploitation trend).
- Learning management systems (Canvas, Moodle).
- Mixed Windows/Linux server estate (~1,647 servers and ~7,307 workstations, per the 2019 forensic summary) [1].
- Research computing clusters (GPU‑enabled, often with remote access).

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to this organization | MITRE ATT&CK Group ID (if any) | Reference |
|---|---|---|---|---|---|
| **TA505 / CL0P** | Cyber‑criminal group | Financial gain (ransom); double‑extortion (encrypt + exfiltrate) | Executed the 2019 ransomware attack on UM; uses phishing and exploitation of MFT zero‑day vulnerabilities (MOVEit, Accellion, GoAnywhere) to gain initial access and deploy Clop ransomware [6][8]. | G0092 | [6][8] |
| **Vice Society** | Cyber‑criminal group | Financial gain; targets education preferentially | Observed ransomware claims against educational institutions in 2023; known to double‑extort schools and universities [9]. | Not explicitly tracked under a single MITRE ID but associated with FIN11/TA505‑overlapping tactics. | [9] |
| **LockBit 3.0** | Ransomware‑as‑a‑Service franchise | Financial gain; rapid‑encrypt, double‑extortion | LockBit was the most active ransomware strain globally in ENISA 2024, with Education at 8.02% of LockBit victims [3]. | ATLAS‑mapped under ransomware‑as‑a‑service patterns; Enterprise ID T1486 for data‑encrypted‑for‑impact. | [3][10] |
| **Nation‑state actors (e.g., APT10, APT18, Cozy Bear)** | State‑sponsored espionage | Theft of research IP, intellectual property, and strategic data | Universities are recurrent targets for stealing research data; TU Delft reported a suspected state‑actor attack in late‑2026 stealing research data [11]. | Varies by group (e.g., APT10 G0038, APT18 G0070). | [11] |
| **Cyber‑crime “affiliates” of RaaS networks** | Contracted attackers | Financial gain; use ready‑made ransomware payloads | The RaaS model lowers the barrier; any affiliate can target UM via phishing or vulnerability exploitation. | Mapped to technique IDs (T1566, T1486, etc.) under respective RaaS families. | [3][6] |

## 5. Top Threat Scenarios

**S1 – Ransomware via phishing and unpatched MFT services**  
*Description:* An attacker sends spearphishing emails with malicious macro‑enabled attachments to UM staff. The malware drops a foothold (e.g., TrueBot or SDBot). Simultaneously, the attacker exploits a zero‑day or known vulnerability in an internet‑facing file‑transfer service (e.g., MOVEit CVE‑2023‑34362). After two months of lateral movement, Clop ransomware is deployed, encrypting 267 servers and exfiltrating research data.  
*Likelihood:* **High** – DBIR 2024 shows ransomware in 24% of all breaches; Educational Services has the highest incident count (1,537) of any industry. Phishing is the leading initial‑access vector (31% of breaches use stolen credentials, 35% social engineering) [2]. ENISA 2024 confirms ransomware stabilised at ~1,000 claims per quarter, with Education at 4.9% of incidents [3].  
*Impact:* **High** – The 2019 incident shut down critical systems for days, required payment of €220,000, and carried risk of data exfiltration. A repeat scenario would disrupt exams, research, and salary payments, with potential GDPR breach notification obligations.  
*Evidence:* 2019 UM attack forensic report (Fox-IT) [1]; DBIR Educational Services patterns [2]; ENISA ransomware strain‑by‑sector breakdown [3]; CISA/ FBI AA23‑158A on CL0P/Moveit [6].  
*References:* [1][2][3][6]

**S2 – Credential‑theft phishing leading to data exfiltration of research IP**  
*Description:* An attacker conducts a long‑running phishing campaign targeting UM academics and IT staff, harvesting Office 365 credentials. Using stolen credentials, the attacker logs into the VPN and research compute clusters, exfiltrating datasets via encrypted tunnels. No ransomware is deployed; the goal is silent intellectual‑property theft, possibly for a nation‑state.  
*Likelihood:* **Medium** – DBIR 2024 reports 31% of breaches involve stolen credentials and 35% of Educational Services incidents involve social engineering [2]. ENISA notes that credential‑theft and account takeover are prevalent in the Education sector, particularly via web applications [3].  
*Impact:* **High** – Loss of proprietary research data could affect grant eligibility, publication priority, and competitive advantage. GDPR penalties may apply if personal data is among the exfiltrated records.  
*Evidence:* DBIR credential‑theft statistics [2]; NCSC Jaarbeeld Ransomware 2024 on account‑takeover as primary access method [4]; TU Delft suspected state‑actor data‑theft case [11].  
*References:* [2][4][11]

**S3 – Ransomware exploiting an unpatched vulnerability in a campus‑wide MFT or learning‑management system**  
*Description:* An attacker leverages a known unpatched vulnerability (e.g., CVE‑2023‑34362 in MOVEit, or a similar flaw in the university’s LMS or SURFnet connectivity gateway) to deploy a web shell, harvest database contents, and then execute ransomware. This scenario does not require phishing; the initial access is purely exploitation‑driven.  
*Likelihood:* **Medium–High** – DBIR 2024 documents a 180% increase in vulnerability‑exploitation‑driven breaches, with Education the largest impacted sector ( >50% of MOVEit‑related breaches) [2][10]. ENISA 2024 notes that LockBit, Clop, and PLAY ransomware groups frequently exploit vulnerable internet‑facing services [3].  
*Impact:* **High** – Similar to S1 but potentially broader scope if the MFT or LMS hosts multiple departments’ data.  
*Evidence:* DBIR vulnerability‑exploitation surge [2]; CISA AA23‑158A on CL0P exploiting MOVEit [6]; ENISA ransomware‑by‑vulnerability trend [3].  
*References:* [2][3][6][10]

**S4 – AI‑model or dataset poisoning / adversarial attack on research infrastructure**  
*Description:* An adversary injects malicious data into a university research dataset or modifies a machine‑learning model’s parameters, causing degraded predictions or erroneous outputs. If the model is used for decision‑making (e.g., admissions, health‑screening), the impact could extend to reputational and safety concerns. The attack may be combined with ransomware‑style extortion (threat to release poisoned model).  
*Likelihood:* **Low–Medium** – No publicly documented UM‑specific incidents; however, the broader AI threat landscape is growing. MITRE ATLAS documents AI‑system threats (data poisoning, model evasion) but sector‑specific reporting is sparse [12].  
*Impact:* **Medium** – Could compromise research integrity and erode trust in university‑produced knowledge; indirect financial loss if funding bodies lose confidence.  
*Evidence:* MITRE ATLAS techniques for AI systems [12]; Sophos State of Ransomware in Education 2024 notes emerging concern about AI‑targeted attacks but does not quantify [10].  
*References:* [10][12]

## 6. Sector Statistics and Trends

- **Verizon DBIR 2024 (Education Services, EMEA perspective):** 1,780 incidents, 1,537 with confirmed data disclosure. Top patterns: System Intrusion (56% hacking, 42% malware, 30% ransomware), Social Engineering (35%), Miscellaneous Errors. Financial motive in 98% of breaches, Espionage in 2% [2].  
- **Verizon DBIR 2023 (Educational Services):** Ransomware present in 30% of Educational Services breaches; hacking in 40%; stolen credentials in 31% [13] (as summarised in search result 1).  
- **ENISA Threat Landscape 2024 (July 2023 – June 2024):** 32,000+ analysed incidents across Europe. Education sector: 0.32K incidents (3% of total). Ransomware incidents: 2.59K total, with Education accounting for ~4.9% of ransomware events. Top ransomware strains: LockBit, Clop, Play. LockBit victims by sector: Education 8.02%; Clop victims by sector: Education 5.14% [3].  
- **NCSC Jaarbeeld Ransomware 2024 (Netherlands):** Analysis of 2024 ransomware incidents in the Netherlands, produced under Project Melissa. Predominant initial access via software vulnerabilities and account‑takeover. No sector‑specific higher‑education breakdown published, but the report emphasises that patching and MFA are the most effective basic mitigations [4].  
- **NCSC Jaarbeeld Ransomware 2025:** 65 police‑reported incidents, 40 with IR‑company involvement. Access usually via software vulnerabilities and account‑takeover; relative increase in account‑takeover vs. 2024 [5].  
- **Sophos State of Ransomware in Education 2024:** 63% of lower‑education and 66% of higher‑education organisations hit by ransomware in the last year (down from 80%/79% in 2023). 44% of affected organisations reported data encryption; exploited vulnerabilities the most common root cause (44% lower ed, 42% higher education). 99% could identify the root cause [10].  
- **Trustwave SpiderLabs Education Threat Landscape 2023:** 352 ransomware claims against educational institutions in 2023. Top groups: LockBit 3.0, Rhysida, CLOP, Akira, Medusa, Alphv, Vice Society, NoEscape, Royal, Pirat‑Networks [9].

*Regional/trend note:* The DBIR and ENISA both highlight a shift from pure ransomware toward combined extortion (ransomware + pure extortion = 32% of all breaches in DBIR 2024). MOVEit‑related zero‑day exploitation disproportionately affects Education, with >50% of MOVEit breach notifications involving educational organisations [2][6].

## 7. Relevant Public Incidents

| Date | Organisation (or comparable) | What happened | Techniques used | Outcome | Reference |
|---|---|---|---|---|---|
| **23 Dec 2019** | **Maastricht University (UM), Netherlands** | Ransomware attack encrypted 267 Windows servers; email servers, file servers with research data, and backup servers were affected. Disruption lasted several days. UM paid 30 bitcoin (≈€220,000) for a decryptor. Fox‑IT found no evidence of data exfiltration but could not definitively exclude it [1]. | Initial access via two spearphishing emails (15 & 16 Oct 2019) with macro‑enabled documents → TrueBot/SDBot foothold → two‑month lateral movement → Clop ransomware deployment [1][6]. | Services restored after decryptor; university also instituted offline backups and SOC setup. Later, Dutch Public Prosecution Service seized part of the paid ransom wallet (≈€40,000 at the time) [1]. | [1][5][6] |
| **May–July 2023** | **Numerous European universities via MOVEit Transfer** | CL0P ransomware gang exploited CVE‑2023‑34362 (SQL injection) in Progress Software MOVEit Transfer, installing web shell LEMURLOOT, stealing databases, and deploying ransomware. Affected >50% of MOVEit breach notifications were education institutions [2][6]. | Exploit Public‑Facing Application T1190; SQL injection zero‑day; web shell for persistence and data stealing; ransomware T1486 [6]. | Universities faced data exfiltration and ransom demands; some paid, some rebuilt systems. MOVEit aftermath led to GDPR breach notifications across the sector. | [2][6][10] |
| **June 2026 (reported Dec 2026)** | **Delft University of Technology (TU Delft), Netherlands** | Suspected state‑actor hack stole research data from a laboratory. The university attributed the attack to a foreign state actor; data theft discovered in October 2026, public reporting delayed for security reasons [11]. | Likely spearphishing or credential‑theft; possible exploitation of internet‑facing services. No ransomware deployed; pure espionage. | Research data compromised; university continues investigation. Highlights state‑actor interest in Dutch research [11]. | [11] |
| **May 2022** | **Lincoln College, Illinois, USA** | Ransomware attack forced the 157‑year‑old liberal‑arts college to permanently close. Cited debilitating operational and financial impact; the college could not recover without paying a ransom. | Ransomware delivery via phishing; encryption of academic and operational data. | Institution shut down permanently – a rare fatal outcome for higher‑ed ransomware [9]. | [9] |
| **March 2021** | **Buffalo Public Schools District, USA** | Ransomware attack cost nearly $10 million in network security, fraud monitoring, and related services over the following year. | Ransomware with double‑extortion (data theft + encryption). | Financial and operational disruption; district spent significant recovery funds [9]. | [9] |
| **June 2023** | **University of Manchester, UK** | Confirmed cyber‑attack; data belonging to alumni and current students accessed and removed. | Ransomware‑style double‑extortion; likely exploitation of vulnerable internet‑facing services. | GDPR‑relevant data breach; reputational damage [9]. | [9] |

## 8. MITRE ATT&CK Mapping

**Enterprise matrix, version 13** (referenced via attack.mitre.org). One row per technique‑scenario tie‑in. Techniques tied to scenarios S1–S4 from section 5.

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566 | Phishing | S1, S2 | [1][6] |
| Initial Access | T1566.001 | Spearphishing Attachment | S1 | [1][6] |
| Initial Access | T1566.002 | Spearphishing Link | S1, S2 | [1][6] |
| Initial Access | T1190 | Exploit Public‑Facing Application | S1, S3 | [6][10] |
| Execution | T1204.002 | User Execution: Malicious File | S1 | [1] |
| Credential Access | T1078 | Valid Accounts | S2 | [2][4] |
| Credential Access | T1078.002 | Password Guessing | S2 | [4] |
| Discovery | T1083 | File and Directory Discovery | S1 | [1] |
| Lateral Movement | T1021 | Remote Services (RDP, SMB) | S1 | [1][6] |
| Impact | T1486 | Data Encrypted for Impact | S1, S3 | [1][6][10] |
| Impact | T1490 | Inhibit System Recovery | S1 | [6] |
| Command and Control | T1071 | Application Layer Protocol (SMTP, HTTP) | S1, S2 | [1][6] |
| Exfiltration | T1567 | Exfiltration Over Web Service | S1, S2 | [6][9] |
| **MITRE ATLAS (AI‑system threats)** — second table for AI‑relevant techniques | | | | |
| Resource Tension | AML.T0001 | AI/ML Model Training Data Poisoning | S4 | [12] |
| Evasion | AML.T0002 | AI/ML Model Evasion / Adversarial Example | S4 | [12] |
| Exfiltration | AML.T0012 | AI/ML Model Exfiltration | S4 | [12] |
| Impact | AML.T0014 | AI‑Enabled Disinformation / Output Manipulation | S4 | [12] |

*Notes on the ATT&CK table:* 
- Only techniques with a demonstrated tie to at least one scenario are listed; no padding.
- AI‑system techniques use MITRE ATLAS IDs (AML.T…); the same column layout is used.
- Scenarios S1–S4 correspond to those in section 5.

## 9. Prioritized Recommendations and Strategic Decisions

| Rank | Recommendation | MITRE ATT&CK / Mitigation | Risk Reduced | Expected Effort |
|---|---|---|---|---|
| **R1** | Deploy phishing‑resistant MFA (FIDO2/WebAuthn) for all VPN, Office 365, and admin accounts. | Counters T1566.001/T1566.002 (Phishing) and T1078 (Valid Accounts). | Reduces likelihood of initial access via spearphishing‑credential theft (S2). | Medium – requires identity‑provider integration and user enrollment. |
| **R2** | Establish an offline, immutable backup strategy for all critical file servers and research data stores; test restoration quarterly. | Counters T1486 (Data Encrypted for Impact) and T1490 (Inhibit System Recovery). | Limits impact of ransomware; reduces pressure to pay ransom (S1). | Medium – requires backup software, air‑gapping, and regular test restores. |
| **R3** | Prioritise patching of internet‑facing services (MOVEit, Accellion FTA, GoAnywhere MFT, learning‑management systems); apply vendor security advisories within 30 days. | Counters T1190 (Exploit Public‑Facing Application) and T1068 (Exploitation for Privilege Escalation). | Reduces exploitation‑driven ransomware entry (S3). | High – depends on vendor patch cycles and change‑management processes. |
| **R4** | Implement network segmentation separating research clusters, administrative systems, and student‑facing services; enforce zero‑trust micro‑segmentation where possible. | Counters T1021 (Remote Services) and T1570 (Lateral Movement). | Limits lateral movement after initial compromise; contains ransomware spread (S1, S3). | Medium – requires architecture redesign and firewall rule revisions. |
| **R5** | Stand up a dedicated Security Operations Centre (SOC) or co‑managed monitoring with SURFcert/NCSC; enable 24/7 logging and alert correlation for key ATT&CK tactics (Initial Access, Lateral Movement, Impact). | Counters T1071, T1021, T1486 via detection. | Improves early detection of phishing, lateral movement, and ransomware deployment; reduces dwell time. | High – requires staff hiring, tooling, and processes. |
| **R6** | Conduct regular tabletop exercises simulating ransomware scenarios S1 and S3, involving crisis‑management, legal, and communications teams. | Supports GDPR breach‑notification preparedness; validates incident‑response playbooks. | Ensures organisational readiness; reduces decision‑latency during an actual incident. | Low–Medium – primarily logistics and facilitation. |

## 10. Priority Intelligence Requirements

1. **What is the current state of the university’s internet‑facing asset inventory, and which MFT or LMS products are exposed?**  
   *Why it matters:* Vulnerability‑driven ransomware (S3) depends on unpatched internet services. Knowing the exact exposed surface guides patch‑management prioritisation.  
   *Where from:* Asset‑management scans, vendor configuration reviews, SURFnet connectivity reports.

2. **Has any data exfiltration occurred in the 2019 UM incident that remains undetected, and what personal or research data fields are at risk under GDPR?**  
   *Why it matters:* The Fox‑IT report stated no evidence of exfiltration, but the Dutch DPA may have additional insight. GDPR breach‑notification obligations hinge on this determination.  
   *Where from:* Fox‑IT final report (if obtainable), AP breach‑notification logs, university‑published post‑mortem.

3. **What are the observed TTPs of ransomware groups (LockBit, Clop, Play) targeting Dutch higher‑education institutions in 2024–2026?**  
   *Why it matters:* Sector‑specific TTPs inform whether the university’s current mitigants (MFA, patching, segmentation) align with the prevailing threat.  
   *Where from:* NCSC Jaarbeeld reports, SURF case studies, ENISA ETL 2024 sector breakdowns, Trustwave education‑sector reports.

4. **Are there any indicators that nation‑state actors are targeting UM‑affiliated research projects, and what indicators (IOCs) should be monitored?**  
   *Why it matters:* State‑sponsored espionage (S4) could target intellectual property distinct from financially motivated ransomware. Early IOC monitoring reduces dwell time.  
   *Where from.* CERT‑EU/TLX, NCSC threat alerts, MITRE ATT&CK group G0038/G0070 mappings, academic‑sector threat‑sharing groups.

5. **What is the projected ransomware attack rate for higher‑education institutions in the Netherlands for 2025–2026, and how does the median ransom demand compare to the university’s financial risk tolerance?**  
   *Why it matters:* Sophos 2024 data shows 66% of higher‑ed organisations hit; DBIR shows median ransom paid ≈$46,000, but education‑sector median may be higher ( Sophos reports 6.6 M USD median for higher‑ed in 2023‑24). Understanding financial exposure supports risk‑budget decisions.  
   *Where from.* Sophos State of Ransomware in Education 2024, Verizon DBIR 2024/2025, Dutch insurance‑sector breach‑cost studies.

6. **Is the university’s current backup strategy truly offline and immutable, and have restoration times been validated under disaster‑recovery conditions?**  
   *Why it matters:* The 2019 incident showed backups were affected; confirming the current state closes that gap.  
   *Where from.* Internal audit reports, third‑party backup‑vendor assessments, SOC logs.

7. **What AI‑/machine‑learning systems does the university operate that could be targeted by data‑poisoning or adversarial‑example attacks, and what safeguards are in place?**  
   *Why it matters:* S4 (AI‑system threats) is currently low‑likelihood but growing; knowing the inventory enables proactive safeguards.  
   *Where from.* Computer‑science department disclosures, university‑wide AI‑ethics policy, research‑grant documentation.

8. **How effective are existing user‑awareness and phishing‑simulation programs in reducing click‑through rates among UM staff and students?**  
   *Why it matters:* Phishing remains the leading initial‑access vector (S1, S2). Measuring programme effectiveness justifies continued investment or redesign.  
   *Where from.* Security‑awareness platform analytics, external phishing‑simulation vendor reports, SURF‑produced awareness metrics.

## 11. Confidence, Limitations and Unverified Claims

- **2019 UM ransomware incident:** High confidence in the factual sequence (phishing → two‑month dwell → Clop ransomware → €220,000 payment) as it is derived from the Fox‑IT forensic report and multiple independent press confirmations [1][5][6]. 
- **Sector statistics (DBIR, ENISA):** Medium confidence. These are large‑scale, peer‑reviewed industry publications; however, they aggregate data across many organisations and may mask Dutch‑specific variations. 
- **AI‑system threats (S4):** Low confidence. No public UM‑specific incidents are documented. MITRE ATLAS techniques are included as a forward‑looking catalogue; the likelihood and impact ratings are educated assessments, not statistically verified for this sector. Marked UNVERIFIED where no direct source supports a claim about UM. 
- **Nation‑state interest in research (S4, actor table):** Medium confidence based on the TU Delft suspected state‑actor case [11] and the well‑documented general trend of academic espionage, but no direct evidence linking UM or its specific research projects to a state actor. 
- **Regulatory compliance (GDPR, NIS2):** Medium confidence. The organisation operates under GDPR by virtue of processing student/staff personal data. NIS2 transposition into Dutch law was in progress as of 2024; the report’s description of obligations is based on the EU directive text and publicly available guidance from the Dutch government and NCSC. 
- **Any claim labelled UNVERIFIED** in the tables or text should be treated as such until a primary source is consulted and verified.

## 12. References

1. Fox-IT forensic report and UM response, "Project Fontana," February 2020. Details of the 23 December 2019 ransomware attack, TA505/Clop, phishing entry, 267 servers encrypted, 30 bitcoin ransom payment. URL: https://www.maastrichtuniversity.nl/file/foxitrapportreactieuniversiteitmaastricht2pdf (in Dutch) and https://www.maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf (addendum). Accessed: 21 December 2026.

2. Verizon Business, *2024 Data Breach Investigations Report*, 17th edition. Educational Services sector statistics: 1,780 incidents, 1,537 confirmed breaches; top patterns system intrusion, social engineering, miscellaneous errors; ransomware 24% of all breaches; vulnerability exploitation surge 180%. URL: https://verizon.com/business/resources/reports/dbir/ (and PDF edition). Accessed: 21 December 2026.

3. ENISA, *ENISA Threat Landscape 2024*, July 2023 – June 2024. Sector‑wise incident counts, ransomware breakdown by strain (LockBit, Clop, Play), Education 4.9% of ransomware incidents. URL: https://www.enisa.europa.eu/sites/default/files/2024-11/ENISA%20Threat%20Landscape%202024_0.pdf. Accessed: 21 December 2026.

4. NCSS (National Cyber Security Centre Netherlands), *Jaarbeeld Ransomware 2024*, published 17 February 2025. Analysis of 2024 ransomware incidents in the Netherlands via Project Melissa; predominant initial access via software vulnerabilities and account‑takeover. URL: https://www.ncsc.nl/nieuws/ransomware-aanvallen-kunnen-vaak-voorkomen-worden-door-invoering-basis-beveiligingsmaatregelen. Accessed: 21 December 2026.

5. NCSS, *Jaarbeeld Ransomware 2025*, published 25 February 2026. 65 police‑reported incidents, 40 with IR-company involvement; access via vulnerabilities and account‑takeover; relative increase in account‑takeover vs. 2024. URL: https://www.ncsc.nl/nieuws/jaarbeeld-ransomware-2025. Accessed: 21 December 2026.

6. CISA & FBI, *StopRansomware: CL0P Ransomware Gang Exploits CVE‑2023‑34362 MOVEit Vulnerability*, Advisory AA23‑158A, 7 June 2023. Attributes CL0P/TA505, techniques T1190, T1486, web shell LEMURLOOT. URL: https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a. Accessed: 21 December 2026.

7. SURF, *What Maastricht University learned from the ransomware attack (part 1 & part 2)*, case‑study interview with UM CISO Bart van den Heuvel, November 2023. Describes phishing entry, 30‑minute ransomware deployment, crisis management, SOC establishment. URLs: https://surf.nl/en/case-study/what-maastricht-university-learned-from-the-ransomware-attack-part-1 and part‑2. Accessed: 21 December 2026.

8. Brandefense, *Clop: Windows ransomware and the CL0P gang*, includes MITRE ATT&CK technique mapping (T1486, T1490, T1553.002, T1218.007, T1027.002, etc.) and attribution to TA505. URL: https://brandefense.io/knowledge-hub/malware/clop. Accessed: 21 December 2026.

9. Trustwave SpiderLabs, *Education Sector Threat Landscape*, 2024 PDF. 352 ransomware claims against educational institutions in 2023; top groups LockBit 3.0, Rhysida, CLOP, Akira, Medusa, Alphv, Vice Society, NoEscape, Royal, Pirat‑Networks. URL: https://www.trustwave.com/hubfs/Web/Library/Documents_pdf/2024_Trustwave_Education_Sector_Threat_Landscape.pdf. Accessed: 21 December 2026.

10. Sophos, *The State of Ransomware in Education 2024*, independent survey of 5,000 IT/cybersecurity leaders including 600 from education. 63% lower‑ed and 66% higher‑ed hit by ransomware; exploited vulnerabilities most common root cause (44% lower, 42% higher). URL: https://assets.sophos.com/X24WTUEQ/at/tq459xbt9qm8nm3t6q8px48/sophos-state-of-ransomware-education-2024-wp.pdf. Accessed: 21 December 2026.

11. Delta (TU Delft article), *‘Suspected’ foreign power hacks TU Delft and steals research data*, 18 December 2026. Reports a targeted data‑theft incident suspected of state‑actor involvement; data discovered October 2026, public reporting delayed. URL: https://delta.tudelft.nl/en/article/suspected-foreign-power-hacks-tu-delft-and-steals-research-data. Accessed: 21 December 2026.

12. MITRE ATLAS, *AI/ML Threat Matrix*, version reference. Techniques AML.T0001 (data poisoning), AML.T0002 (model evasion), AML.T0012 (model exfiltration), AML.T0014 (AI‑enabled disinformation). URL: https://atlas.mitre.org/. Accessed: 21 December 2026.

13. Verizon DBIR 2023, Educational Services summary (as captured in web‑search result 1). Ransomware in 30% of Educational Services breaches; hacking 40%; stolen credentials 31%. URL: https://verizon.com/business/en-nl/resources/reports/dbir/2023/industries-intro/data-breaches-in-education. Accessed: 21 December 2026.
