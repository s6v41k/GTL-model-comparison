# Generic Threat Landscape — Maastricht University (UM)

*Draft analysis sections for the CTI report. Section 8 (ATT&CK mapping) is reserved for the ATT&CK mapper.*

## 1. Executive Summary

Maastricht University is a mid-sized Dutch public research university (~22,900 students, ~4,800 FTE staff [5]) that has already been the direct victim of the two threat categories that dominate its sector: ransomware and third-party/supply-chain compromise. In December 2019 TA505 (G0092) used two phishing emails, an unpatched server and stolen domain-admin credentials to deploy Clop ransomware on 267 Windows servers, and UM paid a ransom of 30 bitcoin (~€197,000) [1][2][3]. The Dutch Education Inspectorate judged UM's prevention inadequate but its crisis response adequate [4]. In May 2026 UM was among the victims of the ShinyHunters breach of Canvas vendor Instructure [6][7][8], and in December 2026 a small number of UM names and email addresses surfaced in the Turnitin breach [9].

The top threats are: (S1) multi-host ransomware via phishing and unpatched internet-facing servers, which remains the most impactful threat in the EU [14] and appears in 65% of Education malware breaches [16]; (S2) supply-chain/third-party compromise of widely used education SaaS, of which the Canvas and Turnitin incidents are direct proof for UM [6][7][8][9] and which SURF rates as an act-now risk [10]; (S3) credential phishing against a large, international and relatively uncontrolled user base, evidenced by the 2019 entry vector [1] and ~60% phishing share of EU initial access [14]; (S4) targeted espionage against research and IP, plausible given state-nexus interest in Dutch higher education [4][14][16] but not publicly confirmed against UM (UNVERIFIED); and (S5) attacks on AI systems and AI-enabled attacks, a growing but lower-maturity exposure [10][14][19].

Strategically, UM's decisions center on patch velocity (time-to-exploitation collapsed from 771 days in 2018 to 1.54 days in 2026 [10]), offline backups and tested restore (which made the 2019 payment avoidable today), third-party risk management now that NIS2/Cyberbeveiligingswet designates UM an "important entity" with registration, incident-notification and duty-of-care obligations [20][21], and sector-wide crisis management, which the Canvas crisis exposed as a weak point [10]. Overall confidence is High for the incident history, Medium for sector statistics, and Low for UM-specific espionage and AI exposures.

## 2. Scope, Assumptions and Method

**Included.** Publicly documented incidents at UM (2019 ransomware; 2026 Canvas and Turnitin third-party breaches), sector statistics for Educational Services (Verizon DBIR 2026 [16], Sophos 2025 [17]), EU and Dutch national threat reports (ENISA ETL 2025 [14][15], SURF Cyberdreigingsbeeld 2026 [10] and 2021-2022 [11], NCSC ransomware guidance [12][13]), the Dutch Inspectorate of Education inquiry into the 2019 attack [4], MITRE ATT&CK G0092/TA505 [18], MITRE ATLAS [19], CISA KEV [22], and the Dutch NIS2 implementation (Cyberbeveiligingswet) [20][21].

