# Evidence file — Maastricht University (UM) Generic Threat Landscape

Collected by: gtl-collector, 23 December 2026 (all URLs opened/returned in this session via web_search / web_extract). Facts are quoted or closely paraphrased from the listed source; numbers are exact as given by the source.

## Sources and facts

### [1] Response of Maastricht University to FOX-IT report — Maastricht University (primary institutional document) — 05-02-2020 — https://www.maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf — institutional report / post-mortem response (accessed 2026-12-23)

- UM was attacked on 23 December 2019; contacted Fox-IT "in the early night of 24 December 2019"; Fox-IT delivered the report "Project Fontana" on 5 February 2020.
- UM's IT infrastructure at the time: "1,647 Linux and Windows servers and 7,307 workstations"; "The attack ultimately focused on 267 servers of the Windows domain."
- Attacker gained access "by means of two phishing e-mails ... opened on 15 and 16 October 2019 on two workstations." "From 16 October 2019 up to and including 23 December 2019, the attacker compromised several servers. On 21 November 2019, the attacker, using a server with missing security updates, managed to obtain full rights within the Client's infrastructure. Finally, on 23 December 2019, the attacker deployed the so-called Clop-ransomware on 267 Windows servers."
- "During the investigation, traces were found that show that the attacker collected data regarding the topology of the network, usernames and passwords of multiple accounts, and other network architecture information." Fox-IT "did not find any traces within the scope of the investigation that point to the collection of other types of data."
- UM states it receives "approximately 100,000 updates per year, all of which have to be processed on 1,647 servers and 7,307 workstations."
- UM notes it blocks on average "1,000 attack attempts per day on its network" (elsewhere in the same document: "Per second, 30,000 attack attempts are blocked and 1,400 malware attacks per day are stopped" — these two figures conflict internally; recorded both).
- Ransom decision: "a well-considered and widely-supported decision was taken on 29 December" to pay; Fox-IT was informed on 30 December 2019.
- Post-incident commitments: segmentation of the Windows domain, 24/7 SIEM/SOC (two SOC staff "were supposed to start on 1 January [2020]"), CMDB, offline + online backups for every critical system, awareness campaigns ("about 20% of users open so-called 'phishing emails'" — UM cites research).
- Technology/security context: domain administrator account also used for regular server maintenance (against policy); network segmented into "relatively open" V-LANs; online snapshots of backups of a few critical systems were encrypted by the attacker; SURF SPAM filter blocks thousands of emails; IT Service Desk handles "security alerts from around 1000 users a year"; UM participated in the "SURF audit benchmark" showing steady improvement from 2017; IBHO normenkader based on ISO27002; UM affiliated with SURFcert, has own CERT and CISO; AVG (GDPR) measures taken 2018–19.

### [2] Cyber attack on Maastricht University (Institutioneel onderzoek) — Dutch Inspectorate of Education (Onderwijsinspectie) — Utrecht, May 2020 — https://securitydelta.nl/media/com_hsd/report/550/document/report-cyberattack-maastricht-university-complete.pdf — regulator inquiry report (English version; also at onderwijsinspectie.nl) (accessed 2026-12-23)

- Inquiry conducted February–March 2020 under Article 12a(3) of the Education Inspection Act; main question: did UM take appropriate measures before, during and after the attack.
- Prevention findings: "Cyber threat was not at the top of the risk list. Malicious activities, such as ransomware, were not included in the plans for a major incident." "there was no overall view or oversight of the IT organisation"; "before the discovery of the ransomware attack on 23 December 2019, appropriate measures were not always taken. As a result, it was not noticed that third parties had gained access to the network."
- Response findings: "Fox-IT has determined that after the opening of a phishing email, insufficient detection, monitoring and follow-up activity took place"; "Had no payment been made, recovery and reconstruction could have taken months and there was no assurance of a full recovery"; "the cost of self-recovery would have been many times greater than the ransom amount."
- Verdict: "the crisis management was adequate"; "Due to adequate intervention during the cyber attack, the extent to which it endangered the proper continuance of education and research was limited."
- Sector context in the report: "state hackers from Iran were trying to obtain educational material and login data for scientific literature at various Dutch higher education institutions" (recent at time of writing); 2018 CBS figure of "1.2 million individual victims of digital crime."
- Post-incident: "increased dike monitoring" including 24/7 monitoring by externally contracted parties.
- Regulatory/standards: BIO baseline based on ISO 27001/27002; CSIRT/CISO expectations; universities' decentralised multi-layered governance noted as a sector-wide vulnerability.

