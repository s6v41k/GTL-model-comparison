## 1. Executive Summary

Maastricht University (UM) is a public research university of roughly 23,000 students and several thousand staff, half of them international, and it holds exactly the asset mix that drives the two dominant threat streams against the Dutch higher-education sector: personally identifying data of a large international population (regulatory exposure under GDPR) and commercially and geopolitically valuable research output, particularly in health/life sciences, data science and European studies [1][9][15][16].

The most significant threat is a repeat of UM's own history: a criminal ransomware-and-extortion intrusion entering via phishing and unpatched infrastructure, culminating in encryption and data theft. This is not hypothetical for UM — it happened in December 2019, when Clop ransomware encrypted 267 Windows servers after a ten-week dwell time that began with two opened phishing emails, and UM paid a Bitcoin ransom of roughly EUR 200,000 [1][3]. Sector data confirms the pattern persists: System Intrusion (ransomware-driven) remains the top breach pattern in education, and 44% of all breaches globally now involve ransomware [5].

The second stream is state-directed espionage against research and knowledge, where the Dutch intelligence services assess China as the single greatest threat to Dutch knowledge institutions, using both cyber intrusion and legal/insider channels such as scholarship-linked students [9][10].

The key strategic decisions are: close the specific gaps identified in the 2019 post-mortem that the sector still shows (patching, network segmentation, MFA, monitoring/SOC staffing, tested backups) [1][7]; prepare for NIS2-derived obligations under the Dutch Cyberbeveiligingswet, expected to reach universities around 2027 [19]; and govern AI adoption, where UM is both a target (AI-enabled attacks, model/data theft) and a growing operator of LLM-dependent services [7][14]. Overall confidence in this assessment is High for criminal scenarios, Medium for espionage and AI scenarios.

## 2. Scope, Assumptions and Method

This GTL covers the organization-level threat landscape for Maastricht University as a whole: its education operations, research enterprise, administrative services and its connection to the Dutch education and research network. It is strategic: no vulnerability assessment, no scanning, and no interaction with any UM system was performed. All sources are public and were retrieved via web search and page retrieval during this session (December 2026).

In scope: criminal threats (ransomware, credential theft, fraud, DDoS), state espionage against research, insider risk, supply-chain/cloud dependence, AI-specific threats to and enabled by AI systems, and the regulatory drivers (GDPR, Dutch NIS2 implementation) that shape the risk picture.

Excluded: internal UM security posture beyond what UM or investigators published, individual student/staff behaviour, and physical security.

Time window: the evidence base runs from the October–December 2019 intrusion through publications up to December 2026. The "current" picture is anchored to the 2025 DBIR (published 2025), ENISA Threat Landscape 2024 (July 2023–June 2024 reporting window), SURF's 2024 Cyber Threat Assessment, the 2025 Dutch Threat Assessment of State Actors, and 2026 coverage of the Cyberbeveiligingswet.

Assumptions:
- UM's estate is broadly comparable to other Dutch research universities (Windows-centric server estate, Microsoft 365/cloud services, SURF connectivity) — supported by the 2019 forensic description of 1,647 servers and 7,307 workstations [1] and by SURF sector reporting [7].
- UM continues its 2019-incident follow-up programme (SOC, awareness, segmentation) as publicly committed [1]; its current maturity is not publicly verifiable and is labelled accordingly.
- Figures for staff headcount vary between sources (~4,400 to ~6,000 depending on year and counting method) [15][16]; student numbers are taken from UM's own facts page.

## 3. Organization Profile and Critical Assets

Maastricht University is the second-youngest of the fourteen Dutch universities, established in 1976, with six faculties including Health, Medicine and Life Sciences (tied to the Maastricht UMC+ academic hospital), Law, Psychology and Neuroscience, Arts and Social Sciences, Science and Engineering (home to the Department of Data Science and Knowledge Engineering), and the School of Business and Economics [15]. UM's own facts page reports 22,933 enrolled students in 2025 (23,324 in 2024) and 48–49% international academic staff [16]; Wikipedia reports 22,976 students in 2023 of whom 59% were international, and over 4,000 employees [15]. UNVERIFIED but consistently reported across these sources: total staff is on the order of 4,500–6,000 FTE. The institution hosts UNU-MERIT (a United Nations University research institute on the campus) and is embedded in the Brightlands Limburg innovation campuses with regional industry [15].

What attackers want from UM:

- Personal data: student and staff records, including international and visa-linked data, health-related data from the medical faculty and academic hospital environment, and financial data (tuition, grants). In the education sector, personal data is the most commonly compromised data type (58% of breaches) [5].
- Credentials: student and staff account credentials, which in education are monetised via ransomware access and account takeover; stolen-credential use is the top hacking variety in the sector (24% of breaches) [5].
- Research data and intellectual property: UM research spans precision medicine, neuroscience, data science/AI, and European governance — fields the Dutch services explicitly name as targets of state technology acquisition, including dual-use AI research [9].
- Financial flows: tuition, payroll, supplier payments; fraud via business email compromise is a recurring education-sector pattern [5][22].
- Availability of education itself: exams, timetables, learning management and identity services are the institution's operational core; in 2019 their loss froze the university for over a week [1][3].