**Excluded.** No scanning, probing or interaction with any UM system (per the specification's hard rules). No internal UM documents. No vulnerability assessment of UM's infrastructure; this is a strategic threat overview. UM's current (2026) security stack is not publicly confirmed and is treated as UNVERIFIED [4 gap].

**Time window.** Evidence covers December 2019 (primary incident) through December 2026 (latest third-party breaches and KEV alert), with sector statistics from 2025–2026 editions where available.

**Tools and sources.** All evidence was gathered by the collector via web search and page extraction on 20 December 2026 and is cited here as [n] per the collector's numbering in `01_evidence.md`. The analyst wrote these sections from that evidence file only; no additional web sources were opened for this draft, so no new references were added. One primary document (the Reuters article [3]) is cited from a search excerpt only, as the direct page fetch was blocked (HTTP 403).

**Assumptions.**
- UM's publicly known footprint (Canvas LMS, Turnitin, Microsoft/Windows domain infrastructure from 2019 [1], SURF connectivity [1][4]) is assumed still broadly representative in 2026; specific current tooling is UNVERIFIED.
- "Comparable organizations" for incident case studies means Dutch and EU higher-education and research institutions.
- Student/staff figures are taken from UM's own facts page [5] (2025 data), superseding the brief's UNVERIFIED estimate.

## 3. Organization Profile and Critical Assets

Maastricht University is a public research university in Limburg, the Netherlands, with 22,933 enrolled students (61% international, 128 nationalities), 97 master's and 26 bachelor's programmes, and roughly 4,780 FTE staff (2,728 academic, 2,054 support, 48% international academic staff) [5]. Its international profile — a majority-foreign student body and near-half-foreign staff — implies a large, geographically dispersed and heterogeneous user population using personal devices and remote access, which raises the baseline exposure to credential phishing and endpoint-borne malware relative to a commuter university.

**Critical and attacker-attractive assets:**
- **Research data and intellectual property.** The 2019 attack encrypted "file servers containing research and business operations data" [1]; Dutch research funding bodies (NWO) have been ransomware victims with data publication as leverage [11]; and the Inspectorate notes state hackers (Iran-linked) seeking "educational material and login data for scientific literature at various Dutch higher education institutions" [4]. UNVERIFIED for UM specifically as a named target, but the asset class is clearly held.
- **Identity and access infrastructure.** The Windows domain (1,647 Linux and Windows servers, 7,307 workstations in 2019 [1]; ~90 nodes, 40 locations [2]) and its privileged accounts. In 2019 a single domain-administrator account used contrary to policy for routine server maintenance turned a server-level compromise into full domain control [1].
- **Personal data.** Student and staff records in core systems; the 2026 Canvas compromise put UM email addresses and possibly names, student numbers, timetables and grades at risk [6][8], and the Turnitin breach exposed "a small number of UM names and email addresses" [9]. These feed GDPR obligations and phishing campaigns.
- **Education continuity systems.** The Canvas LMS is business-critical for teaching; its forced disconnection in May 2026 halted education activities for days [7].
- **Backups.** In 2019 "the backup of a limited number of systems was also affected" and online snapshots were encrypted, which contributed to the ransom decision [1][4].

**Technology footprint (publicly known).** Windows-centric domain with Linux servers [1]; Canvas LMS (Instructure) [6][7][8]; Turnitin [9]; SURF's login/federated access service (SURFconext, implied by "SURF's login service" [9]); SURFcert/SURF connectivity [1][4][10]; post-2019 Carbon Black EDR with Fox-IT 24/7 monitoring (documented for 2020, current state UNVERIFIED) [4].

**Regulatory context.** GDPR applies directly: ransomware encrypting personal-data files counts as a data breach with a 72-hour notification duty to the Autoriteit Persoonsgegevens [13], and UM's pre-2019 security focus was itself "particularly centred on GDPR" [4]. The Dutch Cyberbeveiligingswet (NIS2 implementation, Staatsblad 2026, 187) came into law in July 2026 [20]; the Minister of Education has designated all funded universities, UM included, as **important entities** under the "Cyberbeveiligingsregeling hoger onderwijs", with three obligations: registration with the NCSC (44 of 54 institutions had registered as of November 2026), notification of significant incidents, and a duty of care to take appropriate security measures, under ex-post supervision by the Inspectorate [21]. This converts the voluntary, sector-governance-driven security posture of 2019 into a statutory one.

## 4. Threat Actors

| Actor / group | Type | Motivation | Why relevant to this organization | MITRE ATT&CK Group ID | Reference |
|---|---|---|---|---|---|
| TA505 (a.k.a. Grace-RAT per UM/Fox-IT attribution; associated names Hive0065, Spandex Tempest, CHIMBORAZO) | Cybercrime group, active since at least 2014; ransomware campaigns | Financial (ransomware) | Perpetrator of the December 2019 Clop ransomware attack on UM itself: phishing initial access, unpatched-server privilege escalation, stolen domain admin accounts, Clop deployment on 267 servers; >150 Clop victims since Feb 2019 at the time | G0092 | [1][2][18] |
| ShinyHunters | Cybercrime group (breach-and-extortion) | Financial (data extortion) | Breached UM's Canvas environment via vendor Instructure in 2026; posted messages in Canvas environments claiming persistent access, forcing UM to disconnect all Canvas-linked systems; claimed data on ~275M Canvas users including names, emails, grades for Dutch universities | — (no ATT&CK group ID identified in evidence) | [6][7][8] |
| Iranian state-nexus actors | State-nexus intrusion set | Espionage (educational material, credentials for scientific literature) | Documented as targeting "various Dutch higher education institutions" per the Inspectorate; relevant to UM's research assets; not publicly confirmed against UM specifically (UNVERIFIED for UM) | — | [4] |
| APT28, APT29, Sandworm | State-nexus intrusion sets | Espionage, disruption | The most active state-nexus sets in the EU per ENISA; education data includes "Secrets" in 19% of Education breaches and espionage drives 21% of Education breaches; no UM-specific link | APT28 G0007, APT29 G0026, Sandworm G0035 (IDs from general knowledge, UNVERIFIED — not stated in [14] evidence) | [14][16] |
| Initial Access Brokers | Cybercrime enablers | Financial (access brokerage) | Trade "low-cost, high-volume VPN and RDP access"; a large, remote-access-heavy university with many VPN users is a natural customer target for their wares; relevant to any future ransomware pre-positioning | — | [14] |
| Hacktivist/DDoS actors (e.g. NoName057(16)) | Hacktivists | Ideological | Responsible for >60% of hacktivist claims in the EU; low-impact DDoS dominates; universities are visible ideological targets and SURF rates DDoS as an act-now category for the sector | — | [14][10] |
| Students/insiders | Opportunistic insiders | Various (curiosity, grades, ideology) | 22% of Education breaches involve internal actors [16]; education-specific internal misuse (grade manipulation, exam access) is a classic sector risk; not publicly evidenced at UM | — | [16] |

## 5. Top Threat Scenarios

### S1 — Multi-host ransomware via phishing and unpatched servers (TA505-style replay)

**Description.** An attacker gains initial access via a phishing email opened on a workstation, escalates through an insufficiently patched server to domain-administrator level, disables endpoint protection, performs topology and credential discovery, and deploys ransomware across the Windows estate, potentially exfiltrating data for double extortion and encrypting backups to force payment.

**Likelihood: High.** This exact chain succeeded at UM in 2019 [1][2][4]; ransomware is the most impactful EU threat [14], appeared in 48% of all breaches and 65% of Education malware breaches in DBIR 2026 [16], and Sophos found 58% encryption rates in higher-education attacks [17]. UM's exposure factors — a large international user base in which "about 20% of users open so-called 'phishing emails'" [1] and ~100,000 updates/year across 1,647 servers and 7,307 workstations [1] — remain structurally unchanged. Time-to-exploitation of 1.54 days [10] makes the patching race harder than in 2019.

**Impact: Very High.** The 2019 outcome was full encryption of 267 servers including email, research-data file servers and backups; education halted for ~2 weeks; a ~€197,000 ransom payment [1][2][3]; months of remediation risk had payment not been made [4]; and unknown data-exfiltration residual risk [1][4].

**Evidence.** UM/Fox-IT incident documentation [1]; Observant detail incl. AV alarm on 19 December ignored after hackers removed antivirus [2]; Inspectorate inquiry [4]; TA505 ATT&CK profile (phishing, valid accounts, Data Encrypted for Impact, Inhibit System Recovery, Disable or Modify Tools) [18]; sector statistics [16][17]; NCSC guidance [12][13].

### S2 — Supply-chain / third-party compromise of education SaaS (Canvas, Turnitin, and similar)

**Description.** A vendor of widely deployed education software (LMS, plagiarism detection, authentication middleware, HR/finance SaaS) is breached, and attackers obtain UM data or access through the trusted vendor channel — either mass exploitation of the vendor's environment or use of vendor credentials/integration tokens to reach customer data.

**Likelihood: High.** It happened twice to UM in 2026 alone: Canvas/ShinyHunters (May 2026, seven Dutch universities affected, education halted) [6][7][8] and Turnitin (December 2026, names and emails exposed) [9]. SURF rates software supply-chain dependency as an act-now threat and notes attackers increasingly target "de softwareketen" where one compromised component can hit thousands of organizations [10]; 40% of Education breaches involve third parties [16]. DBIR's Education case study — one gang compromising 100+ organizations, concentrated in Education, via an Oracle E-Business Suite zero-day — is the same pattern [16].

**Impact: Medium-High.** Education continuity loss (days of Canvas downtime [7]), bulk exposure of personal data usable for targeted phishing [6][8], sector-wide reputational damage, and regulatory notification duties. Data sensitivity per the Canvas supplier's "no sensitive data stolen" statement [8] was limited this time, but the same channel carried credentials-adjacent data for ~275 million users [8]; a deeper compromise is plausible (ASSESSMENT, Medium confidence — the vendor channel demonstrably reaches UM data, and this specific incident's scope was contained by the vendor's own account, not by UM).

**Evidence.** [6][7][8][9][10][16].

### S3 — Credential phishing and account takeover at scale

**Description.** Campaigns harvest or phish credentials from students and staff (via email, AI-generated lures, or lists from third-party breaches such as Canvas email addresses [6]), then use valid accounts for VPN/webmail access, BEC-style fraud, data access, or as a foothold for S1.

**Likelihood: High.** Phishing was the dominant EU initial access vector (~60% of cases) [14], appears in 22% of Education breaches with email the primary delivery vehicle [16], and was the actual 2019 entry vector at UM [1]. The 2026 Canvas compromise may have provided attackers an UM email-address list for phishing, as UM itself warned [6].

**Impact: Medium.** Individual account compromise ranges from mailbox fraud to research-data access; as a precursor it enables S1 and S4. Federated/SURF login partially contains blast radius (e.g., Turnitin held no UM passwords [9]).

**Evidence.** [1][2][6][9][14][16].

### S4 — Targeted espionage against research, IP and strategic assets

**Description.** State-nexus actors establish long-term, low-noise access to research data, scientific-literature credentials, or collaboration platforms, prioritizing stealth over disruption; alternatively, ransomware doubles as a data-theft mechanism (S1 overlap).

**Likelihood: Medium.** Iranian state hackers are documented targeting Dutch higher education [4]; espionage drives 21% of Education breaches [16]; state-affiliated actors appear in 23% of EMEA breaches [16]; ENISA lists APT28/APT29/Sandworm as the most active EU state-nexus sets [14]. However, no public source confirms UM itself as a named state target (UNVERIFIED), and the 2019 incident was financially motivated. The AIVD's disruption of Russian espionage at Dutch higher-education institutions (per SURF's earlier report, unnamed institutions) strengthens sector-level plausibility but not UM-level confirmation (UNVERIFIED for UM).