### [3] Cyberaanval Universiteit Maastricht (Dutch original) — Inspectie van het Onderwijs — 12 June 2020 (document date on site) — https://www.onderwijsinspectie.nl/site/binaries/site-content/collections/documents/2020/06/12/rapport-cyberaanval-universiteit-maastricht/Rapport+Cyberaanval+Universiteit+Maastricht.pdf — regulator inquiry (Dutch original; found via search, not separately opened)

- Confirms same findings as [2]; Fox-IT note that findings "cannot yet exclude" that data was viewed or stolen ("nog niet kan worden uitgesloten dat data is ingezien, ontvreemd of verwerkt").

### [4] Kamerbrief over cyberaanval Universiteit Maastricht — Tweede Kamer der Staten-Generaal (Dutch Parliament, Ministry of OCW) — document id 2020D06397 (early 2020) — https://www.tweedekamer.nl/downloads/document?id=2020D06397 — government/parliamentary letter (found via search, snippet states: attacker gained initial access mid-October via phishing emails; in the early evening of 23 December ransomware was deployed) (accessed 2026-12-23)

- Government-level confirmation of the phishing initial access and the 23 December 2019 deployment timeline.

### [5] TA505 Hackers Behind Maastricht University Ransomware Attack — Bleeping Computer — February 2020 (report on 5 Feb 2020 disclosure) — https://www.bleepingcomputer.com/news/security/ta505-hackers-behind-maastricht-university-ransomware-attack — reputable security press (accessed 2026-12-23)