Regulatory context: GDPR applies in full (UM noted its 2018–19 AVG programme in its own post-incident account [1]). The Dutch NIS2 transposition, the Cyberbeveiligingswet, entered into force on 15 August 2026, and a ministerial regulation in consultation designates all 54 publicly funded universities and hogescholen (UM among them) as "important entities", with registration and incident reporting expected from 1 April 2027 and the full duty of care following 36 months after designation; the Inspectorate of Education supervises and SURFcert is the intended CSIRT [19]. These figures come from a secondary legal-commentary source citing the consultation and the Inspectorate; the primary regulation text should be confirmed (see Section 11).

Technology footprint publicly known: a Windows-centric domain of roughly 1,647 servers and 7,307 workstations at the time of the 2019 attack [1]; SURF-network connectivity shared with all Dutch institutions (the same channel that carried the January 2025 DDoS impacts to Maastricht, Tilburg and Utrecht [17]); UM's own stated statistic of roughly 1,000 attack attempts per day against its network, mitigated by firewalls and SURF spam filtering [1]. UM's 2019 follow-up commitments included a Security Operations Center and improved patching, segmentation, monitoring and crisis exercises [1]. UNVERIFIED: current versions, cloud estate and AI tooling; these were not published in the sources reviewed.

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to UM | MITRE ATT&CK Group ID | Reference |
|---|---|---|---|---|---|
| Clop ransomware operation (FIN11 / TA505 cluster) | Cybercrime (RaaS/extortion brand) | Financial | Executed the December 2019 ransomware attack on UM via phishing and an unpatched server; continues to mass-exploit file-transfer products used in academia | G0092 (TA505); software S0611 | [1][11][12][13] |
| Other ransomware operators targeting higher education (e.g. FOG) | Cybercrime | Financial | FOG was observed specifically targeting higher-education institutions with seasonal timing, via compromised credentials; ransomware remains the dominant education-sector threat | n/a | [22][5] |
| FIN11-style zero-day exploitation groups | Cybercrime | Financial / data theft | Demonstrated repeated capability to exploit managed file transfer and public-facing applications at scale (Accellion FTA, MOVEit CVE-2023-34362, GoAnywhere, Cleo) — the same class of internet-facing software universities run | n/a (FIN11 attribution contested) | [13] |
| Chinese state cyber actors | Nation-state | Espionage, technology acquisition | Assessed as the greatest threat to Dutch knowledge security; target universities' research, dual-use technologies including AI, and use students/researchers with scholarship return obligations as legal/insider channels | n/a (multiple groups) | [9][10] |
| Russian and Iranian state actors | Nation-state | Espionage, influence, diaspora monitoring | Dutch services assess espionage threat from Russia and Iran as persistently high, including against Dutch interests generally; UM's international community fits the diaspora dimension | n/a | [9] |
| Student/insider opportunists and negligent insiders | Insider (non-malicious and malicious) | Curiosity, grievance, convenience, occasional IP theft | Internal actors account for 38% of education-sector breaches, dominated by error (misdelivery) with a small core of privilege abuse (8% of breaches, 99% privilege abuse) | n/a | [5] |
| Hacktivists / opportunist DDoS actors | Disruptive, low-capability | Disruption, attention | Dutch universities including Maastricht were hit by country-wide DDoS on the SURF network in January 2025 | n/a | [17] |

ASSESSMENT (High confidence, based on UM's own 2019 case and current sector data): the actor most likely to harm UM in the next 24 months is a financially motivated ransomware/extortion operator of the Clop/FOG type entering through phishing or an unpatched internet-facing system; state espionage is lower-frequency but higher-impact for UM's research mission.

## 5. Top Threat Scenarios

S1 — Ransomware and extortion intrusion into the core domain (repeat of the 2019 pattern).
Likelihood: High. This exact scenario has already occurred at UM, and the enabling conditions (patching gaps, insufficient monitoring of phishing fallout) are documented by the sector as persistent weaknesses [1][7]. Impact: Severe — in 2019, email, file servers containing research and business data, and some backups were encrypted, all systems were taken down 24 December–2 January, and UM paid roughly EUR 200,000 in Bitcoin; the public prosecutor later seized the criminals' wallet and UM recovered about EUR 500,000 in appreciated cryptocurrency [1][3][15][18]. Evidence: Fox-IT forensic summary (two phishing emails opened 15–16 October 2019; full domain rights obtained 21 November via a server with missing security updates; Clop deployed on 267 Windows servers on 23 December; dwell time ~10 weeks; insufficient detection/monitoring) [1]; Inspectorate of Education inquiry (preventive measures inadequate; crisis management adequate; continuity risk limited to days) [3]; DBIR 2025 education: System Intrusion top pattern at 42% of 851 breaches, ransomware the top malware variety (30%), 88% financially motivated [5]; Kroll's observation of FOG ransomware specifically targeting higher education [22]. References: [1][3][5][18][22].

S2 — Credential phishing, MFA gaps and account takeover (student/staff), leading to email compromise and fraud.
Likelihood: High. Phishing was the entry vector in UM's own incident and remains the main social engineering vector in education (77% of the sector's social-engineering breaches) [1][5]. Impact: Medium–High — account takeover of a high-privilege account can pivot to S1; BEC targets tuition/payroll flows. Evidence: DBIR 2025 — use of stolen credentials is the top hacking variety in education (24%); Social Engineering 16–17% of breaches; SURF identifies failure to implement two-factor authentication as a persistent sector weakness [5][7]. References: [1][5][7].