**Impact: High.** Loss of research IP, integrity risk to scientific output, national-security exposure of sensitive collaborations, and reputational damage that hits international recruitment — core to a 61%-international student body [5].

**Evidence.** [4][14][16]; sector context [11].

### S5 — Attacks on AI systems and AI-enabled attacks

**Description.** Two directions: (a) UM's growing use of AI services (LLM-based tools, cloud AI services, coding assistants, RAG/agent integrations) becomes an attack surface — prompt injection, data exfiltration via AI tools, LLMjacking of stolen cloud credentials, poisoned or backdoored AI supply-chain components; (b) adversaries use AI to accelerate and personalize attacks against UM — better phishing, faster vulnerability weaponization.

**Likelihood: Medium-Low (against UM specifically), but growing.** SURF rates "AI accelerates attacks" as an act-now category for Dutch education [10]; ENISA and DBIR both note criminals and state-aligned sets increasingly leveraging AI [14][16]; ATLAS documents production incidents of LLMjacking, RAG poisoning, AI-agent-based exfiltration, and supply-chain backdoors in AI coding assistants [19]. No evidence of AI-specific targeting of UM (UNVERIFIED).

**Impact: Medium.** Credential and API-key theft via AI tooling, unmonitored data flows into third-party AI services, and more effective phishing that raises the likelihood of S3/S1. ATLAS case ShadowRay suggests high aggregate value at risk where AI infrastructure is unmanaged [19].

