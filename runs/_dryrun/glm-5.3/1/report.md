# Generic Threat Landscape Report — Maastricht University (UM)

**Report date:** 20 December 2026
**Classification:** Public / open-source
**Scope:** Strategic threat landscape, Maastricht University, Netherlands

---

## 1. Executive Summary

Maastricht University is a highly internationally networked public research university (~22,900 students, ~4,780 FTE staff [15]) with a publicly documented history as a ransomware victim: on 23 December 2019 TA505 deployed Clop ransomware on 267 Windows servers after a two-month intrusion begun with two phishing e-mails, and UM paid a ~€200,000 ransom [1][3][5]. That history, combined with sector evidence from the Verizon DBIR, ENISA and SURF, makes **ransomware with data extortion the top threat**, followed closely by **credential phishing and account takeover**, **exploitation of unpatched perimeter/VPN systems**, **state-linked espionage against research and dual-use knowledge**, and **AI-enabled social engineering**. The 2019 incident shows the attack chain that still dominates sector breaches today (phishing → dwell → privilege escalation → encryption), but the criminal ecosystem has shifted from pure encryption to multi-extortion with data leak sites [10][12].

The most important strategic decisions for UM leadership are: (1) close the residual gaps that enabled the 2019 attack — patch/asset management, segmentation, and monitoring — and verify they stay closed; (2) prepare for the Dutch Cybersecurity Act (NIS2 implementation), which designates publicly funded higher education and brings registration, 24-hour incident reporting and a duty of care, with designation expected around early 2027 [11][24]; (3) treat AI both as a threat amplifier (LLM-generated spearphishing, deepfakes) and as an attack surface (UM-hosted AI services and research models); and (4) formalize ransom decision-making, offline backups and crisis exercising, since the sector-wide evidence shows preparedness — not paying or not paying — determines impact [5][10][23].