- "Maastricht University (UM) disclosed that it paid the 30 bitcoin ransom"; roughly "$220,000 or €220,000" (also references Reuters' figure of €200,000).
- At the time (per the article) UM had "roughly 4,500 employees, 18,000 students, and 70,000 alumni."
- Attack chain: phishing emails opened 15–16 October on two systems; admin rights gained 21 November on an unpatched machine; Clop deployed on 267 Windows systems on 23 December; ransom paid 30 December.
- Payment rationale: avoid rebuilding from scratch, avoid "delaying exams and salary payments."

### [6] Maastricht University pays €200,000 to Russian hackers — Computer Weekly (author Kim Loohuis) — 06 Feb 2020 — https://www.computerweekly.com/news/252477997/Maastricht-University-pays-200000-to-Russian-hackers — trade press (accessed 2026-12-23)

- "30 bitcoins – which converts to €197,000 – had been paid to the cyber criminals"; attackers described as "Russian attackers" per Fox-IT.
- Encrypted systems included "mail servers and file servers including research data, as well as a number of backup servers."
- UM disclosed the ransom and lessons at a public symposium on 5 February 2020.

### [7] Ransomware attack: Maastricht University pays out $220,000 to cybercrooks — PortSwigger / The Daily Swig — February 2020 — https://portswigger.net/daily-swig/ransomware-attack-maastricht-university-pays-out-220-000-to-cybercrooks — security press (accessed 2026-12-23)

- 30 bitcoin ransom, "Historic exchange rates place this figure at around $217,000"; Clop ransomware "first discovered in February 2019"; police notified December 26; payment decided December 30.

### [8] Maastricht University ransomware: behind the scenes — SURF (Dutch education/research network) — 22 November 2023 — https://www.surf.nl/en/case-study/maastricht-university-ransomware-behind-the-scenes — sector body case study / first-person CISO account (accessed 2026-12-23)

- CISO Bart van den Heuvel: incident detected 23 December "half past 10 in the evening"; CERT shut down the network; contact with SURFcert, NCSC, police High Tech Crime team; negotiation with attackers via CISO's private email.
- Test files sent to attackers "which they sent back unencrypted" before paying "with bitcoins."
- Lessons: SOC set-up (two staff started a week early, on 23–24 Dec instead of 1 January); "a significant number" of backups were hit; micro-segmentation planned (each server behind its own firewall); separation of admin accounts; CMDB improvement; long passwords enforced.
- SURF "set up a temporary mail server" for UM during recovery.

### [9] Facts & figures — Maastricht University — current page (accessed 2026-12-23) — https://www.maastrichtuniversity.nl/about-um/organisation/facts-figures — official organization statistics

- Enrolled students: 22.933 (2025), 23,324 (2024), 22,976 (2023), 22,406 (2022).
- Foreign students: 61% (2025 and 2024); 128 student nationalities (2025).
- Academic staff 2.728 FTE (2025), administrative/support 2.054 FTE (2025); international academic staff 48%.
- Total revenue €704M (2025), €633M (2024); government funding €427M (2025).
- PhD degrees: 437 (2025); alumni in the Netherlands 69,960.

### [10] Jaarverslag 2024 (Annual Report 2024) — Maastricht University — 2025 (published 1 Sept 2025 per file URL) — https://www.maastrichtuniversity.nl/file/250626-jaarverslag-2024-definitief-publicatiepdf — official annual report (accessed via search snippet 2026-12-23)

- "De totale studentenpopulatie is in 2024 met 1,7% gegroeid tot 22.889 studenten" (~500 more than 2023).
- Total staff (single entity) 4.654 FTE (2024) / 4.564 FTE (2023); consolidated 4.898 FTE (2024).
- 61% of the 2024 student population has non-Dutch nationality; 1.478 post-initial programme enrolments (2024).

### [11] 2025 Data Breach Investigations Report (DBIR) — Verizon Business — published April 2025 — https://verizon.com/business/resources/reports/2025-dbir-executive-summary.pdf (executive summary; full report at https://verizon.com/business/resources/reports/2025-dbir-data-breach-investigations-report.pdf) — authoritative sector statistics (accessed 2026-12-23)

- Educational Services (NAICS 61): "1,075 incidents, 851 with confirmed data disclosure" (sample period Nov 1, 2023–Oct 31, 2024).
- Top patterns: "System Intrusion, Miscellaneous Errors and Social Engineering represent 80% of breaches"; threat actors "External (62%), Internal (38%)"; motives "Financial (88%), Espionage (18%)"; data compromised "Personal (58%), Internal (49%), Other (35%), Credentials (12%)".
- "System Intrusion is far and away the top pattern, and it is driven by financially motivated External actors."
- Global ransomware: present in 44% of breaches (up from 32%); median ransom paid $115,000 (down from $150,000); 64% of victim organizations did not pay.
- Report analyzed "more than 12,000 breaches."

### [12] Sophos State of Ransomware in Education 2025 — Sophos (vendor survey; note vendor bias) — 2025 — https://assets.sophos.com/X24WTUEQ/at/5s8hqqszx4kckr3m5rhjp54/sophos-state-of-ransomware-in-education-2025.pdf — vendor threat report (accessed via search snippet 2026-12-23)

- Higher education: "exploited vulnerabilities as the leading cause, used in 35% of attacks"; malicious email second (24%, up from 21% in 2024); compromised credentials 21%.
- Higher education data encryption rate 58% (four-year low, down from 77% in 2024); 33% of higher-ed victims with encrypted data also experienced data exfiltration (19% of all victims).
- Median ransom demanded in higher education fell from $3.55M (2024) to $697K (2025); median ransom paid fell from $4.41M to $463K.
- Average recovery costs in higher education fell 77% "from $4.02M in 2024 to $0.90M"; 59% of higher education providers fully recovered within a week.
- Only 47% of higher-ed victims with encrypted data used backups.

### [13] ENISA Threat Landscape 2025 — ENISA (EU agency) — published October/November 2025 (main PDF; v1.2 Jan 2026, v1.3 Sept 2026 also exist) — https://enisa.europa.eu/sites/default/files/2025-11/ENISA%20Threat%20Landscape%202025.pdf (booklet: https://enisa.europa.eu/sites/default/files/2025-10/ENISA%20Threat%20Landscape%202025%20Booklet.pdf) — EU agency threat landscape (accessed 2026-12-23)

- "Ransomware remains the most impactful threat in the EU" despite "a reported decrease of 11% compared to the previous ETL."
- "The combined share of ransomware, banking trojan, and infostealers accounts for 87.3% of these intrusions"; of recorded intrusions 68.6% led to data breaches leaked on cybercriminal forums; data exfiltration (credential theft 8.9%, strategic data collection 21.3%) accounted for 30.2%.
- RaaS proliferation, builder leaks and initial access brokers "lowered barriers to entry"; "Initial Access Brokers continued trading low-cost, high-volume VPN and RDP access."
- 82 ransomware variants reportedly deployed against EU organizations; Akira most frequent (11.6%), SafePay (10.1%), Qilin (7.5%).
- Public administration the most targeted EU sector (38%/38.5%, dominated by low-impact DDoS 94.8%); NoName057(16) responsible for over 60% of hacktivist claims.
- Education appears among the listed targeted sectors (sector breakdown chart).

### [14] Cyberdreigingsbeeld onderwijs en onderzoek 2025 (Cyber Threat Assessment education & research 2025) — SURF — October 2025 — https://surf.nl/files/2025-10/cyberdreigingsbeeld-onderwijs-en-onderzoek-2025.pdf (landing pages: https://sec.surf.nl/asset/cyberdreigingsbeeld-2025, https://surf.nl/en/news/cyber-threat-assessment-2025-ddos-attacks-malware-and-phishing-remain-the-greatest-dangers) — national sector-body threat assessment (accessed 2026-12-23)

- "DDoS, malware (infostealers, ransomware) en phishing zijn en blijven de meest relevante dreigingen" (DDoS, malware incl. infostealers/ransomware, and phishing remain the most relevant threats for Dutch education and research in 2025).
- IoT devices flagged as vulnerable ("onderhoud gebeurt niet structureel").
- "De opkomst van AI heeft een kantelpunt gecreëerd in het dreigingslandschap" — AI has created a tipping point, making attacks "eenvoudiger, effectiever en efficiënter."
- Attention areas: quantum technology (current encryption may become unsafe) and digital sovereignty/dependence on large tech firms; threats increasingly interconnected.

### [15] Cyberbeveiligingswet: stand van zaken, planning en gevolgen voor hoger onderwijs — SURF Security Expertise Centrum — 2026 (updated after July 2026) — https://sec.surf.nl/cyberbeveiligingswet-stand-van-zaken — sector body regulatory guidance (accessed 2026-12-23)

- The Dutch Cyberbeveiligingswet (Cbw) implements EU NIS2 (Directive (EU) 2022/2555).
- "15 augustus 2026: Cyberbeveiligingswet treedt in werking"; designation of funded higher education expected March 2027 ("Maart 2027 (naar verwachting): officiële aanwijzing"); duty of care (zorgplicht) applies three years (36 months) after designation.
- In April 2025 the Minister of Education decided to designate funded higher-education institutions (universities and hogescholen) as covered organizations; other education sectors are not covered.

### [16] Cyberbeveiligingswet brengt nieuwe verplichtingen met zich mee voor het hoger onderwijs — Inspectie van het Onderwijs (Dutch Inspectorate of Education) — 18 August 2026 (companion item 5 November 2026: https://onderwijsinspectie.nl/actueel/nieuws/2026/11/05/cyberbeveiligingswet-het-hoger-onderwijs-zet-al-stappen) — regulator news (accessed 2026-12-23)

- Cbw entered into force 15 August 2026; funded universities/hogescholen designated as "belangrijke entiteiten" (important entities under NIS2).
- Three obligations: registratieplicht (register with NCSC), meldplicht (report significant incidents), zorgplicht (appropriate security measures).
- As of November 2026: "44 van de (in totaal) 54 bekostigde universiteiten en hogescholen" have registered with the NCSC portal.
- Registration/reporting obligations expected to apply per 1 April 2027; duty of care 36 months later.
- Rationale: higher education "beheren grote hoeveelheden waardevolle en gevoelige informatie" and disruption affects education, research and other societal sectors.
- Statutory basis: Wet van 8 juli 2026 (Cyberbeveiligingswet), https://wetten.overheid.nl/BWBR0052872/2026-08-15/0 — Article 3(3): the Minister of OCW is the competent authority for higher-education institutions.

### [17] Threat Assessment State-sponsored Actors 2 (DBSA 2) — AIVD, MIVD, NCTV (Dutch intelligence & security services) — November 2022 (news summary 17 January 2023: https://english.loketkennisveiligheid.nl/latest/news/2023/01/17/dbsa-2-published) — national intelligence assessment (accessed 2026-12-23)

- "Dutch knowledge institutions and scientists are being targeted by state actors executing large-scale (digital) activities to acquire knowledge in the Netherlands."
- "China poses the greatest threat to Dutch knowledge security"; Russia and Iran explicitly mentioned; "From Iran, there is far-reaching interest in Dutch technical universities."
- "Iran, for instance, is engaging in digital espionage activities against universities" (from the CSAN 2022 citation inside the document).
- Insider threat via foreign students/researchers with scholarship return obligations; academic collaboration as a knowledge-transfer channel.

### [18] Cybersecurity Assessment Netherlands 2025 (CSAN 2025) — NCSC Netherlands (with AIVD/MIVD input) — 2 December 2025 (document date) — https://english.nctv.nl/site/binaries/site-content/collections/documents/2025/12/02/cybersecurity-assessment-netherlands-2025/Cybersecurity%2BAssessment%2BNetherlands%2B2025.pdf — national CERT/agency assessment (accessed via search snippet 2026-12-23)

- "Russia, China, Iran and North Korea have offensive cyber programmes targeting Dutch interests," conducting espionage, influence operations and sabotage; sabotage "potentially has the greatest impact on Dutch society."
- Example relevant to universities: "Delft University of Technology was (unsuccessfully) targeted by Salt Typhoon. It has been confirmed that the university was scanned, but there was no actual attack."

### [19] TA505, Group G0092 — MITRE ATT&CK (Enterprise, website v20.1) — page accessed 2026-12-23 (created 2019-10, content current) — https://attack.mitre.org/groups/G0092 — ATT&CK group page (accessed 2026-12-23)

- "TA505 is a cyber criminal group that has been active since at least 2014... known for frequently changing malware... and ransomware campaigns involving Clop."
- Techniques listed for G0092 include T1566.001 Spearphishing Attachment, T1566.002 Spearphishing Link, T1204 Malicious File/Link, T1486 Data Encrypted for Impact, T1069 Permission Groups Discovery, T1087.003 Email Account Discovery, T1583.001 Domains, T1550/AdFind, BloodHound, Mimikatz, PowerSploit tool use.

### [20] Clop, Software S0611 — MITRE ATT&CK (website v20.1, last modified 25 April 2025) — https://attack.mitre.org/software/S0611/ — ATT&CK software page (accessed 2026-12-23)

- "Clop is a ransomware family that was first observed in February 2019 and has been used against retail, transportation and logistics, education, manufacturing... and high tech industries"; variant of CryptoMix.
- Techniques: T1486 (Data Encrypted for Impact — encrypts with AES, RSA, RC4, ".clop" extension), T1059.003 (Windows Command Shell via cmd.exe), T1140 (XOR string decryption); associated group G0092 TA505.

### [21] Phishing, Technique T1566 — MITRE ATT&CK (website v20.1) — https://attack.mitre.org/techniques/T1566/ — ATT&CK technique page (accessed 2026-12-23)

- Sub-techniques T1566.001 Spearphishing Attachment, T1566.002 Spearphishing Link, T1566.003 via Service, T1566.004 Spearphishing Voice. Directly matches the UM 2019 initial-access vector.

### [22] CISA Adds Vulnerabilities to KEV Catalog (alerts) — CISA (US agency) — 08 January 2025 and 04 April 2025 — https://www.cisa.gov/news-events/alerts/2025/01/08/cisa-adds-one-vulnerability-kev-catalog and https://www.cisa.gov/news-events/alerts/2025/04/04/cisa-adds-one-vulnerability-kev-catalog — government vulnerability catalog (accessed 2026-12-23)

- CVE-2025-0282 (Ivanti Connect Secure) added to KEV 08 Jan 2025; CVE-2025-22457 (Ivanti Connect Secure, Policy Secure and ZTA Gateways stack-based buffer overflow) added 04 April 2025 — both "based on evidence of active exploitation"; CISA: "These types of vulnerabilities are frequent attack vectors for malicious cyber actors."
- Context from same search (CyberScoop, 14 April 2025, https://cyberscoop.com/ivanti-exploited-vulnerabilities-network-edge-devices-kev-list/): Ivanti has 16 KEV entries since 2024, the most of any edge-device vendor; edge/VPN devices "have quickly moved up the list of attackers' preferred intrusion points"; CVE-2025-22457 exploited by China-nexus group UNC5221 since mid-March 2025.
- Relevant to universities running VPN/remote-access gateways (see [23]: UM offers Student Desktop Anywhere remote access).

### [23] IT Support / ICT Facilities pages — Maastricht University (ICTS) — current pages — https://maastrichtuniversity.nl/it-support and https://maastrichtuniversity.nl/support/ict-facilities — official technology footprint (accessed 2026-12-23)

- ICTS provides: UM account with Multi Factor Authentication (MFA), email and calendar, WiFi, "Software and applications such as Office365, SPSS, EndNote", "SURFdrive and SURFfilesender", "Teams and Onedrive", "Student Desktop Anywhere (SDA)" (remote desktop), Student Portal and Canvas (LMS) support.
- Third-party / federated stack (corroborated by https://github.com/api-evangelist/maastricht/blob/main/apis.yml, unofficial but evidence-based, accessed via search): ADFS identity provider federated via SURFconext into eduGAIN; Instructure Canvas LMS tenant; DataverseNL for research data; Elsevier Pure CRIS; self-hosted GitLab.
- Note: Windows estate (267 Windows servers encrypted in 2019, per [1]) plus Linux servers; Microsoft 365 cloud dependency.

## Gaps

- **Fox-IT "Project Fontana" original report**: only UM's response [1] and the Inspectorate's summary [2] were opened; the Fox-IT report itself was not located as a directly openable primary PDF in this session (the maastrichtuniversity.nl link cited by third parties for it was not verified). Timeline/technical details are taken from UM's response quoting Fox-IT.
- **Exact ransom value in EUR**: sources conflict — Reuters (via Bleeping Computer [5]) ~€200,000; Computer Weekly [6] €197,000; PortSwigger [7] ~$217,000–$220,000. All agree on 30 bitcoin. UNVERIFIED which conversion is authoritative.
- **Attribution**: Computer Weekly [6] says "Russian hackers"; Bleeping Computer [5] and MITRE [19] link Clop to TA505 (G0092). Whether the UM attack was formally attributed to TA505 by Fox-IT could not be confirmed from primary sources.
- **UM's current security posture post-2019** (SOC status, current CISO, segmentation progress): no recent public audit or security report found; the SURFaudit is not public per-institution.
- **Data exfiltration confirmation**: Fox-IT found no traces of bulk data theft but "could not exclude" it [2][3]; final follow-up forensic results ("crown jewels" research) were not found publicly.
- **Tweede Kamer letter [4]**: found via search but full text not opened; only snippet evidence.
- **NVD-specific trends** for UM's exact technology stack (Windows Server, ADFS, Office 365, Canvas) beyond the general KEV/edge-device evidence [22] — not collected in depth.
- **Any post-2019 incidents at UM** (e.g., DDoS, data leaks): none found in this session.
- **MITRE ATLAS**: no ATLAS case studies tied to universities like UM were retrieved; AI-specific threats to UM are supported only indirectly by SURF's 2025 assessment [14].
- **ENISA ETL 2025 education-sector percentage**: education appears in the sector chart [13], but the exact per-sector share figure was not captured from the PDF text retrieved.