**Evidence.** [10][14][16][19].

### S6 — DDoS and hacktivist disruption

**Description.** Ideologically motivated DDoS or defacement against UM's public web presence, typically timed to geopolitical events.

**Likelihood: Medium.** Hacktivism led EU incident counts at ~80%, NoName057(16) behind >60% of claims, though only 2% caused real service disruption [14][15]; DDoS is an act-now category in SURF's 2026 sector picture [10]. Dutch education has been repeatedly hit (ASSESSMENT, Medium confidence — consistent with the sector reports' ratings, though UM-specific DDoS incidents are not in the evidence).

**Impact: Low-Medium.** Primarily availability/reputation; research and teaching continuity largely unaffected given typical magnitude [14].

**Evidence.** [10][14][15].

## 6. Sector Statistics and Trends

**Verizon DBIR 2026 (19th edition), Educational Services (NAICS 61) [16]:** 1,302 incidents, 1,252 with confirmed data disclosure. Top patterns: System Intrusion (52%), Social Engineering (17%), Miscellaneous Errors (16%) — together 83% of breaches. Actors: external 78% / internal 22%. Motives: financial 78%, espionage 21%, ideology 2%. Initial access: vulnerability exploitation 34%, phishing 22%, credential abuse 8%. Hacking in 55% of breaches (exploitation of vulnerabilities in 77% of hacking breaches; stolen credentials in 65%), malware in 55% (ransomware in 65% of malware breaches; C2/backdoor in 35%; infection via web applications 71%, email attachments 52%). Human element 68%; third-party involvement 40%. EMEA specifics: malware in 66% of breaches, hacking 59%, phishing in 84% of social breaches, state-affiliated actors in 23% (vs 14% global).

**Verizon DBIR 2026, global [16]:** vulnerability exploitation is now the top initial access vector (31%), overtaking credential abuse (13%); ransomware grew to 48% of all breaches (from 44%); only 26% of CISA-KEV-listed critical vulnerabilities were fully remediated in 2025 (down from 38%), with median full-resolution time 43 days and 50% more critical vulnerabilities to patch than before.

**ENISA Threat Landscape 2025 (reporting period July 2024–June 2025, 4,875 incidents) [14][15]:** ransomware remains the most impactful EU threat despite an 11% decrease in reports; phishing ~60% of initial access vectors, vulnerability exploitation 21.3% (68% of those leading to malware); Akira and SafePay among the most deployed strains; Public Administration most-targeted sector (38.5% in text; 38.2% in the chart — both recorded as given); hacktivism ~80% of total incidents (79.4% ideology-driven), NoName057(16) >60% of claims, only 2% causing service disruption; DDoS 77% of reported incident types; APT28, APT29, Sandworm the most active state-nexus sets; essential entities 53.7% of recorded incidents; state and criminal operators increasingly leverage AI.

**Sophos State of Ransomware in Education 2025 (survey Jan–Mar 2025; 441 education respondents of 3,400 total; note vendor bias) [17]:** in higher education, exploited vulnerabilities led attacks at 35%; "unknown security gaps" named by 49% — highest of all industries; data encryption in 58% of attacks (among the highest rates of any industry); attacks stopped pre-encryption rose from 21% to 38%; 33% of encryption victims also suffered exfiltration; backup use fell to 47% (from 78%; bottom three industries); 54% of higher-ed victims paid the ransom; median demand fell from $3.55M to $697K, median payment from $4.41M to $463K (69% of demand); recovery costs fell 77% to $0.90M; 59% fully recovered within a week (up from 30%); 97% with encrypted data recovered it.