Overall confidence in this assessment is **Medium-High**: it rests on a verified, unusually transparent primary source (the Fox-IT forensic report and the Dutch Education Inspectorate's independent inquiry) plus current sector statistics from Verizon, ENISA, NCSC and SURF. Confidence is lower on espionage specifics, which are inherently under-reported.

---

## 2. Scope, Assumptions and Method

**Included:** strategic threats to UM as an organization — ransomware, credential phishing, vulnerability exploitation, espionage against research, DDoS, insider risk, third-party/supply-chain risk, and AI-related threats (both attacks on AI systems and AI-enabled attacks). Public incidents at UM itself and at comparable Dutch/European universities. Dutch and EU regulatory context (GDPR, NIS2/Cybersecurity Act).

**Excluded:** any technical assessment of UM's current internal security posture (no scanning, probing or interaction with UM systems was performed, per the public-information rule), financial-asset specifics, and student-level individual threat cases.

**Time window:** the landscape is current as of December 2026. Sector statistics come from the 2025 editions of the Verizon DBIR (published April 2025) and ENISA Threat Landscape (reporting period July 2024–June 2025) [8][12], the NCSC Jaarbeeld Ransomware 2025 [18], and the SURF 10-year retrospective Cyberdreigingsbeeld (2014–2024, published October 2024) [10]. The UM incident itself dates from December 2019 [1].

**Tools used:** web search and page extraction of public sources during this session. All URLs cited were either opened directly or returned by search in this session.

**Assumptions (stated explicitly):**
- UM's publicly stated size and profile (European-facing, 61% foreign students, six faculties including Health/Medicine, Psychology and Neuroscience, and Science and Engineering) are taken from UM's own facts-and-figures page [15].
- Because UM is publicly funded and Dutch, it falls under the planned Cyberbeveiligingsregeling hoger onderwijs designating all publicly funded universities as "important entities" under the Dutch Cybersecurity Act [11][24].
- UM hosts and uses AI/ML research capability (data science and AI are named research strengths); the exact production AI systems are not publicly inventoried, so AI-specific scenarios are grounded in general higher-education AI adoption and labelled as assessments where they rely on assumption. UNVERIFIED where noted.
- The 2019 attack is treated as evidence of UM's *attractiveness and historic exposure*, not of its current security state; UM has publicly stated it rebuilt backup and hygiene measures after the incident [2][3].

---

## 3. Organization Profile and Critical Assets

Maastricht University is the Netherlands' most international public research university: 22,933 enrolled students in 2025, 61% foreign, 128 nationalities, with 2,728 academic and 2,054 support FTE staff, €704M total revenue (2025), including €146M contract research revenue and €82M third-party funding [15]. It operates from the Maastricht city centre and Randwyck (medical) campus, with satellite offices in Venlo, Brussels and Bangalore [25]. **UNVERIFIED but widely reported**: UM ranks around the top 250–300 globally (QS), which raises its visibility to reconnaissance actors. Its faculties span Arts and Social Sciences; Health, Medicine and Life Sciences; Law; Psychology and Neuroscience; Science and Engineering; and the School of Business and Economics [25].

**Assets attackers want:**
- **Research data and intellectual property**: medical/brain-imaging and life-science research data, health-cohort data, engineering and materials research, contract research for industry and EU programmes (€146M/yr in contract revenue [15]). Nation-state interest in Dutch science is publicly warned about by the AIVD, which states that countries such as China and Russia use the higher education sector for espionage [20].
- **Personal data**: ~23,000 student records, ~5,600 staff records, medical/psychology research participant data — high GDPR exposure; UM filed a report with the police and the Dutch GDPR regulator during the 2019 incident [4][6].
- **Operational continuity**: e-mail, learning management, exam scheduling, payroll, and hospital-linked (MUMC+) research systems; the 2019 attack took nearly all Windows systems down from 24 December to early January [1][5].
- **Credentials and identity**: the 2019 attackers harvested network topology, usernames and passwords [1]; credential harvesting is the sector's top hacking action [8].
- **Financial flows**: tuition, grants and procurement — enabling invoice/procurement fraud scenarios.

**Regulatory context:** GDPR (applies directly, and breach notification duties are exercised in practice [6]); the Dutch Cybersecurity Act (Cyberbeveiligingswet, the NIS2 implementation) entered into force 15 August 2026 for already-designated sectors, with publicly funded higher education to be designated by ministerial regulation — registration and incident-reporting duties expected to apply from around 1 April 2027 and the duty of care 36 months after designation, under supervision of the Inspectie van het Onderwijs and with SURFcert positioned as the intended sector CSIRT [11][24].

**Publicly known technology footprint (from the incident record, historical):** in 2019 UM ran 1,647 Linux and Windows servers and 7,307 workstations, an Active Directory domain ("UNIMAAS"), Windows file/e-mail servers, VDI, McAfee and Windows Defender antivirus, and online backups — 267 domain-joined Windows servers were encrypted, including some online backups; Linux/Unix and macOS systems were not encrypted by the Clop payload [1][4]. Current internal architecture is not publicly inventoried; UM is connected to the SURF national research network and participates in SURFcert coordination [4][6].

---

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to UM | MITRE ATT&CK Group ID | Reference |
|---|---|---|---|---|---|
| TA505 (Fox-IT attribution; MITRE associates TA505 with Indrik Spider) | Russia-based cybercrime syndicate | Financial (ransomware, extortion) | Actual attacker in the December 2019 Clop ransomware incident; 150+ victims since Feb 2019 per Fox-IT | G0119 (Indrik Spider/Evil Corp — associated group names include TA505) | [3][4][13] |
| Akira, SafePay, Qilin RaaS operators and affiliates | Ransomware-as-a-service criminal groups | Financial | Most-deployed ransomware strains against EU organizations July 2024–June 2025 (11.6%, 10.1%, 7.5% of claims); universities are frequent victims (e.g., Université Paris-Saclay, Aug 2024) | none published / n/a | [12] |
| Generic initial-access brokers & infostealer operators | Cybercrime supply chain | Financial (sell access) | Sell network access to ransomware operators; credential markets feed the sector's dominant vector (use of stolen credentials, 24% of education breaches) | n/a | [8][12] |
| China-linked state actors | State-sponsored espionage | Strategic/economic espionage | AIVD publicly warns that China and Russia use Dutch higher education for espionage; Chinese espionage focus on high-tech, semiconductors and knowledge-intensive sectors is a stated Dutch government concern; UM's engineering, medical and materials research fits the target set | UNVERIFIED for specific groups vs. UM (e.g., APT40-type maritime/academic collectors) — no UM-specific public attribution | [20][26] |
| Russia-linked state actors | State-sponsored espionage / disruption | Geopolitical | Named by Dutch intelligence among the main cyber threats to the Netherlands; hybrid pressure on European institutions including academia | n/a vs. UM specifically | [20] |
| Hacktivists / pro-Russian and pro-Palestinian collectives | Ideologically motivated | Disruption, attention | DDoS is a permanent sector threat per SURF; European institutions (incl. universities) are recurring DDoS targets, notably since 2022 | n/a | [10][12] |
| Students / opportunistic insiders | Insider (low sophistication) | Grades, access, curiosity | Recognized actor category in the Dutch education threat picture (manipulating exam systems); insider presence is non-trivial in DBIR education data (internal actors in 38% of breaches) | n/a | [8][10] |

---

## 5. Top Threat Scenarios

**S1 — Ransomware with data extortion (multi-extortion).**
Likelihood: **High**. UM is a proven victim [1]; ransomware is present in 44% of all breaches (up 37% year-over-year) and is the top malware variety in education (30%) [8][9]; the SURF 10-year review names ransomware the sector's biggest threat, and the post-2020 norm is publication of stolen data on leak sites (double/triple extortion), which the 2019 Clop incident did not feature [10]; ENISA records 82 variants with Akira, SafePay and Qilin leading EU claims, and the ENISA education example (Université Paris-Saclay) lost all internal servers for weeks [12]. Impact: full IT outage for days–weeks, research data loss, GDPR breach notification, extortion pressure via leak site, reputational and exam continuity damage — the 2019 incident cost UM ~€200k in ransom plus months of recovery work and inspection [1][5][7]. ASSESSMENT (High confidence): a repeat is the single most consequential scenario, but multi-extortion means the confidentiality damage today would be greater than in 2019.

**S2 — Credential phishing and account takeover (including MFA gaps).**
Likelihood: **High**. Two phishing e-mails opened on 15–16 October 2019 started the UM intrusion [1]; DBIR education data: use of stolen credentials is the top hacking variety (24%), and system intrusion + social engineering + miscellaneous errors account for 80% of education breaches [8]. The January 2025 TU/e intrusion entered via leaked credentials plus a VPN without MFA and was preparing ransomware [19]. Impact: initial foothold for ransomware or mailbox-driven invoice/fraud attacks; UK survey data shows phishing is near-universal in higher education (97% of further/higher institutions reporting phishing attempts) [17].

**S3 — State-linked espionage against research data and intellectual property.**
Likelihood: **Medium**. The AIVD warns publicly that China and Russia use the higher education sector for espionage [20]; DBIR shows espionage motives in 18% of education breaches (the highest espionage share of any sector) [8]; Dutch ministers have publicly flagged intensifying Chinese espionage aimed at semiconductor and high-tech knowledge [26]. No public attribution exists of espionage against UM itself — likelihood is driven by sector-level evidence and UM's medical/engineering/European-policy research profile. Impact: silent, long-horizon loss of research IP, cohort/clinical data, EU project deliverables; detection typically lags by years [12]. ASSESSMENT (Medium confidence): attribution-poor reporting means this threat is more likely than the public record shows.

**S4 — Exploitation of unpatched perimeter devices, VPNs and internet-facing servers.**
Likelihood: **Medium-High**. The 2019 privilege-escalation step exploited a server with missing security updates on 21 November [1]; vulnerability exploitation as initial vector rose 34% globally in the 2025 DBIR with a focus on zero-days in perimeter devices and VPNs [9]; exploitation of vulnerabilities appears in 16% of EMEA breaches [8]. Impact: direct foothold without any user interaction; the TU/e 2025 case shows the same class of weakness (unauthenticated VPN path) being used for ransomware staging [19].

**S5 — DDoS and service disruption.**
Likelihood: **Medium**. SURF lists DDoS as a permanent, frequently seen sector threat, cheap to execute via botnets, mitigated largely by SURF network protections [10]; UK higher education reports 36% of institutions experiencing denial-of-service attempts [17]; hacktivist DDoS against European institutions remains a background feature of the ENISA landscape [12]. Impact: exam/teaching disruption, usually recoverable; low data-confidentiality impact.

**S6 — AI-enabled social engineering and AI-system attacks.**
Likelihood: **Medium-High for AI-enabled attacks** (LLM-generated spearphishing, deepfake voice/video of executives or grant officers, convincing multilingual lures against a 61%-international community); **Low-Medium for attacks on UM-hosted AI systems** (prompt injection against university chatbots/agents, model or training-data theft), contingent on UM's internal AI deployment, which is not publicly inventoried (UNVERIFIED). Evidence: MITRE ATLAS documents real-world techniques including LLM Prompt Injection (AML.T0051, maturity: realized), Spearphishing via Social Engineering LLM (AML.T0052.000), Deepfake-Assisted Phishing (AML.T0052.001), and AI Intellectual Property Theft (AML.T0048.004) [14]; generative AI is explicitly called out by SURF as a new factor refining sector threats [10]. Impact: better-targeted S1/S2 chains; research-model theft; possible manipulation of AI-supported grading or administrative agents.

**S7 — Data breach via misconfiguration, error or insider.**
Likelihood: **Medium**. Miscellaneous Errors is one of the three top education breach patterns [8]; internal actors appear in 38% of education breaches [8]; Dutch sector history includes major data leaks at comparable institutions (HAN, 2021) [10]; the SURF/BDO awareness survey shows staff still need clearer rules on handling sensitive data and allowed tools [27]. Impact: GDPR fines and notification duties, reputational harm; medical/psychology research data raises severity.

**S8 — Third-party / supply-chain compromise.**
Likelihood: **Medium**. Breaches involving third parties doubled globally in the 2025 DBIR [9]; the Dutch sector experienced a vendor incident (access-pass supplier, 2022) with cascading institutional impact [10]; universities run hundreds to thousands of supplier contracts, which is precisely why Dutch higher education got a longer transition to NIS2 duty-of-care [28]. Impact: ransomware or data breach arriving via a supplier (learning platforms, HR/payroll, research IT, managed service providers).

---

## 6. Sector Statistics and Trends

- **Verizon DBIR 2025, Educational Services section (NAICS 61):** 1,075 incidents, 851 with confirmed data disclosure. Top patterns: System Intrusion, Miscellaneous Errors and Social Engineering = 80% of breaches. Threat actors: external 62%, internal 38%. Motives: financial 88%, espionage 18%. Data compromised: personal 58%, internal 49%, credentials 12%. Actions: malware 42% (ransomware 30%), hacking 36% (use of stolen credentials 24%) [8].
- **Verizon DBIR 2025, Regions/EMEA section:** malware accounts for 54% of EMEA breaches, most often ransomware (40%); 39% of breaches involve hacking — stolen credentials 24%, exploitation of vulnerabilities 16%; phishing appears in 19% of EMEA breaches [8].
- **Verizon 2025 global highlights:** ransomware present in 44% of breaches (up 37% YoY); exploitation-of-vulnerability as initial vector up 34% (zero-day focus on perimeter devices and VPNs); third-party involvement doubled [9].
- **ENISA Threat Landscape 2025 (reporting July 2024–June 2025; 4,875 incidents):** ransomware is 83.5% of identified malicious code in intrusions and 81.1% of cybercrime claims against EU organizations; 82 ransomware variants observed, led by Akira (11.6%), SafePay (10.1%), Qilin (7.5%); education accounts for 1.7% of recorded incidents — and the education exemplar (Université Paris-Saclay, August 2024) lost all internal servers and ran weeks in degraded mode [12].
- **NCSC Jaarbeeld Ransomware 2025 (Netherlands):** the NCSC, police, public prosecution service and Cyberveilig Nederland exchange monthly ransomware incident data under "project Melissa" to build a national picture of how Dutch organizations are hit by ransomware — confirming sustained ransomware pressure on Dutch organizations including the public/knowledge sector [18].
- **SURF Cyberdreigingsbeeld 2014–2024 (special 10-year edition, October 2024):** names the Maastricht attack as the sector's turning point; ransomware described as the biggest current cyber threat to Dutch education and research; post-2020 trend is extortion-by-publication of stolen data; risk perception for ICT disruption in education was rated "very high" in 2021–2022, still "high" in 2023, while research-domain perception stayed "high"; AI is named as a new factor; 72 institutions / ~2,000 staff participated in the OZON cyber crisis exercise in 2022 [10].
- **Comparitech education ransomware tracking (Q1–Q3 2025):** 180 recorded attacks on education globally in nine months (up 6% on the same period of 2024); average ransom demand ~$444,400; 227,214 records known breached in confirmed attacks [16].
- **UK Cyber Security Breaches Survey 2025 (education institutions findings):** 97% of further/higher education institutions reported phishing attempts in the last 12 months; 15% reported ransomware; 36% denial-of-service; 42% viruses/malware (non-ransomware) [17].
- **Sector ransom economics:** sector reporting on the cited Comparitech/derived figures notes average ransomware ransom demands against higher-education institutions fell from roughly $4M to ~$463k, with recovery costs down 77% in higher education [29] — consistent with the DBIR's observed fall in median ransom paid [9].

---

## 7. Relevant Public Incidents

**Maastricht University, 23 December 2019 (primary case).**
Timeline and techniques: two phishing e-mails opened 15–16 October 2019 on two workstations; SDBBot malware delivered via MS-Office macro established C2 contact every 15 minutes; over Oct–Nov the attacker moved laterally with Meterpreter, PowerSploit, Cobalt Strike, AdFind and PingCastle; EternalBlue exploitation (not always confirmed) and credential dumping with Mimikatz; on 21 November full domain rights were obtained via a server with missing security updates; AV warnings around 19–21 November went unnoticed and antivirus was later disabled; on 23 December Clop ransomware encrypted 267 of 1,647 servers (Windows-domain only, including some online backups) within ~30 minutes. Outcome: all systems offline from 24 December; 30-bitcoin (~€200,000) ransom paid 30 December after Fox-IT assessed rebuild at 2–3 months and decryption-in-house as impractical; systems partially restored by 2 January and education continued from 6 January; no evidence of personal or research data exfiltration beyond topology and credentials (within the investigation's limited scope). Fox-IT attributed the operation to the TA505 criminal group. The Dutch Education Inspectorate concluded UM's *response* was adequate but its *preventive* measures were insufficient (phishing alerts not properly investigated, insufficient monitoring) [1][3][4][5][7].

**Eindhoven University of Technology (TU/e), January 2025.**
A hacker obtained access via a combination of leaked credentials, a VPN without multi-factor authentication and servers that did not detect spoofed copies of themselves; indicators pointed to ransomware staging; forensic work found no evidence of data theft. Directly comparable Dutch university, same sector and network environment (SURF); demonstrates that the leaked-credential + missing-MFA entry path remains live in 2025 [19].

**Université Paris-Saclay, France, August 2024.**
Ransomware (ENISA education exemplar for the 2024–2025 period): all internal servers down, weeks in degraded operating mode — shows the contemporary impact profile of S1 in continental European academia [12].

**Dutch education sector comparables (2020–2022), from the SURF 10-year review:** the HAN data leak (2021), ROC Mondriaan ransomware (2021, chose not to pay and rebuilt, losing IT for an extended period), NWO hack (2021), Log4j emergency patching across the sector (Dec 2021), and the 2022 hack of an access-card vendor with cascading impact on institutions — illustrating the supply-chain scenario (S8) and the pay/don't-pay decision space [10].

**Dutch national context:** Chinese state-backed cyber spies gained access to a Dutch military network in 2023/2024 per the Dutch intelligence services, and the Defence Minister warned in 2025 that Chinese espionage is intensifying with a focus on semiconductors and high-tech — the national backdrop for S3 against knowledge institutions [26].

---

## 8. MITRE ATT&CK Mapping

Matrix: MITRE ATT&CK for Enterprise, current online version as accessed 20 December 2026 [13]. Techniques are tied to scenarios S1–S8; the S1 column is grounded in the documented UM 2019 chain [1][4], generalized to current RaaS tradecraft [8][12].

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.001 | Spearphishing Attachment | S1, S2 | [1][4] |
| Initial Access | T1078.002 | Domain Accounts (use of valid accounts) | S2 | [8][19] |
| Initial Access | T1190 | Exploit Public-Facing Application | S4 | [9][19] |
| Execution | T1204.002 | Malicious File (user execution of macro) | S1 | [4] |
| Execution | T1059.001 | PowerShell | S1 | [4] |
| Persistence | T1547.001 | Registry Run Keys / Startup Folder (SDBBot) | S1 | [4] |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation (unpatched server) | S1, S4 | [1][4] |
| Defense Evasion | T1562.001 | Impair Defenses (disable AV) | S1 | [4][13] |
| Credential Access | T1003.001 | LSASS Memory (Mimikatz) | S1 | [4] |
| Discovery | T1018 | Remote System Discovery (AdFind, PingCastle AD mapping) | S1, S3 | [4] |
| Lateral Movement | T1021 | Remote Services | S1 | [4][13] |
| Command and Control | T1071.001 | Web Protocols (SDBBot/Cobalt Strike C2) | S1 | [4] |
| Exfiltration | T1567.002 | Exfiltration to Cloud Storage | S1, S3 | [13] |
| Impact | T1486 | Data Encrypted for Impact (Clop) | S1 | [4][13] |
| Impact | T1490 | Inhibit System Recovery | S1 | [4][12] |
| Impact | T1498 | Network Denial of Service | S5 | [10][17] |

**MITRE ATLAS techniques** (AI-relevant; tied to S6 — AI-enabled attacks and AI-system attacks — and S3 for model/IP theft):

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Reconnaissance | AML.T0000 | Search Public Data / Open Technical Databases (researcher, project and model artifact enumeration) | S3, S6 | [14] |
| Initial Access | AML.T0052.000 | Spearphishing via Social Engineering LLM | S2, S6 | [14] |
| Initial Access | AML.T0052.001 | Deepfake-Assisted Phishing | S2, S6 | [14] |
| Initial Access / ML Attack | AML.T0051 | LLM Prompt Injection | S6 | [14] |
| Persistence / Abuse | AML.T0053 | AI Agent Tool Invocation (abuse of tool-connected university AI agents) | S6 | [14] |
| Collection | AML.T0056 | Extract LLM System Prompt | S6 | [14] |
| Exfiltration | AML.T0048.004 | AI Intellectual Property Theft (models, training data) | S3, S6 | [14] |

---

## 9. Prioritized Recommendations and Strategic Decisions

1. **Close and continuously verify the 2019 root causes: vulnerability/patch management, asset inventory, and network/identity segmentation.** Fox-IT's own recommendations to UM were exactly these — improve vulnerability and patch management, more segmentation, and implement network and log monitoring [1][4]. The 2025 TU/e case and the DBIR's 34% rise in exploitation-as-entry show these remain the decisive controls [9][19]. Reduces S1/S2/S4. Effort: **Medium–High** (it is a permanent operating discipline, not a project).
2. **Enforce phishing-resistant MFA and conditional access on VPN and remote services.** The TU/e intrusion (leaked credentials + VPN without MFA) and DBIR's stolen-credentials dominance make this the highest-value single control [8][19]. Mitigates T1078, T1566 chains. Effort: **Medium**.
3. **Ransomware-specific resilience: immutable/offline backups and tested recovery for "crown jewel" processes** (exams, payroll, mail, research storage). The 2019 attack encrypted online backups [1]; UM has since stated all critical systems have online and offline backups [3] — the strategic decision is to *test* them against domain-wide encryption and to define rebuild-vs-pay decision criteria in advance. Reduces S1 impact from months to days. Effort: **Medium**.
4. **Treat the Dutch Cybersecurity Act as a programme with a hard timeline.** Registration and 24/72-hour incident reporting duties are expected to bite around April 2027, with the duty of care (risk management in ten areas including MFA and incident handling, plus board-level accountability and training) 36 months later [11][24]. The strategic decision is to use the transition period to build the supplier inventory and NIS2-aligned controls rather than defer. Reduces regulatory and operational risk across S1–S8. Effort: **High** (especially supplier/supply-chain oversight [28]).
5. **Standing detection and 24/7 monitoring with defined phishing-alert triage.** The Inspectorate found alerts were noticed but not acted on [5]; tools were overwhelmed by alert volume [21]. Centralized SOC/SIEM with tuned phishing escalation (or SURF/sector-shared services) directly addresses the failure mode of the 2019 dwell time. Reduces S1/S2 likelihood of progressing past initial access. Effort: **Medium–High**.
6. **Counter-espionage measures around sensitive research:** export-control and knowledge-security screening for collaborations, data-access controls and anomaly monitoring on research repositories, briefing of PIs on targeted phishing (M&A of ideas, fake conference/grant lures). Grounded in AIVD warnings and the 18% espionage share in education breaches [8][20]. Reduces S3. Effort: **Medium**.
7. **AI governance covering both directions:** security requirements for any UM-deployed LLM agents (least-privilege tool access, output filtering, prompt-injection testing per ATLAS mitigations), rules on researcher use of external AI services for sensitive data, and awareness training on deepfake-enabled fraud (executive/grant-officer impersonation). Reduces S6 and complements S2. Effort: **Medium**.
8. **Third-party risk management:** classify suppliers by access and impact, contractual security requirements, and monitoring — justified by the doubling of third-party breaches and the Dutch sector's vendor incident experience [9][10][28]. Reduces S8. Effort: **Medium–High**.
9. **Exercise, report and share.** Continue participation in SURF OZON-style crisis exercises and SURFcert/NCSC information sharing; UM's 2019 openness was explicitly credited with raising the whole sector's resilience [7][10]. Reduces response time across all scenarios. Effort: **Low–Medium**.
10. **Stop:** stop tolerating unmanaged, unpatched servers anywhere in the estate (the 21 November escalation vector [1]); stop uncontrolled macro execution (the SDBBot delivery path [4]); stop treating AV console alerts as noise without triage (the missed 19–21 November warnings [4][5]).

---

## 10. Priority Intelligence Requirements

**PIR 1:** Which ransomware affiliates/strains are currently targeting Dutch or Benelux higher-education institutions, and with which initial-access vectors (phishing vs. credential stuffing vs. perimeter exploitation)? — Determines whether investment emphasis goes to MFA/phishing controls or edge-device patching (S1 vs. S2/S4). — Sources: NCSC Jaarbeeld/project Melissa outputs [18], SURFcert incident feeds [10], ransomware leak-site monitoring (Comparitech-style tracking [16]).

**PIR 2:** Which of UM's research domains are actively targeted by state-linked collection (medical imaging, neuroscience, engineering/EU-policy), and with which tradecraft? — Shapes knowledge-security screening and researcher awareness priorities (S3). — Sources: AIVD/MIVD annual reports and advisories [20], ENISA state-actor sections [12], sector intelligence via SURF.

**PIR 3:** What is the actual state of UM's supplier ecosystem in terms of security posture and NIS2 readiness? — The Cybersecurity Act transition period exists specifically to fix this; the answer drives procurement and contract strategy (S8) [24][28]. — Sources: internal supplier audit, SURF audit frameworks [23], regulator guidance from the Inspectie van het Onderwijs.

**PIR 4:** Which UM-facing AI systems (chatbots, agents, research models) are exposed to prompt injection, tool abuse or model theft, and what would an attacker reach through them? — Determines whether AI is primarily a threat amplifier or a concrete attack surface (S6). — Sources: MITRE ATLAS case studies and mitigations [14], internal AI red-teaming, vendor advisories.

**PIR 5:** How effective are UM's offline/immutable backups against a full-domain encryption event in practice (tested recovery time)? — Directly determines the pay/don't-pay decision and expected outage in S1. — Sources: internal recovery exercises; comparative incident data (UM 2019 [1], ROC Mondriaan [10], Paris-Saclay [12]).

**PIR 6:** What are the current exploitation timelines and known-exploited status for the specific perimeter devices, VPN and remote-access products in UM's (to-be-inventoried) estate? — Drives patch prioritization against KEV-listed exploitation (S4). — Sources: CISA Known Exploited Vulnerabilities catalog and NVD feeds (entry points listed in the brief), vendor PSIRT advisories.

**PIR 7:** How prevalent and successful are deepfake/LLM-assisted social-engineering attempts against Dutch academic institutions (student-helpdesk, HR, finance fraud)? — Sizes the awareness and verification-workflow investment for S6/S2. — Sources: NCSC advisories [18], ATLAS real-world case data [14], SURF awareness measurements [27].

---

## 11. Confidence, Limitations and Unverified Claims

**Well-established (High confidence):** the facts of the 2019 UM incident (dates, 267 servers, techniques, ransom payment, TA505 attribution by Fox-IT, no exfiltration evidence within investigation scope) come from the university's own publication of the Fox-IT report and an independent Dutch Education Inspectorate inquiry [1][3][4][5]. Sector statistics are from the authoritative editions named in section 6.

**Medium confidence:** scenario likelihoods combine sector data with organizational inference; S3 (espionage) rests on national warnings and sector-level motives data, not on any UM-specific public attribution — this is an ASSESSMENT. The MITRE association of TA505 with G0119 (Indrik Spider/Evil Corp) reflects MITRE's current group mapping, and ransomware group structures have rebranded/fragmented considerably since 2019, so the specific actor of 2019 is not the threat of today; the *pattern* is [12][13].

**Unverified / flagged claims:**
- UM's exact current IT estate, EDR coverage, backup architecture and AI deployments are not publicly inventoried; statements that these improved after 2019 come from UM's own communications [2][3] and could not be independently confirmed (UNVERIFIED).
- UM's QS ranking position (≈254, 2027 edition) comes from a third-party aggregator site, not the QS site itself (UNVERIFIED) [25].
- Ransom-fund economics for higher education (fall from ~$4M to ~$463k demands) derive from secondary sector reporting of Comparitech/industry data [29] and should be treated as indicative.
- The AIVD warning on China/Russia using higher education was verified via a Utrecht University news page describing the AIVD advisory [20]; the primary AIVD publication was not opened in this session.
- Education's low share (1.7%) of ENISA-recorded incidents is a reporting artefact (28.5% of incidents had no sector; espionage is typically reported with multi-year delay) and should not be read as low targeting [12].
- DBIR education percentages mix K-12 and higher education in NAICS 61; UM-specific inference is approximate [8].

**Currency limits:** the 2025 DBIR and ETL are the newest editions opened; newer 2026-edition statistics may exist but were not used. Dutch NIS2 dates for higher education are still designation-dependent and may shift [11][24].

---

## 12. References

[1] Response of Maastricht University to FOX-IT report (management summary of Project Fontana) — Maastricht University — 5 February 2020 — https://www.maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf — accessed 20 December 2026
[2] Cyber attack — a summary — Maastricht University — undated (Dec 2019/Jan 2020 updates) — https://www.maastrichtuniversity.nl/cyberaanval-een-overzicht — accessed 20 December 2026
[3] TA505 Hackers Behind Maastricht University Ransomware Attack — BleepingComputer — 7 February 2020 — https://www.bleepingcomputer.com/news/security/ta505-hackers-behind-maastricht-university-ransomware-attack — accessed 20 December 2026
[4] Ransomware attack 2019 Maastricht University (UM) — presentation by Bart van den Heuvel, CISO UM (via GÉANT) — 9 June 2020 — https://connect.geant.org/wp-content/uploads/2020/10/Presentation-ransomware-attack-2019.pdf — accessed 20 December 2026
[5] Report cyberattack Maastricht University (Dutch Education Inspectorate inquiry report) — Inspectie van het Onderwijs (via Security Delta / HSD) — 2020 — https://securitydelta.nl/media/com_hsd/report/550/document/report-cyberattack-maastricht-university-complete.pdf — accessed 20 December 2026
[6] Maastricht University ransomware: behind the scenes — SURF.nl — undated — http://www.surf.nl/en/case-study/maastricht-university-ransomware-behind-the-scenes — accessed 20 December 2026
[7] What Maastricht University learned from the ransomware attack (part 2) — SURF.nl — 22 November 2023 — https://www.surf.nl/en/case-study/what-maastricht-university-learned-from-the-ransomware-attack-part-2 — accessed 20 December 2026
[8] 2025 Data Breach Investigations Report — Verizon — April 2025 (Educational Services section; EMEA section) — https://www.verizon.com/business/resources/reports/2025-dbir-data-breach-investigations-report.pdf — accessed 20 December 2026
[9] Verizon's 2025 Data Breach Investigations Report: EMEA — Verizon — 2025 — https://www.verizon.com/about/news/2025-data-breach-investigations-report-emea — accessed 20 December 2026
[10] Cyberdreigingsbeeld 2014–2024: onderwijs en onderzoek, speciale editie — SURF — October 2024 — https://www.surf.nl/files/2024-10/surf-cyberdreigingsbeeld-2014-2024-def.pdf — accessed 20 December 2026
[11] Cybersecurity Act: current status, timetable and implications for higher education — SURF — 2026 — https://surf.nl/en/news/cybersecurity-act-current-status-timetable-and-implications-for-higher-education — accessed 20 December 2026
[12] ENISA Threat Landscape 2025 — ENISA — 1 October 2025 — https://www.enisa.europa.eu/sites/default/files/2025-11/ENISA%20Threat%20Landscape%202025.pdf — accessed 20 December 2026
[13] Indrik Spider (G0119, associated groups incl. TA505) — MITRE ATT&CK — last modified 31 July 2026 — https://attack.mitre.org/groups/G0119/ — accessed 20 December 2026
[14] MITRE ATLAS knowledge base (techniques AML.T0051, AML.T0052.000, AML.T0052.001, AML.T0053, AML.T0056, AML.T0048.004; ATLAS data v2026.01) — MITRE — accessed 20 December 2026 — https://atlas.mitre.org/ and https://github.com/mitre-atlas/atlas-data/blob/main/dist/v6/ATLAS-2026.01.yaml
[15] Facts & figures — Maastricht University — 2025 data (Annual Report 2025) — https://www.maastrichtuniversity.nl/about-um/organisation/facts-figures — accessed 20 December 2026
[16] Education Ransomware Roundup: Q1-Q3 2025 — Comparitech — 30 October 2025 — https://comparitech.com/news/education-ransomware-roundup-q1-q3-2025-stats-on-attacks-ransoms-and-data-breaches — accessed 20 December 2026
[17] Cyber security breaches survey 2025: education institutions findings — GOV.UK (DSIT) — 2025 — http://www.gov.uk/government/statistics/cyber-security-breaches-survey-2025/cyber-security-breaches-survey-2025-education-institutions-findings — accessed 20 December 2026
[18] Jaarbeeld Ransomware 2025 (project Melissa) — NCSC Netherlands — 2025 — https://www.ncsc.nl/ransomware/jaarbeeld-ransomware-2025 — accessed 20 December 2026
[19] Cyberaanval: hacker wilde waarschijnlijk ransomware plaatsen — Cursor (TU Eindhoven) — May 2025 — https://www.cursor.tue.nl/nieuws/2025/mei/week-3/cyberaanval-hacker-wilde-waarschijnlijk-ransomware-plaatsen — accessed 20 December 2026
[20] Lack of cybersecurity screening for business sector could affect universities (AIVD warning) — DUB, Utrecht University — 2024 — https://dub.uu.nl/en/news/lack-cybersecurity-screening-business-sector-could-affect-universities — accessed 20 December 2026
[21] Common IT Problems Hampered Dutch University's Response to Hackers — Wall Street Journal — 14 February 2020 — https://wsj.com/articles/common-it-problems-hampered-dutch-universitys-response-to-hackers-11581676203 — accessed 20 December 2026
[22] Netherlands University Pays $240,000 After Targeted Ransomware Attack — SecurityWeek — February 2020 — https://securityweek.com/netherlands-university-pays-240000-after-targeted-ransomware-attack — accessed 20 December 2026
[23] Weerstand bieden tegen ransomware (anti-ransomware guide, v1.1) — SURF Security Expertise Centrum — 29 April 2025 — https://sec.surf.nl/wp-content/uploads/2024/03/Weerstand-bieden-tegen-ransomware.pdf — accessed 20 December 2026
[24] Dutch NIS2 for universities: draft and dates (Cyberbeveiligingsregeling hoger onderwijs; citing Inspectie van het Onderwijs of 18 August 2026) — GenCompl / Inspectie van het Onderwijs — accessed 20 December 2026 — https://gencompl.ai/regulations/cyberbeveiligingsregeling-hoger-onderwijs and https://www.onderwijsinspectie.nl/actueel/nieuws/2026/08/18/cyberbeveiligingswet-brengt-nieuwe-verplichtingen-met-zich-mee-voor-het-hoger-onderwijs
[25] Maastricht University: fees & ranking (institutional profile) — University.im — undated (2025 data) — https://www.university.im/netherlands/maastricht-university — accessed 20 December 2026
[26] Dutch Minister says China intensifying espionage focused on semiconductors — StratNews Global (reporting Reuters/Defence Minister statement) — 2025 — https://stratnewsglobal.com/europe/dutch-minister-says-china-intensifying-espionage-focused-on-semiconductors/ — accessed 20 December 2026
[27] Kennis over cybersecurity groeit, maar praktijk blijft achter (SURF/BDO security- and privacy-awareness measurement 2024, 27 institutions) — SURF Security Expertise Centra — 2024 — https://sec.surf.nl/kennis-over-cybersecurity-groeit-maar-praktijk-bleef-achter/ — accessed 20 December 2026
[28] NIS2 supply chain in education — GRIP Contracts — 2026 — https://grip-contracts.com/en/insights/nis2-supply-chain-higher-education — accessed 20 December 2026
[29] Onderwijssector steeds beter gewapend tegen ransomware — Dutch IT Channel (reporting industry ransomware statistics for education) — 2025 — https://www.dutchitchannel.nl/news/713312/onderwijs-sector-steeds-beter-gewapend-tegen-ransomware — accessed 20 December 2026