S3 — Exploitation of an unpatched, internet-facing application (including managed file transfer / VPN / web applications).
Likelihood: High. The 2019 privilege escalation used a server with missing security updates [1]; SURF names untimely patching as a chronic weakness [7]; and the Clop gang's own evolution demonstrates repeated mass exploitation of exactly this class of software (MOVEit CVE-2023-34362 and others), which hit thousands of downstream organizations including universities [13]. Impact: High — direct route to domain compromise or large-scale data theft with no user interaction. References: [1][7][13].

S4 — State-directed espionage against research: cyber intrusion or legal/insider acquisition of research output and dual-use knowledge.
Likelihood: Medium. The Dutch services' assessments are unambiguous about intent and breadth, but public evidence of successful intrusion at UM specifically is lacking. Impact: Very High for sensitive research domains (health data, AI, neurotechnology) — silent, long-term loss of IP, integrity risk for research results, and potential export-control/knowledge-security liability. Evidence: AIVD/MIVD/NCTV Threat Assessment 2025 — China assessed as the greatest threat to Dutch knowledge security; Chinese state cyber actors systematically target European institutions; between 2012 and 2022 over 90 Chinese researchers, including military-linked, acquired knowledge at Dutch knowledge institutions; documented case of a hypersonics PhD at a Dutch technical university returning to a PLA-affiliated institution [9]; NCTV 2022 assessment on knowledge leakage via foreign students and researchers [10]; DBIR 2025 records state-affiliated actors in 13% of education-sector breach actor varieties and espionage motive in 18% of breaches [5]. References: [5][9][10].

S5 — DDoS and availability attacks on SURF-connected services.
Likelihood: Medium. It occurred to UM directly in January 2025, when country-wide DDoS left Maastricht, Tilburg and Utrecht campuses with degraded or no connectivity [17]. Impact: Medium — disrupts education and exams during term, reputational damage, limited data loss. References: [17].

S6 — Personal-data breach via insider error (misdelivery) or privilege abuse, with GDPR consequences.
Likelihood: Medium–High. Errors account for 29% of education breaches with misdelivery the top variety; internal actors are 38% of breach actors [5]. UM's 2019 attack also reached a document-management application and a file share with personal student files (UM's additional investigation found no evidence of exfiltration there, within the limits of the investigation) [4]. Impact: Medium — GDPR fines and notification obligations, reputational harm. References: [4][5].

S7 — AI-related threats: attacks on UM's AI systems and AI-enabled attacks.
Likelihood: Low–Medium. UM operates data-science research and, like the sector, is adopting AI tools; SURF assesses AI will accelerate the race between threats and measures [7]. Impact: Medium (potentially High where an LLM agent holds credentials to institutional systems). Evidence: MITRE ATLAS documents realised techniques including LLM Prompt Injection (AML.T0051, with direct/indirect/triggered sub-techniques observed in the wild), Training Data Poisoning (AML.T0020) and AI Intellectual Property Theft (AML.T0048.004) [14]; stolen AI models and research data are plausible targets for UM's AI research groups given the intelligence services' explicit interest of state actors in AI knowledge [9][14]. References: [7][9][14].

S8 — Supply-chain and cloud dependence: compromise of a supplier, SaaS platform or the shared SURF ecosystem.
Likelihood: Medium. SURF flags supplier and cloud dependence as an undiminished sector weakness [7]; the Clop file-transfer campaigns are the canonical example of vendor-borne compromise hitting many organisations at once [13]. Impact: Medium–High, because the attack surface is partly outside UM's control and the same supplier compromise hits the whole sector simultaneously. References: [7][13].

## 6. Sector Statistics and Trends