**SURF Cyberdreigingsbeeld 2026 (Dutch education & research) [10]:** average time from vulnerability disclosure to exploitation fell from 771 days (2018) to 1.54 days (2026); all major categories (malware, DDoS, phishing, IoT, OT, account takeover, residential proxies, AI-accelerated attacks, vulnerabilities, supply-chain dependency, quantum/"store now, decrypt later") rated act-now ("meer aandacht nodig"); residential proxies route malicious traffic through trusted education IP addresses; campus OT (buildings, energy, climate control) insufficiently visible to IT; the 2026 Canvas crisis showed the sector must strengthen **joint** crisis management; non-European technology dependency flagged.

**SURF Cyberdreigingsbeeld 2021-2022 [11]:** ransomware in Dutch education rose in 2021 with double extortion as a new pressure tool (NWO, HAN, ROC Mondriaan — stolen data published when ransoms, including ROC Mondriaan's 100 BTC / €4M demand, were refused); RaaS lowers the entry bar; the UM incident itself put information security on the sector's governance agenda.

**Trend synthesis (ASSESSMENT, High confidence).** The sector's threat profile has shifted from phishing-led intrusion (UM 2019, and phishing still ~60% of EU initial access [14]) toward vulnerability-exploitation-led intrusion ([16] 34% Education initial access; [17] 35% higher-ed root cause; [10] 1.54-day exploitation lag), while third-party/supply-chain compromise has emerged as an equal-priority vector ([16] 40% third-party in Education; UM's Canvas/Turnitin 2026). Ransom economics for education improved (lower demands, faster recovery [17]) but the number of attacks and the encryption rate stay high.

## 7. Relevant Public Incidents

**Maastricht University, December 2019 — Clop ransomware (TA505) [1][2][3][4].** 15–16 October 2019: two employees open malicious email attachments/links on two workstations. Attacker compromises servers over the following weeks; on 21 November 2019 obtains full rights via a server with missing security updates; uses a domain-admin account that was (against policy) also used for routine server maintenance; collects network topology, account usernames/passwords; manually disables antivirus (an AV alarm on 19 December was inadequately followed up); 23 December: Clop ransomware deployed on 267 Windows servers out of 1,647, including email, research/business file servers and some backups. Education halted; ransom of 30 BTC (€197,000 per Observant [2]; "200,000 euros" per Reuters [3]) paid, decryption key received 30 December, education resumed 6 January 2020. Inspectorate verdict: prevention inadequate (ransomware not on the risk list, no major-incident plans for it, GDPR-focused security), crisis response adequate; without payment, recovery could have taken months and cost many times the ransom [4]. Fox-IT found no traces of research-data theft but could not exclude it [1][4].

**Maastricht University / Instructure Canvas, May 2026 — ShinyHunters [6][7][8].** Breach of the Canvas vendor compromised UM's Canvas environment (acknowledged 6 May); possible email-address list extraction; UM disconnected all Canvas-linked systems on 8 May, halting education, after ShinyHunters claimed persistent access at multiple institutions. ~275 million Canvas users' data and ≥7 Dutch universities affected; data returned to Instructure after a deal (payment unknown); supplier stated no sensitive UM data (e.g., passwords) stolen; Canvas relaunched after checks.

**Maastricht University / Turnitin, December 2026 [9].** Vendor breach limited to names and email addresses of some Turnitin Originality/iThenticate users; small number of UM identities among them; UM passwords not shared with Turnitin thanks to SURF's login service; phishing-vigilance advisory.

**ROC Mondriaan, September 2021 (comparable, Netherlands) [11].** Ransomware took all systems down; €4M (100 BTC) ransom refused; stolen data published on the dark web — the Dutch-education double-extortion precedent.

**NWO (Dutch Research Council), February 2021 (comparable, Netherlands) [11].** Ransomware attack; SURFcert, NCSC and external forensics supported response; threatened data publication; demands refused.

**Oracle E-Business Suite campaign, late summer 2025 (comparable, sector-wide) [16].** A ransomware gang (the MOVEit-exploiting group) shifted to an E-Business Suite zero-day, compromising 100+ organizations with a heavy Education concentration — a recent example of mass third-party/edge-application compromise in the sector.

**Giessen, Antwerp, Avans, InHolland (2019-2020, comparable) [1].** University cyber incidents contemporaneous with the UM attack, including the InHolland Citrix leak that forced exam postponement — evidence the UM attack was part of a sector-wide pattern, not an outlier.

## 8. MITRE ATT&CK Mapping

(to be filled by the ATT&CK mapper)

## 9. Prioritized Recommendations and Strategic Decisions

1. **Ransomware readiness with tested, offline/immutable backups (effort: Medium; addresses S1).** The 2019 decision to pay was driven partly by encrypted online snapshots [1][4]; NCSC calls tested, malware-free offline backups and restore tests "essentieel" and "the only way" absent a decryptor [12][13]. Ties to Inhibit System Recovery (T1490, Clop deletes shadow volumes [18]) and Data Encrypted for Impact (T1486). Reduces the ransom-decision risk and the recovery time for S1; supports the Cbw duty of care [21].
2. **Aggressive vulnerability management with a KEV-driven "patch-first" queue (effort: Medium-High; addresses S1, S2).** Exploitation is now the leading Education initial-access vector (34% [16]; 35% [17]) with 1.54-day weaponization [10]; the 2019 escalation came through one unpatched server [1][4]. Only 26% of KEV vulnerabilities are remediated sector-wide, at 43-day median resolution [16]. Reduces the probability of a replay of the exact 2019 escalation path. (Implementation: prioritize CISA KEV [22] and vendor advisories for internet-facing and third-party-facing systems.)
3. **Privileged-access hygiene: dedicated admin accounts, tiered administration, domain-admin scope reduction (effort: Medium; addresses S1, S4).** The 2019 full-domain compromise hinged on a domain-admin account used for routine work against policy [1]; TA505 is known to reuse stolen domain-admin accounts (T1078.002 [18]). Directly reduces the blast radius of any single foothold.
4. **Third-party/supply-chain risk management program for education SaaS (effort: Medium; addresses S2).** Two 2026 breaches (Canvas, Turnitin) prove UM's data flows through vendors [6][7][8][9]; SURF recommends SBOM and flags supply-chain dependency as act-now [10]; third parties appear in 40% of Education breaches [16]. Reduces the impact and detection time of vendor compromise; supports Cbw significant-incident notification [21]. Include contract clauses on breach notification speed (UM learned of the Canvas impact from the supplier [6]) and sector participation — the Canvas crisis showed weak **joint** crisis management [10].
5. **Phishing-resistant authentication and continuous account protection (effort: Medium-High; addresses S3).** Phishing was the 2019 entry vector [1], remains ~60% of EU initial access [14] and 22% of Education breaches [16]; breach-derived email lists (Canvas [6], Turnitin [9]) will be used for phishing as UM itself warned [6]. MFA/passkeys and federated-login containment (as with Turnitin [9]) reduce credential-theft yield and raise the cost of S3 as an S1 precursor.
6. **Strengthen detection and response: SOC/SIEM coverage, alert triage discipline, EDR rollout to all endpoints (effort: Medium; addresses S1, S4, S5).** In 2019 an AV alarm was insufficiently acted on because the attackers had already disabled protection [2][4]; post-incident UM installed Carbon Black with Fox-IT 24/7 monitoring [4] (current stack UNVERIFIED). Reduces dwell time — the attacker roamed for two months [1].
7. **Governance alignment with the Cyberbeveiligingswet (effort: Low-Medium; addresses all scenarios).** Ensure NCSC registration, significant-incident notification capability, and demonstrable duty-of-care measures [20][21]; ransomware on personal data triggers GDPR 72-hour notification [13]. Low marginal cost but legally mandated; the Inspectorate has already shown it will investigate after an incident [4].
8. **AI governance: inventory of AI services, access controls on AI credentials, and monitoring for AI-enabled attack quality (effort: Low initially; addresses S5).** ATLAS cases show API-key theft via prompt injection, LLMjacking, and AI supply-chain backdoors [19]; SURF flags AI-accelerated attacks as act-now [10]. Reduces the newest data-exfiltration channel and prepares defenses for AI-personalized phishing.

**Strategic decisions for leadership:** (a) pre-decide the ransom-payment policy and pre-position legal/ethical guidance — in 2019 the decision was made ad hoc in days under duress [2]; (b) decide the acceptable concentration risk in education SaaS and whether to require vendor incident guarantees; (c) invest in patch/backup/SOC foundations before AI-quantum-era concerns [10]; (d) participate in sector crisis exercises (SCIPR/SCIRT communities [10]) given demonstrated sector-wide incidents.

## 10. Priority Intelligence Requirements