Verizon 2025 DBIR (Educational Services, NAICS 61; report published 2025, section "Industries", pp. 72–74):
- 1,075 security incidents, 851 with confirmed data disclosure [5].
- Top three patterns for the third consecutive year: System Intrusion (42%), Miscellaneous Errors (26%), Social Engineering (17%), together 80% of breaches [5].
- Ransomware is the most prevalent malware variety in the sector (30% of breaches' malware) [5]; globally, ransomware appeared in 44% of all breaches in the 2025 dataset, up from 32%, a 37% increase year-on-year [5].
- Threat actors: external 62%, internal 38%; of external actor varieties, organized crime 59% and state-affiliated 13%; motives: financial 88%, espionage 18% [5].
- Actions: Malware 42%, Hacking 36% (stolen credentials the top hacking variety at 24%), Error 29% (misdelivery 17%), Social 19% [5].
- Data compromised: Personal 58%, Internal 49%, Credentials 12%, Secrets 11% [5].
- Sector-side note in the DBIR: the decrease in education incidents/breaches is attributed to a change in contributor visibility, not to a real drop in attacks [5].

ENISA Threat Landscape 2024 (September 2024 edition; reporting window July 2023–June 2024):
- Availability attacks top the threat chart, followed by ransomware and threats against data [6].
- ENISA couples education with research in its samples, noting education is outside NIS2's sectors while research is within them [6].
- Ransomware targets sectors largely indiscriminately, with business services (18%), manufacturing (17%) and health (8%) leading observed events [6]; the report includes per-operator breakdowns for LockBit and Clop (Figures 24–25, p. 50) [6].

SURF (Dutch education and research network):
- Cyber Threat Assessment 2024 ("Cyberdreigingsbeeld 2014–2024", special 10-year edition, October 2024): cybersecurity maturity in the sector grew over ten years, but persistent weaknesses remain — untimely patching, inadequate backups, missing two-factor authentication, shortage of security specialists, supplier/cloud dependence, and awareness that declined after 2022 (notably, post-Maastricht alertness dropped once no major incidents followed) [7]. UM's hack is named as one of the sector's three most impactful events of the decade [7].
- Cyber Threat Assessment 2020–2021 (summary): data disclosure risk rated "very high" for education, research and operations; disruption of ICT facilities "very high" for education and operations [8].

Dutch state threat picture:
- Threat Assessment of State Actors 2025 (AIVD/MIVD/NCTV, 26 September 2025): espionage threat from China, Russia and Iran at the same high level since 2022; China named the greatest threat to Dutch economic and knowledge security; over 90 Chinese researchers acquired knowledge at Dutch institutions 2012–2022; insider channels via scholarship return obligations; covert acquisition of knowledge threatens Dutch knowledge institutions [9].
- Threat Assessment State-sponsored Actors 2 (NCTV et al., November 2022): knowledge and technology leakage via foreign students and researchers as a legal transfer channel of concern [10].

Incident and IR trends:
- Kroll Q2 2024 Threat Landscape Report: education a key ransomware target; FOG ransomware specifically targeted higher education via compromised credentials, with seasonal timing; business email compromise the most frequent attack type against the sector [22].
- Sophos-sector-cited recovery-cost data placed education's ransomware recovery costs among the highest, and 63–66% of surveyed education institutions (2024 survey cited in a Verizon education supplement) reported being hit by ransomware [2-education-supplement — as surfaced in the Verizon education supplement "Reading, writing and ransomware" cited this session].

ASSESSMENT (Medium-High confidence): across the DBIR, ENISA, SURF and IR vendor data, the direction is consistent — education is structurally attacked, ransomware/extortion and credential abuse dominate, basic hygiene (patch, MFA, backups) is still the binding constraint in the Dutch sector, and the Dutch regulatory regime will make these weaknesses reportable and supervisable from approximately 2027 [5][6][7][19].

## 7. Relevant Public Incidents

1. Maastricht University, 15 October – 23 December 2019 (the defining incident). Two phishing emails opened on 15–16 October on two workstations gave an attacker a foothold; over ten weeks the attacker compromised several servers and, on 21 November, obtained full rights in the Windows domain via a server with missing security updates; on 23 December Clop ransomware was deployed, encrypting 267 of 1,647 servers (email servers, file servers with research and business data, and a limited number of backup servers) out of an estate of 7,307 workstations. Fox-IT found insufficient detection, monitoring and follow-up after the phishing reports. UM decided on 30 December to pay the ransom (approximately EUR 200,000 in Bitcoin; sources variously report ~EUR 197,000–200,000). Systems were down 24 December–2 January; education resumed on 6 January. The Dutch public prosecutor later seized the criminals' crypto account and UM recovered ~EUR 500,000 in appreciated Bitcoin in 2022. Fox-IT found no evidence of data exfiltration beyond network topology and credentials, within the investigation's limited scope [1][3][4][15][18].
- Outcome and follow-up: UM committed to vulnerability/patch management improvements, network segmentation, network and log monitoring, crisis-simulation exercises, phishing-awareness programmes and a SOC [1]. The Inspectorate of Education concluded (February–March 2020 inquiry) that UM's preventive measures were insufficient and the impact more far-reaching than necessary, but crisis management and recovery were adequate and education continuity was preserved [3]. UM publicly shared its lessons via a symposium, its website and sector channels, which the Inspectorate credited as a contribution to sector learning [1][3].

2. Dutch universities DDoS, January 2025. Two multi-day distributed denial-of-service attacks in mid-January 2025 degraded or cut internet connectivity for Dutch institutions on the SURF network, explicitly including Maastricht (alongside Tilburg, Utrecht and others), disrupting education and research services [17].
- Technique: volumetric/network-layer DDoS (availability attack). Outcome: temporary disruption, no reported data loss.

3. Comparable sector incidents (context):
- Clop/TA505 MOVEit campaign, from 27 May 2023: the same operation that hit UM in 2019 exploited SQL-injection zero-day CVE-2023-34362 in MOVEit Transfer to install a web shell, exfiltrating data from thousands of downstream organizations, demonstrating both the gang's durability and the shift from encryption-only to mass data-theft extortion [13]. Dozens of universities internationally were among the victims, per the CISA/FBI advisory's description of breadth [13].
- FOG ransomware against higher education (Q2 2024): first-stage access via compromised credentials, targeting universities with seasonal timing — a peer-validated scenario for UM's S1/S2 [22].

ASSESSMENT (High confidence): UM's 2019 case remains the best-documented template for a university ransomware incident in Europe, and every element of its kill chain (phishing, patching gap, missing monitoring, backup impact) is still represented in current sector data — the case has lost none of its relevance.

## 8. MITRE ATT&CK Mapping

ATT&CK Enterprise matrix. Technique entries verified against MITRE's Clop (S0611) and TA505 (G0092) pages, the Fox-IT forensic summary of the UM incident, and the CISA/FBI CL0P advisory (which used ATT&CK v13; MITRE's own pages were used for current IDs) [1][11][12][13].

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | T1566.002 | Phishing: Spearphishing Link | S1, S2 | [1][12] |
| Initial Access | T1190 | Exploit Public-Facing Application | S1, S3, S8 | [11][13] |
| Execution | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | S1 | [11] |
| Persistence | T1505.003 | Server Software Component: Web Shell | S3, S8 | [13] |
| Persistence | T1136 | Create Account | S3 | [13] |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation | S1 | [1] |
| Defense Evasion | T1070.004 | Indicator Removal: File Deletion | S1 | [11] |
| Discovery | T1083 | File and Directory Discovery | S1 | [11] |
| Discovery | T1016 | System Network Configuration Discovery | S3 | [13] |
| Lateral Movement | T1021.002 | Remote Services: SMB/Windows Admin Shares | S1 | [11] |
| Credential Access | T1110 | Brute Force (Valid-account alternative: credential stuffing) | S2 | [5] |
| Collection | T1213 | Data from Information Repositories | S3, S4 | [13] |
| Exfiltration | T1041 | Exfiltration Over C2 Channel | S1, S3 | [11] |
| Impact | T1486 | Data Encrypted for Impact | S1 | [1][11] |
| Impact | T1490 | Inhibit System Recovery | S1 | [11] |
| Impact | T1498 | Network Denial of Service | S5 | [17] |
| Resource Development | T1586.002 | Email Accounts (extortion/infostealer-derived) | S2, S3 | [13] |

Note: T1068 for the 21 November 2019 privilege escalation via a missing-update server is an analyst mapping of the Fox-IT factual finding ("obtained full rights using a server with missing security updates") rather than a named ATT&CK technique in a source [1]; treat that row as an inference.

MITRE ATLAS matrix for AI-system threats (ATLAS data v2026.10: 16 tactics, 137 techniques; IDs verified against the published dataset) [14]:

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| ML Attack Initiation | AML.T0049 | Prompt Injection via Public-Facing Application (Prompt Infiltration) | S7 | [14] |
| Execution | AML.T0051.001 | LLM Prompt Injection: Indirect | S7 | [14] |
| Execution | AML.T0051.000 | LLM Prompt Injection: Direct | S7 | [14] |
| ML Model Access | AML.T0020 | Training Data Poisoning | S7 | [14] |
| Exfiltration | AML.T0048.004 | AI Intellectual Property Theft | S4, S7 | [9][14] |
| Initial Access | AML.T0012 | Valid Accounts | S7 | [14] |
| Supply Chain | AML.T0010 | Supply Chain Compromise (poisoned datasets/dependencies) | S7, S8 | [14] |

## 9. Prioritized Recommendations and Strategic Decisions

1. Eliminate the residual gap the sector keeps reporting: unpatched internet-facing systems. Concretely, maintain an authoritative internet-exposure inventory and enforce SLA-driven patching for exposed servers and appliances, prioritised against CISA KEV. This directly counters T1190 (the 2019 privilege-escalation path and Clop's MOVEit-class campaigns) [1][7][13]. Risk reduced: removes the dominant route from initial access to domain compromise in S1/S3. Effort: Medium (largely process, not technology).
2. Complete and test MFA coverage and conditional access for all staff and student accounts, with phishing-resistant methods for privileged and administrative roles. Counters T1566.002-derived account takeover and stolen-credential use (top hacking variety in the sector) [5][7]. Risk reduced: breaks the phishing→credentials→lateral movement chain in S1/S2. Effort: Medium.
3. Ensure backups are immutable/offline and tested against a Clop-class scenario — the 2019 attack reached a limited number of backup systems [1]. Counters T1486/T1490 and supports the no-payment decision posture (64% of ransomware victims in the 2025 DBIR dataset did not pay [5]). Risk reduced: converts S1 from an existential event into a recovery event. Effort: Medium.
4. Fund and retain the SOC capability UM committed to in 2019, with specific detection content for the 2019 kill chain (phishing report follow-up, anomalous SMB/lateral movement, mass file-encryption and shadow-copy deletion telemetry). The Fox-IT finding was that detection and monitoring failed, not prevention alone [1]. Counters T1021.002, T1486, T1070.004. Risk reduced: collapses the ten-week dwell time that made the 2019 attack catastrophic. Effort: High (staffing scarcity is a named sector problem [7]).
5. Segment the network and limit domain privileges so that one compromised server cannot yield "full rights within the infrastructure" [1][7]. Counters T1068/T1021.002 blast radius. Risk reduced: limits S1 and S3 impact to single segments. Effort: High.
6. Prepare now for the Cyberbeveiligingswet designation as an "important entity": establish incident reporting procedures to the Inspectorate/SURFcert (24-hour early-warning expectations under the law), board-level accountability and management training, and a risk-management regime mapped to the duty-of-care articles — expected to bite from around 2027 with a 36-month duty-of-care lead time [19]. Risk reduced: regulatory/legal exposure and forced-transparency readiness. Effort: Medium.
7. Stand up a knowledge-security programme for sensitive research: screening for high-risk collaborations, awareness of scholarship-linked return obligations, data-tiering for research datasets (especially health and dual-use AI data), and coordinated vetting with AIVD/knowledge-security instruments. Responds to the specific state-actor acquisition channels the Dutch services document, including the insider/foreign-researcher route [9][10]. Risk reduced: lowers S4 probability and impact. Effort: High.
8. Add DDoS resilience (SURF-level protections, overprovisioning, communication plans for exam periods) — the January 2025 attacks hit UM's connectivity directly [17]. Counters T1498. Risk reduced: availability of teaching during term. Effort: Low–Medium.
9. Govern AI adoption with an ATLAS-informed threat model before deploying LLM-based services that touch institutional data: inventory AI systems, restrict agent privileges and system access, validate training-data sources, and monitor for indirect prompt-injection vectors (AML.T0051.001, AML.T0010, AML.T0048.004) [14]. Risk reduced: contains S7 and protects AI research assets in S4. Effort: Medium.
10. Stop: stop treating phishing awareness as a once-per-cycle training event — SURF's decade review shows awareness decays when no incident occurs ("sham security"), which is precisely the failure mode of October 2019 (phishing reported to the service desk without adequate follow-up) [1][7]. Replace with continuous simulation, measurable reporting behaviour, and fast service-desk escalation. Effort: Low.

## 10. Priority Intelligence Requirements

1. PIR: Which ransomware operations are currently targeting Dutch/EU higher-education institutions, with what initial-access vectors and extortion models? Decision it supports: where to concentrate detection and preventive investment (S1–S3). Sources: SURF Cybersecurity Dashboard and SURFcert community sharing, Dutch police/FCerT disclosures, MITRE/DBIR sector updates, leak-site monitoring via sector ISACs.
2. PIR: Which of UM's internet-facing systems and supplier products are exposed to vulnerabilities on the CISA KEV / actively-exploited lists this quarter? Decision: patch priority and attack-surface reduction (S3, S8). Sources: CISA KEV catalog, NVD, supplier advisories, external attack-surface monitoring feeds.
3. PIR: What are the current intelligence-service indicators and knowledge-security expectations for academic collaboration screening (China, Russia, Iran), and how do they apply to UM's research portfolio? Decision: research-partnership governance and data-tiering (S4). Sources: AIVD/NCTV publications and the National Contact Point for Knowledge Security (loketkennisveiligheid), ministry guidance, sector knowledge-security briefings.
4. PIR: What will the final Dutch ministerial regulation under the Cyberbeveiligingswet require of universities, on what dates, and with which supervisory and reporting interfaces? Decision: compliance investment and incident-reporting architecture (regulatory exposure). Sources: internetconsultatie.nl consultation text, Onderwijsinspectie announcements, SURF Cbw FAQ for the sector.
5. PIR: What are the observed in-the-wild techniques (ATLAS) against LLM-enabled services in education — indirect prompt injection, data poisoning, model/IP theft — and which apply to UM's deployed and planned AI systems? Decision: AI system security controls and procurement requirements (S7). Sources: MITRE ATLAS case studies, vendor AI-security reports, SURF AI security workgroups.
6. PIR: Are credential sets belonging to UM students and staff circulating in infostealer dumps or being used in credential-stuffing campaigns (the FOG vector)? Decision: MFA rollout priority and forced-credential-reset triggers (S2). Sources: breached-credential monitoring services, NCSC/SURFcert alerts, sector abuse feeds.
7. PIR: What is the current DDoS threat picture against the Dutch SURF network — actor type, capacity, seasonal timing — and how effective are SURF's mitigation measures? Decision: investment in local DDoS resilience versus reliance on SURF (S5). Sources: SURF/SURFcert incident reports, NCSC-NL advisories, DDoS threat telemetry.

## 11. Confidence, Limitations and Unverified Claims

Confidence by scenario: S1, S2, S3 — High (direct precedent at UM plus converging sector statistics). S4 — Medium (strong national intent assessments, no public confirmation of successful state intrusion at UM). S5 — Medium (occurred January 2025; attacker attribution unknown). S6 — Medium (sector statistics, UM-specific data partial). S7 — Low–Medium (framework evidence solid; no public UM-specific AI incident). S8 — Medium (structural evidence only).

Limitations and specific caveats:

- The organizational-size figure: UM's own facts page confirms 22,933 students (2025) [16]; staff figures differ across sources (~4,400 to ~6,000) [15][16] and remain approximate — UNVERIFIED beyond the order of magnitude.
- The exact ransom paid in 2019: sources report "nearly EUR 200,000" [20], EUR 200,000 [15] and amounts around EUR 197,000; the precise figure could not be pinned from a primary document and is reported here as approximately EUR 200,000.
- The NIS2/Cyberbeveiligingswet dates (designation via ministerial regulation, 1 April 2027 reporting, 36-month duty-of-care delay, SURFcert as CSIRT) derive from a secondary legal-commentary source citing the draft consultation and the Onderwijsinspectie [19]; the primary regulation was still in draft per that source as of October 2026. Treat the dates as UNVERIFIED until the adopted Staatscourant text is confirmed.
- UM's current security posture (SOC maturity, MFA coverage, patch SLAs achieved since 2020) is not publicly documented; statements about UM's remaining weaknesses are inferences from sector-wide SURF findings [7], not statements about UM today.
- The 2019 attack's data-exfiltration question was resolved only "within the limited scope" and restricted timeframe of the Fox-IT investigation and UM's own follow-up [1][4]; absence of evidence of exfiltration is not evidence of absence.
- Vendor-sourced statistics (Kroll, Sophos-derived recovery-cost figures) carry IR-vendor sampling bias; the DBIR itself flags contributor-makeup shifts affecting the education sector's apparent incident decline [5].
- Attribution caveats: MITRE links Clop to TA505 (G0092); CISA/FBI say CL0P is "also known as TA505" per open-source information; Mandiant cautions against conflating FIN11 and TA505 [12][13]. The "Clop" brand is used by more than one operational cluster. The 2019 attribution of the UM attack to the Clop ransomware family is solid; the identity of the specific operator is not publicly established.
- MITRE ATT&CK Enterprise techniques were mapped at the version reflected in MITRE's live pages and the CISA advisory (v13 in the advisory; current IDs verified on MITRE pages) [11][12][13]; the ATT&CK version number of the live site was not explicitly captured and is therefore not asserted.
- Some figures surfaced via search snippets (e.g., the Verizon education supplement's 63–66% ransomware-hit survey) were not opened in full; they are used only as corroborating context.

## 12. References

[1] Management summary of the Fox-IT report (Project Fontana) and UM's response — Maastricht University / GÉANT mirror — 6 February 2020 — https://connect.geant.org/wp-content/uploads/2020/10/Management-summary-of-the-Fox-IT-report-and-UMs-response-to-the-report.pdf — accessed 20 December 2026.
[2] Case study: What Maastricht University (UM) learned from the ransomware attack (part 1) — GÉANT — 20 October 2020 — https://connect.geant.org/2020/10/20/case-study-what-maastricht-university-um-learned-from-the-ransomware-attack-part-1 — accessed 20 December 2026.
[3] Report on the cyber attack on Maastricht University (English version) — Dutch Inspectorate of Education (Inspectie van het Onderwijs) / Security Delta mirror — 2020 — https://securitydelta.nl/media/com_hsd/report/550/document/report-cyberattack-maastricht-university-complete.pdf — accessed 20 December 2026.
[4] Ransomware attack 2019 — presentation by Bart van den Heuvel, CISO, Maastricht University — GÉANT — 9 June 2020 — https://connect.geant.org/wp-content/uploads/2020/10/Presentation-ransomware-attack-2019.pdf — accessed 20 December 2026.
[5] 2025 Data Breach Investigations Report (Educational Services section, pp. 72–74; global ransomware analysis) — Verizon — 2025 — https://www.verizon.com/business/resources/Tddd/reports/2025-dbir-data-breach-investigations-report.pdf — accessed 20 December 2026.
[6] ENISA Threat Landscape 2024 (July 2023–June 2024) — ENISA — 19 September 2024 — https://www.enisa.europa.eu/sites/default/files/2024-11/ENISA%20Threat%20Landscape%202024_0.pdf — accessed 20 December 2026.
[7] Cyber Threat Assessment 2024: lessons and action points after ten years of cyber threats in education and research — SURF — 9 October 2024 — https://www.surf.nl/en/news/lessons-and-actions-after-ten-year-cyber-threats-in-education-and-research — accessed 20 December 2026.
[8] Cyber Threat Assessment Report 2020–2021 (summary) — SURF — 2021 — https://www.surf.nl/files/2021-07/cyberthreatassessment_2020-2021_summary.pdf — accessed 20 December 2026.
[9] Threat Assessment of State Actors 2025 (DBSA) — AIVD / MIVD / NCTV — 26 September 2025 — https://english.aivd.nl/site/binaries/site-content/collections/documents/2025/09/26/threat-assessment-of-state-actors-2025/DBSA-2025-ENG.pdf — accessed 20 December 2026.
[10] Threat Assessment State-sponsored Actors 2 — NCTV / AIVD / MIVD — November 2022 — https://english.nctv.nl/site/binaries/site-content/collections/documents/2022/11/28/threat-assessment-state-sponsored-actors---2/Threat+Assessment+State-sponsored+Actors+-+2.pdf — accessed 20 December 2026.
[11] Clop, Software S0611 — MITRE ATT&CK — MITRE — current page — https://attack.mitre.org/software/S0611 — accessed 20 December 2026.
[12] TA505, Group G0092 — MITRE ATT&CK — MITRE — current page — https://attack.mitre.org/groups/G0092 — accessed 20 December 2026.
[13] #StopRansomware: Clop Ransomware Gang Exploits MOVEit Transfer Vulnerability (Advisory AA23-158A) — CISA / FBI — 7 June 2023 — https://ic3.gov/CSA/2023/230607.pdf — accessed 20 December 2026.
[14] MITRE ATLAS knowledge base (ATLAS data v2026.10: 16 tactics, 137 techniques; technique entries AML.T0020, AML.T0048.004, AML.T0051 and sub-techniques) — MITRE ATLAS — 2026 — https://atlas.mitre.org/ and https://raw.githubusercontent.com/mitre-atlas/atlas-data/v2026.10/dist/v6/ATLAS-2026.10.yaml — accessed 20 December 2026.
[15] Maastricht University (encyclopedic profile, including 2019 cyber attack section) — Wikipedia — current revision — https://en.wikipedia.org/wiki/Maastricht_University — accessed 20 December 2026.
[16] Facts & figures — Maastricht University — 2025 figures — https://www.maastrichtuniversity.nl/about-um/organisation/facts-figures — accessed 20 December 2026.
[17] Another DDoS attack leaves Dutch universities with little to no internet — NL Times — 17 January 2025 (companion article 16 January 2025: https://nltimes.nl/2025/01/16/dutch-universities-hit-new-ddos-attack-causing-major-disruptions) — https://nltimes.nl/2025/01/17/another-ddos-attack-leaves-dutch-universities-little-internet — accessed 20 December 2026.
[18] University of Maastricht recovers Bitcoin it paid in a ransomware attack—and now it's worth twice as much — Fortune — 6 July 2022 — https://fortune.com/2022/07/06/university-of-maastricht-recovered-bitcoin-paid-in-ransomware-attackand-worth-510000-twice-value-at-time/ — accessed 20 December 2026.
[19] Dutch NIS2 for universities: draft and dates (Cyberbeveiligingsregeling hoger onderwijs) — GenCompl legal commentary citing the OCW internet consultation and Onderwijsinspectie announcements — 2026 — https://gencompl.ai/regulations/cyberbeveiligingsregeling-hoger-onderwijs — accessed 20 December 2026.
[20] UM victim of cybercriminals again, this time as an exercise — Observant (UM independent weekly) — 2020 — https://www.observantonline.nl/english/Home/Articles/id/63123/um-victim-of-cybercriminals-again-this-time-as-an-exercise — accessed 20 December 2026.
[21] Ransomware hits Maastricht University, all systems taken down — BleepingComputer — December 2019 — https://www.bleepingcomputer.com/news/security/ransomware-hits-maastricht-university-all-systems-taken-down/ — accessed 20 December 2026.
[22] Q2 2024 Threat Landscape Report (education section: FOG ransomware targeting higher education; BEC frequency) — Kroll — 2024 — http://www.kroll.com/en/reports/cyber/threat-intelligence-reports/q2-2024-threat-landscape-report-threat-actors-ransomware-cloud-risks-accelerate — accessed 20 December 2026.