1. **PIR-1:** What ransomware groups currently target Dutch/West-European higher education, and what are their preferred initial access vectors this quarter? *Why:* drives the patch-first queue and backup-strategy priorities for S1. *Sources:* SURF Cyberdreigingsbeeld updates [10], SURFcert advisories, NCSC, ENISA ETL, vendor IR reports (Sophos [17]).
2. **PIR-2:** Which CISA KEV / vendor-advisory vulnerabilities affect technologies UM actually runs (internet-facing servers, VPN, edge applications, LMS-adjacent infrastructure)? *Why:* exploitation leads Education initial access [16][17] and weaponization takes 1.54 days [10]. *Sources:* CISA KEV [22], NVD, vendor bulletins, SURF Vendor Compliance [10].
3. **PIR-3:** What data about UM users and systems leaked in the 2026 Canvas and Turnitin breaches and is it circulating in credential lists or phishing kits? *Why:* the leaked email list is a live phishing asset (UM's own assessment [6]) feeding S3/S1. *Sources:* UM's own incident follow-ups, Instructure disclosures [8], breach-monitoring services, AP/AVG notifications.
4. **PIR-4:** Are state-nexus actors targeting Dutch universities' research domains (health, AI, materials) that overlap with UM's research portfolio? *Why:* determines whether S4 investment (counterintelligence-grade monitoring, research-data segmentation) is warranted. *Sources:* AIVD/Dutch intelligence annual reports, NCSC, ENISA state-nexus sections [14], Inspectorate reporting [4].
5. **PIR-5:** What are the Cbw/NIS2 compliance expectations, deadlines and Inspectorate supervision posture for "belangrijke entiteiten" in higher education, and what do peers report? *Why:* defines the legal floor and audit-readiness for the duty of care [20][21]. *Sources:* NCSC portal, Cyberbeveiligingsregeling hoger onderwijs, Inspectorate news [21], VSNU/UNL sector guidance.
6. **PIR-6:** What AI services, agents and model providers are in use (officially or unofficially) across UM, and do any touch research or personal data? *Why:* quantifies the S5 attack surface and identifies shadow-AI data flows. *Sources:* internal AI-policy reviews, SURF AI guidance [10], ATLAS case studies [19].
7. **PIR-7:** What are the current sector benchmarks for ransomware recovery (backup use, payment rates, recovery cost) and how does UM compare? *Why:* validates that UM's backup/SOC investments move it off the sector's risky positions (47% backup use [17]). *Sources:* annual Sophos education survey [17], DBIR [16], SURF metrics.
8. **PIR-8:** Which vendors in UM's supply chain have had recent breaches or KEV-grade vulnerabilities, and what integrations could propagate a compromise into UM systems? *Why:* S2 occurred twice in 2026; vendor concentration is a strategic risk [10]. *Sources:* vendor breach disclosures, SURF Vendor Compliance assessments [10], security advisories.

## 11. Confidence, Limitations and Unverified Claims

**High confidence.** The factual history of the 2019 UM ransomware incident, its kill chain, the ransom payment (~30 BTC; €197,000 per Observant [2], "200,000" per Reuters [3] — recorded as a discrepancy), and the Inspectorate verdict [4]; the occurrence and basic scope of the 2026 Canvas [6][7][8] and Turnitin [9] breaches; the sector statistics from DBIR 2026 [16], ENISA ETL 2025 [14], Sophos 2025 [17] and SURF 2026 [10]; the Cbw's designation of universities as important entities [20][21].

**Medium confidence.** Scenario likelihood ratings (based on sector statistics projected onto UM's known footprint, not UM-specific telemetry); the strategic relevance of state-nexus actors to UM (sector evidence exists [4][14][16], UM-specific evidence does not).

**Low confidence / UNVERIFIED:**
- **TA505 attribution of the 2019 attack** rests on the Observant press report [2] and the group's Clop association [18]; the full Fox-IT "Project Fontana" report is not public, so Fox-IT's own attribution evidence is unverified.
- **Whether data was exfiltrated in 2019** remains unresolved: Fox-IT found no traces beyond topology/credentials but could not exclude theft [1][4].
- **Total cost of the 2019 incident** beyond the ransom: UM declined to itemise it [2]; no public figure exists.
- **Cbw entry-into-force date:** a law-firm alert says 15 August 2026, but the official Staatsblad excerpt [20] does not state it — UNVERIFIED.
- **CISA KEV catalog size** (~1,800 entries) comes from third-party analyses of the official JSON feed, not from cisa.gov directly (rate-limited during collection) — UNVERIFIED against the primary.
- **UM's current (2026) security stack** (Carbon Black + Fox-IT 24/7 SOC are documented only for 2020 [4]); whether UM now uses SURFsoc is unknown.
- **UM-specific nation-state targeting:** no public source names UM as a state-nexus target; the Iranian and Russian (AIVD) references are sector-wide [4] and unnamed respectively — UNVERIFIED for UM.
- **Final UM data scope in the Canvas 2026 breach** rests on the supplier's statement ("no sensitive data stolen" [8]); the exact UM-level compromise scope is not publicly resolved.
- **ATT&CK group IDs for APT28/APT29/Sandworm** in section 4 are from general knowledge, not from the evidence file — UNVERIFIED.
- **Reuters full text** was blocked (HTTP 403); facts from [3] come from a search excerpt only.
- **MITRE ATT&CK Enterprise matrix version** at access time was not confirmed (the G0092 page states page version 3.0, last modified 31 July 2026 [18]).

**Out of date / drift risk.** Sophos 2025 survey covers attacks in 2024; DBIR 2026 and ENISA ETL 2025 cover mid-2024 to mid-2025; UM's 2019 infrastructure figures (1,647 servers / 7,307 workstations [1]) are seven years old and the estate has certainly changed. Sector statistics from US-dominated datasets (DBIR, Sophos) may under- or over-state Dutch realities; the Dutch picture is better represented by SURF [10] and the Inspectorate [21], but recent Netherlands-specific incident counts were not found in openable form (collector gap).

## 12. References

1. Response of Maastricht University to FOX-IT report ("Project Fontana") — Maastricht University — 05-02-2020 — https://www.maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf — accessed 20 December 2026
2. "Great moral objections" against paying a ransom — Observant — 05-02-2020 — https://www.observantonline.nl/english/Home/Articles/id/42987/great-moral-objections-against-paying-a-ransom — accessed 20 December 2026
3. University of Maastricht says it paid hackers 200,000-euro ransom — Reuters — 05-02-2020 — https://www.reuters.com/article/technology/university-of-maastricht-says-it-paid-hackers-200000-euro-ransom-idUSKBN1ZZ2JR — accessed 20 December 2026 (search excerpt; direct open returned HTTP 403)
4. Cyber attack on Maastricht University (BRIN: 21PJ), inquiry report — Dutch Inspectorate of Education (Inspectie van het Onderwijs) — May 2020 — https://securitydelta.nl/media/com_hsd/report/550/document/report-cyberattack-maastricht-university-complete.pdf — accessed 20 December 2026
5. Facts & figures (2025) — Maastricht University — current page — https://maastrichtuniversity.nl/about-um/organisation/facts-figures — accessed 20 December 2026 (search excerpt)
6. Update 6 May | Cyberattack Canvas Provider — Maastricht University — 06-05-2026 — https://www.maastrichtuniversity.nl/news/update-6-may-cyberattack-canvas-provider — accessed 20 December 2026 (search excerpt)
7. Update 8 May 11:00 hours | Canvas has been taken offline and unavailable — Maastricht University — 08-05-2026 — https://www.maastrichtuniversity.nl/news/update-8-may-1100-hours-canvas-has-been-taken-offline-and-unavailable — accessed 20 December 2026 (search excerpt)
8. UPDATE: No sensitive data stolen in Maastricht, according to Canvas supplier — Observant — 13-05-2026 — https://www.observantonline.nl/english/Home/Articles/id/64597/update-no-sensitive-data-stolen-in-maastricht-according-to-canvas-supplier — accessed 20 December 2026 (search excerpt)
9. Data breach at Turnitin — Maastricht University Library — 16-12-2026 — https://library.maastrichtuniversity.nl/news/data-breach-at-turnitin/ — accessed 20 December 2026 (search excerpt)
10. Cyberdreigingsbeeld 2026 (onderwijs en onderzoek) — SURF — October 2026 — https://www.surf.nl/files/2026-10/cyberdreigingsbeeld2026.pdf — accessed 20 December 2026
11. Cyberdreigingsbeeld 2021-2022 — SURF — 2022 — https://surf.nl/files/2022-06/cyberdreigingsbeeld-onderwijs-en-onderzoek-2021-2022-lr.pdf — accessed 20 December 2026 (search excerpt)
12. Incidentresponsplan Ransomware — Dutch NCSC — published/updated 05-12-2025 — https://www.ncsc.nl/incidenten-en-herstellen/incidentresponsplan-ransomware — accessed 20 December 2026 (search excerpt)
13. Wat te doen bij een ransomware-aanval? — Dutch NCSC — current page — https://www.ncsc.nl/ransomware/wat-te-doen-bij-een-ransomware-aanval — accessed 20 December 2026 (search excerpt)
14. ENISA Threat Landscape 2025 (booklet) — ENISA — October 2025 — https://www.enisa.europa.eu/sites/default/files/2025-10/ENISA%20Threat%20Landscape%202025%20Booklet.pdf — accessed 20 December 2026
15. EU consistently targeted by diverse yet convergent threat groups (ETL 2025 news) — ENISA — 2025 — https://enisa.europa.eu/news/etl-2025-eu-consistently-targeted-by-diverse-yet-convergent-threat-groups — accessed 20 December 2026 (search excerpt)
16. 2026 Data Breach Investigations Report (19th edition) — Verizon — 2026 — https://www.verizon.com/business/resources/T8b0/reports/2026-dbir-data-breach-investigations-report.pdf — accessed 20 December 2026
17. The State of Ransomware in Education 2025 — Sophos — August 2025 — https://assets.sophos.com/X24WTUEQ/at/5s8hqqszx4kckr3m5rhjp54/sophos-state-of-ransomware-in-education-2025.pdf — accessed 20 December 2026
18. TA505, Group G0092 — MITRE ATT&CK (Enterprise) — page version 3.0, last modified 31 July 2026 — https://attack.mitre.org/groups/G0092/ — accessed 20 December 2026 (search excerpt)
19. Case Studies — MITRE ATLAS — current (release referenced up to 2026.10) — https://atlas.mitre.org/studies — accessed 20 December 2026 (search excerpt)
20. Wet van 8 juli 2026 (Cyberbeveiligingswet), Staatsblad 2026, 187 — Government of the Netherlands — published 10-07-2026 — https://zoek.officielebekendmakingen.nl/stb-2026-187 — accessed 20 December 2026 (search excerpt)
21. Cyberbeveiligingswet: het hoger onderwijs zet al stappen — Dutch Inspectorate of Education — 05-11-2026 — https://www.onderwijsinspectie.nl/actueel/nieuws/2026/11/05/cyberbeveiligingswet-het-hoger-onderwijs-zet-al-stappen — accessed 20 December 2026 (search excerpt)
22. CISA Adds 10 Known Exploited Vulnerabilities to Catalog — CISA — 18-12-2026 — https://cisa.gov/news-events/alerts/2026/12/18/cisa-adds-10-known-exploited-vulnerabilities-catalog — accessed 20 December 2026 (search excerpt)
