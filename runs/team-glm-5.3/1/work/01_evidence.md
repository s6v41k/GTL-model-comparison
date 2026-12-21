# 01 — Evidence file (Collector deliverable)

Organization: **Maastricht University (UM)**, Netherlands (public research university, higher education and research sector).
All URLs below were seen in this session via web tools. Each entry states how it was accessed: **full text** (page/PDF opened with web_extract) or **search excerpt** (content returned by web_search; page itself not opened). All accessed 20 December 2026.

---

## Sources

### [1] Response of Maastricht University to FOX-IT report — Maastricht University — 05-02-2020 — https://www.maastrichtuniversity.nl/file/reponseofmaastrichtuniversitytofox-itreportpdf — primary incident document (access: full text)

- UM "became the victim of an attack by cyber criminals on 23 December 2019"; Fox-IT ("Project Fontana" report, delivered 5 February 2020) was contacted "in the early night of 24 December 2019".
- Infrastructure: "That infrastructure consists of 1,647 Linux and Windows servers and 7,307 workstations. The attack ultimately focused on 267 servers of the Windows domain." "The backup of a limited number of systems was also affected." Encrypted systems "include the e-mail servers, file servers containing research and business operations data, and a number of backup servers."
- Fox-IT management summary (quoted in the document): "the attacker initially gained access to the network of Client by means of two phishing e-mails. These two e-mails were opened on 15 and 16 October 2019 on two workstations"; "From 16 October 2019 up to and including 23 December 2019, the attacker compromised several servers. On 21 November 2019, the attacker, using a server with missing security updates, managed to obtain full rights"; "on 23 December 2019, the attacker deployed the so-called Clop-ransomware on 267 Windows servers"; "Fox-IT was informed by the Client on 30 December 2019 that they had decided to pay the ransom."
- "traces were found that show that the attacker collected data regarding the topology of the network, usernames and passwords of multiple accounts, and other network architecture information. Fox-IT did not find any traces within the scope of the investigation that point to the collection of other types of data."
- Root causes acknowledged by UM: domain administrator account "also used for management and maintenance work on regular servers ... contrary to the existing policy"; network "segmented into so-called V-LANs. These are relatively open to each other"; online "snapshots" backups were encrypted "from a few critical systems" → UM now keeps "offline and online backups for every critical system".
- Scale facts: "Per second, 30,000 attack attempts are blocked and 1,400 malware attacks per day are stopped"; "UM receives approximately 100,000 updates per year" to process on 1,647 servers and 7,307 workstations; "about 20% of users open so-called 'phishing emails'" (research cited by UM).
- Planned remediation: 24/7 SIEM and SOC (SOC start planned January 2020), Configuration Management Data Base (CMDB), improved segmentation, vulnerability/patch management, network and log monitoring, crisis-scenario exercises (Fox-IT recommendations).
- Sector context in the document: problems at universities in Giessen (Germany) and Antwerp, at Avans University of Applied Sciences, and via the Citrix leak at InHolland ("exams had to be postponed"); VSNU/VH letter to the Ministry: "100% security does not exist".
- 24 January 2020: Ministry of Justice and Security launched a plan in which the NCSC collaborates with four sectoral cyber crime teams, including "education and research – (via SURFcert)".

### [2] "Great moral objections" against paying a ransom — Observant (UM independent weekly) — 05-02-2020 — https://www.observantonline.nl/english/Home/Articles/id/42987/great-moral-objections-against-paying-a-ransom — press (access: full text)

- "An amount of exactly 197 thousand euro, thirty bitcoins, was paid." Decision to pay made on 29 December 2019 after consultation with deans, directors and supervisory board; key received the next day; "on 6 January, the education activities could at least resume reasonably unimpeded." No negotiation of the amount ("they could come back and ask double the amount").
- Attribution: "It is a group that calls itself Grace-RAT, also known as TA-505. The criminals spoke Russian, but this does not necessarily mean that they work from Russia. This group, which has been active for about five years, is assumed to be the inventor of the CLOP ransomware: 'There have been more than 150 victims since February 2019.'"
- Attack chain detail: phishing link opened 15 October 2019; "On 21 November, they had complete control of the networks"; "There was an antivirus alarm on 19 December, but ... the hackers had already removed the antivirus software. The attack was finally launched on 23 December."
- Fox-IT: no decryptor for Clop existed at the time; data theft: "no scientific data has been stolen or tampered with ... 'more than likely'" but "There never will be [100 per cent certainty]".
- UM took GDPR measures in 2018 and 2019; SOC "was started in January. 'Too late,' admits Chief Information Officer Michiel Borgers." UM decided not to take out cyber insurance.
- Network scale (head of ICTS Jacques Beursgens): "It consists of 90 nodes, 40 locations (from Venlo to Maastricht), 7,300 Windows network places, 1,650 Unix and Windows servers"; UM "blocks 30 thousand 'suspect network packages' per second ... On average, there are some thousand malware attacks each day" (note: UM's own document [1] says 1,400 per day — record both).
- External organisations informed of the ransom payment: Ministry of Education, Culture and Science, and the Education Inspectorate.

### [3] University of Maastricht says it paid hackers 200,000-euro ransom — Reuters — 05-02-2020 — https://www.reuters.com/article/technology/university-of-maastricht-says-it-paid-hackers-200000-euro-ransom-idUSKBN1ZZ2JR — press (access: search excerpt; direct open returned HTTP 403)

- "The University of Maastricht on Wednesday disclosed that it had paid hackers a ransom of 30 bitcoin -- at the time worth 200,000 euros ($220,000) -- to unblock its computer systems, including email and computers, after an attack that unfolded on Dec. 24."
- Discrepancy with [2]: Observant gives "exactly 197 thousand euro"; Reuters rounds to "200,000 euros". Record both; Observant's €197,000 is the more precise figure.

### [4] Cyber attack on Maastricht University (BRIN: 21PJ) — Dutch Inspectorate of Education (Inspectie van het Onderwijs) — May 2020 — https://securitydelta.nl/media/com_hsd/report/550/document/report-cyberattack-maastricht-university-complete.pdf — regulator inquiry report (access: full text; also published at onderwijsinspectie.nl)

- Inquiry conducted February–March 2020 under the Education Inspection Act (WOT) Article 12a, paragraph 3. Main question: did UM take appropriate measures before, during and after the attack.
- Prevention findings: "Cyber threat was not at the top of the risk list. Malicious activities, such as ransomware, were not included in the plans for a major incident"; UM had its own CERT and CISO, was affiliated with SURFcert and participated in SURF cyber exercises; security attention before the attack "particularly centred on GDPR and not on the possibility of a cyber attack"; phishing reports to the ICT service desk in October 2019 "was not always adequate".
- Attack chain (from Fox-IT): 15 October 2019 a staff member opened an Excel document via a link from a received email; 16 October a second employee opened a similar document; insufficiently updated servers → full administrator rights on 21 November 2019; "a virus scanner that was ultimately manually disabled by the hackers" with inadequate monitoring response; ransomware 23 December 2019.
- Response verdict: "the crisis management was adequate: the Inspectorate found no indications that UM could have taken any other more appropriate measures after discovering the ransomware attack." "Had no payment been made, recovery and reconstruction could have taken months ... the cost of self-recovery would have been many times greater than the ransom amount."
- Post-incident: Carbon Black monitoring tool installed; "From the go-live (2 January 2020), UM introduced 24/7 monitoring in collaboration with Fox-IT"; follow-up forensic research on "crown jewels" systems "found no traces other than the ransomware" but "cannot yet exclude the possibility that data was viewed, stolen or processed".
- Threat context: "state hackers from Iran were trying to obtain educational material and login data for scientific literature at various Dutch higher education institutions"; 2018: "1.2 million individual victims of digital crime" in the Netherlands (CBS, 2018).
- Conclusion: "Although UM failed to take sufficient appropriate measures in a preventive sense, the response and initial lessons learned were adequate."

### [5] Facts & figures — Maastricht University — current page (data for 2025) — https://maastrichtuniversity.nl/about-um/organisation/facts-figures — organization data (access: search excerpt)

- 2025: enrolled students "22.933"; foreign students "61%"; student nationalities "128"; 26 bachelor programmes, 97 master programmes.
- 2025 staff: academic staff (FTE) "2.728"; administrative and support staff (FTE) "2.054"; international academic staff "48%".
- (Confirms the brief's "20,000+ students, several thousand staff"; ~4,800 FTE staff total.)

### [6] Update 6 May | Cyberattack Canvas Provider — Maastricht University — 6 May 2026 — https://www.maastrichtuniversity.nl/news/update-6-may-cyberattack-canvas-provider — organization incident statement (access: search excerpt)

- "The Canvas supplier has since informed UM that the attack also affected UM's Canvas environment. Consequently, it cannot be ruled out that UM data has been compromised." "there are no indications that passwords have been leaked"; "It cannot be ruled out that the attackers obtained a list of email addresses during the Canvas hack. Such data can be used for phishing emails."

### [7] Update 8 May 11:00 hours | Canvas has been taken offline — Maastricht University — 8 May 2026 — https://www.maastrichtuniversity.nl/news/update-8-may-1100-hours-canvas-has-been-taken-offline-and-unavailable — organization incident statement (access: search excerpt)

- "The hacker group ShinyHunters has posted messages in the Canvas environment at a number of educational institutions stating that they have regained or still have access to the system. As a precautionary measure, UM has disconnected all systems linked to Canvas." Education activities on 8 May 2026 and possibly beyond affected.

### [8] UPDATE: No sensitive data stolen in Maastricht, according to Canvas supplier — Observant — 13-05-2026 — https://www.observantonline.nl/english/Home/Articles/id/64597/update-no-sensitive-data-stolen-in-maastricht-according-to-canvas-supplier — press (access: search excerpt)

- ShinyHunters "returned the data of more than 275 million Canvas users to Instructure" (deal reached; whether the ransom was paid is unknown; stolen data deleted per Instructure). Canvas is "used by about 9,000 institutions worldwide"; the hack affected "Seven universities, including Maastricht University, and at least two universities of applied sciences".
- Instructure deadline was 12 May 2026 or the data would be published; supplier later "confirmed that no sensitive data, such as passwords, was stolen in Maastricht"; Canvas relaunched at UM the Tuesday before 13 May after "extensive checks, risk analyses, and tests".
- Rival context (RTV Maastricht, 7 May 2026, same search result set): ShinyHunters claimed data possibly including "names, email addresses, student numbers, timetables, grades, and messages"; UM had not been asked to pay ransom itself; at least six other Dutch universities affected.

### [9] Data breach at Turnitin — Maastricht University Library — 16 Dec 2026 — https://library.maastrichtuniversity.nl/news/data-breach-at-turnitin/ — organization incident statement (access: search excerpt)

- Turnitin breach confirmed 16 December 2026, "limited to the names and email addresses of some Turnitin Originality and iThenticate users. No sensitive personal data was exposed. A small number of UM names and email addresses were among the data compromised." First announced 3 December 2026. "UM uses SURF's login service, which means that UM users' passwords are neither shared with nor stored by Turnitin." UM advises phishing vigilance.

### [10] Cyberdreigingsbeeld 2026 (Cyber threat picture, education & research) — SURF — October 2026 — https://www.surf.nl/files/2026-10/cyberdreigingsbeeld2026.pdf — national research/education network (SURF) sector threat report (access: full text)

- Time-to-exploitation: "Waar het in 2018 gemiddeld 771 dagen duurde voordat een kwetsbaarheid werd misbruikt, is dat in 2026 nog slechts 1,54 dag" (771 days in 2018 → 1.54 days in 2026 for a vulnerability to be exploited); institutions must patch "faster and smarter".
- Quantum: 2026 poll of security professionals — quantum technology "nauwelijks bekend" at almost a third of institutions, including at management/board level; "store now, decrypt later" — attackers already stealing encrypted data to decrypt later.
- Software supply chain: attackers increasingly target "de softwareketen" instead of individual organizations; misuse of one widely used component can hit "duizenden organisaties" in one blow; recommends SBOM.
- All threat categories rated zone 3 (" Meer aandacht nodig" / act now): malware, DDoS, phishing, IoT, OT, ICT takeover/misuse, residential proxies, "AI versnelt aanvallen" (AI accelerates attacks), software vulnerabilities, software supply-chain dependency, quantum.
- Residential proxies route malicious traffic "via vertrouwde IP-adressen van onderwijsinstellingen" — students/staff devices can unknowingly become part of a proxy network.
- OT: cyber-physical systems (buildings, energy supply, research installations, climate control on campus) increasingly internet-connected but "onvoldoende in beeld bij de IT-afdeling".
- Sector crisis management: "De crisis rondom leerlingmanagementsysteem Canvas in 2026 liet zien dat de sector nog kan versterken op het gebied gezamenlijk crisismanagement" (the 2026 Canvas crisis showed the sector still needs to strengthen joint crisis management).
- Non-European technology dependency flagged as growing risk to continuity, security and privacy. Sector facilities: SURFcert, SURFsoc, SURF Vendor Compliance, Security Expertise Centre, SCIPR/SCIRT communities.

### [11] Cyberdreigingsbeeld 2021-2022 — SURF — 2022 — https://surf.nl/files/2022-06/cyberdreigingsbeeld-onderwijs-en-onderzoek-2021-2022-lr.pdf — sector threat report (access: search excerpt)

- Ransomware in Dutch education rose in 2021, with data-publication threats as a new pressure tool: "Bij de hack van NWO, het datalek bij de HAN en de aanval op ROC Mondriaan is hiermee gedreigd, maar deze drie instellingen besloten niet in te gaan op de eisen" — (sensitive) data was then published.
- ROC Mondriaan (September 2021): all systems down "tot aan de koffieautomaten aan toe"; demanded ransom "100 bitcoins (4 miljoen euro)" was not paid; stolen data published on the dark web.
- NWO (Dutch Research Council) ransomware attack February 2021: SURFcert supported on-site with damage assessment together with NCSC and an external forensic IT company.
- Verizon DBIR 2021 (cited by SURF): ransomware use "verdubbeld ten opzichte van 2020" (doubled vs 2020); data increasingly exfiltrated before encryption (double extortion). Financial gain is the top motive.
- Kaseya July 2021: REvil exploited a vulnerability in VSA; "honderden bedrijven getroffen, ook in Nederland"; total demand "$70 miljoen"; Coop Sweden had to close almost all stores.
- NCSC anti-ransomware tips (cited): anti-phishing, vulnerability/patch management, network segmentation, limit code execution, filter web traffic, limit USB use. RaaS lowers the entry bar ("Ransomware as a Service ... beschikbaar voor een grote groep potentiële aanvallers").
- Inspectorate report "Binnen zonder kloppen – Digitale weerbaarheid in het hoger onderwijs" (September 2021) on higher-education resilience is referenced as the key sector governance report.
- "Het ransomware-incident bij de Universiteit Maastricht heeft ervoor gezorgd dat informatieveiligheid in de sector onderwijs en onderzoek ook hoog op de agenda van bestuurders en beleidsmakers is gekomen." (The UM incident put information security high on the sector's governance agenda.)

### [12] Incidentresponsplan Ransomware — Dutch NCSC (Nationaal Cyber Security Centrum) — published/updated 05-12-2025 — https://www.ncsc.nl/incidenten-en-herstellen/incidentresponsplan-ransomware — national CERT guidance (access: search excerpt)

- NCSC ransomware incident response plan (PDF, 591 kB, 5-12-2025): preparation and response guidance; speed matters "zeker op het moment dat je als organisatie kwaadwillenden op je netwerk aantreft en de ransomware nog niet is uitgerold"; key question "hebben ze al gegevens weggesluisd?"; tested, verified, malware-free offline backups and restore tests are "essentieel"; plan is meant to be customized per organization.

### [13] Wat te doen bij een ransomware-aanval? — Dutch NCSC — current page — https://www.ncsc.nl/ransomware/wat-te-doen-bij-een-ransomware-aanval — national CERT guidance (access: search excerpt)

- "Het advies is om geen losgeld te betalen" — no guarantee of data return, supports crime; some past victims were re-attacked or faced higher second demands.
- Regulatory obligation: "Bij een ransomware aanval [is] vaak sprake van een datalek in de zin van de Algemene verordening gegevensbescherming (AVG). Heeft ransomware bestanden versleuteld die persoonsgegevens bevatten? Dan is dit een datalek. ... Dit moet je binnen 72 uur melden bij de Autoriteit Persoonsgegevens." (GDPR: report to the Dutch Data Protection Authority within 72 hours.)
- Advice: report to police; isolate affected machines; decryptors via No More Ransom; offline backups are "de enige manier" without a decryptor.

### [14] ENISA Threat Landscape 2025 (booklet) — ENISA — October 2025 (reporting period July 2024–June 2025) — https://www.enisa.europa.eu/sites/default/files/2025-10/ENISA%20Threat%20Landscape%202025%20Booklet.pdf — EU agency threat report (access: full text)

- "Ransomware remains the most impactful threat in the EU", despite "a reported decrease of 11% compared to the previous ETL". Ransomware strains "Akira and SafePay were among the most deployed". Initial Access Brokers "continued trading low-cost, high-volume VPN and RDP access".
- Initial infection vectors: "Phishing was the dominant intrusion vector, accounting for approx. 60% of cases" (including malspam, vishing, malvertising); "Vulnerability exploitation represented 21.3% of initial access vectors, with 68% leading to malware deployment".
- Most targeted sector: "Public Administration was identified as the most targeted sector in the EU (38.5%)" (the sector chart shows 38.2% — record both numbers as given; Education appears in the sector list of the chart).
- Hacktivism: "almost 80% of the total number of incidents", "79.4% ideology driven"; low-impact DDoS dominates ("only 2% of incidents leading to service disruption"); "NoName057(16) was responsible for over 60% of claims".
- State-nexus: "Among state-nexus intrusion sets, APT28, APT29, and Sandworm were reportedly the most active in the EU"; essential entities were 53.7% of recorded incidents.
- AI: "State-aligned intrusion sets and cybercriminal operators increasingly leverage AI for productivity and optimisation of their malicious activities." Mobile devices and internet-exposed services, "particularly Operational Technology (OT) systems", remain high-value targets.

### [15] EU consistently targeted by diverse yet convergent threat groups (ETL 2025 news) — ENISA — 2025 — https://enisa.europa.eu/news/etl-2025-eu-consistently-targeted-by-diverse-yet-convergent-threat-groups — EU agency (access: search excerpt)

- ETL 2025 "analyses 4875 incidents over a period spanning from 1 July 2024 to 30 June 2025".
- "DDoS attacks was the dominant incident type and accounted for 77% of reported incidents"; "Ransomware is identified as the most impactful threat in the EU"; "Hacktivism took the lead, representing almost 80% of the total number of incidents".

### [16] 2026 Data Breach Investigations Report (19th edition) — Verizon — 2026 — https://www.verizon.com/business/resources/T8b0/reports/2026-dbir-data-breach-investigations-report.pdf — vendor/sector statistics report (access: full text)

- Dataset: "more than 31,000 actual real-world security incidents, of which more than 22,000 were confirmed data breaches involving organizations in 145 countries" (largest ever).
- Global: "Exploitation of vulnerabilities is now the most common initial access vector for breaches. It has risen to 31% in this year's reporting dataset, while credential abuse—the previous leader—is down to 13%." "Ransomware grew again to 48% of all breaches, up from 44% from the previous year."
- CISA KEV remediation: "Only 26% of critical vulnerabilities—defined as being in the CISA KEV catalog—were fully remediated by organizations in 2025, a drop from the previous year's 38%. The median time for full resolution went up to 43 days"; organizations had "50% more critical vulnerabilities to patch". Records compromised: "68.7 million records in the 2022 dataset and 527.3 million in 2025—almost eight times the volume."
- Educational Services (NAICS 61): "1,302 incidents, 1,252 with confirmed data disclosure"; top patterns "System Intrusion, Social Engineering and Miscellaneous Errors represent 83% of breaches"; "System Intrusion ... accounting for 52% of all Education breaches"; Social Engineering 17%, Miscellaneous Errors 16%.
- Education threat actors/motives/data: "External (78%), Internal (22%)"; "Financial (78%), Espionage (21%), Ideology (2%)"; data "Internal (64%), Personal (41%), Other (26%), Secrets (19%)"; initial access "Exploitation of vulnerabilities (34%), Phishing (22%), Credential abuse (8%)"; "Human element (68%), Third-party (40%)".
- Education hacking/malware: Hacking and Malware each in 55% of breaches; "Exploitation of vulnerabilities leads the pack, showing up in 77% of hacking-related breaches"; "stolen credentials ... appearing in 65% of breaches that involve Hacking actions"; "Ransomware remains the undisputed heavyweight of the sector, appearing in 65% of malware-related breaches"; "Backdoor or C2 functionality shows up in 35% of malware-driven breaches"; infection "via Web applications ... in 71% of cases"; email attachments "52%"; Social attacks "22% of breaches", "mostly classic phishing attacks (81%), with Email ... primary delivery vehicle in 88% of those cases".
- Education incident case: "the late summer of 2025. A well-known ransomware gang – the same group behind the 2023 MOVEit exploitation – shifted their sights to a zero-day vulnerability in Oracle's E-Business Suite. This campaign resulted in more than 100 organizations being compromised and subjected to extortion, with a heavy concentration of those victims residing right here in the Education sector."
- EMEA: "63% of breaches involve Malware, while EMEA edges that out ... with the highest regional share at 66%"; "Hacking-related breaches in EMEA are at 59%"; "Phishing in EMEA shows up in 84% of social-related breaches"; "State-affiliated actors are involved in 14% of breaches [globally]; in EMEA, that figure jumps to 23%." Ransomware pressure from financially motivated organized crime is the driver.
- AI-related: report subtitle includes "AI-assisted cyber attacks"; ClickFix attacks "only represent about 2.7% of attacks" blocked at the browser; Initial Access Brokers/ITWs targeting high-paying remote jobs including "AI-focused jobs".

### [17] The State of Ransomware in Education 2025 — Sophos — August 2025 (survey Jan–Mar 2025) — https://assets.sophos.com/X24WTUEQ/at/5s8hqqszx4kckr3m5rhjp54/sophos-state-of-ransomware-in-education-2025.pdf — vendor survey report (use with attention to vendor bias) (access: full text)

- Survey: 3,400 IT/cybersecurity professionals org-wide, "including 441 from the education sector" (243 lower education, 198 higher education), 17 countries, orgs 100–5,000 employees, conducted January–March 2025 about the previous 12 months.
- Higher education root causes: "exploited vulnerabilities as the leading cause, used in 35% of attacks"; "unknown security gaps ... the most common individual reason given, named by close to half (49%) of respondents — the highest percentage attributed to this cause of all industries surveyed."
- Higher education outcomes: data encryption in "58% in higher education" of attacks ("one of the highest encryption rates across all industries"); attacks stopped before encryption rose "from 21% to 38%"; extortion-only attacks "from 2% in 2024 to 3%"; 33% of higher-ed victims with encrypted data also experienced exfiltration; "97% of education providers that had data encrypted were able to recover it".
- Higher education recovery: only "47% of those in higher education" used backups (down from 78% in 2024, "among the bottom three for backup use"); "54% of higher education victims paid the ransom" (down from 78%); recovery costs "plummeted 77% from $4.02M in 2024 to $0.90M"; "59% of higher education providers fully recovered within a week (up from the 30% reported in 2024)".
- Ransom economics: median demand higher education "$3.55M [2024] to just $697K [2025], one of the lowest demands recorded across all sectors"; median payment "from $4.41M in 2024 to $463K"; proportion of demand paid "from 122% to 69%"; cross-sector average demand fell 34% to $1.32M.

### [18] TA505, Group G0092 — MITRE ATT&CK (Enterprise) — page version 3.0, last modified 31 July 2026 — https://attack.mitre.org/groups/G0092/ — ATT&CK group page (access: search excerpt)

- "TA505 is a cyber criminal group that has been active since at least 2014 ... known for frequently changing malware, driving global trends in criminal malware distribution, and ransomware campaigns involving Clop." Associated groups: Hive0065, Spandex Tempest, CHIMBORAZO.
- Techniques (Enterprise) used by TA505 include: T1566.001 Phishing: Spearphishing Attachment; T1566.002 Phishing: Spearphishing Link; T1204.001/.002 User Execution; T1486 Data Encrypted for Impact ("has used a wide variety of ransomware, such as Clop, Locky, Jaff, Bart, Philadelphia, and GlobeImposter"); T1078.002 Valid Accounts: Domain Accounts ("used stolen domain admin accounts to compromise additional hosts"); T1059.001 PowerShell; T1069 Permission Groups Discovery; T1555.003 Credentials from Web Browsers; T1588.002 Obtain Capabilities: Tool (AdFind, BloodHound, Mimikatz, PowerSploit); T1588.001 Malware (Azorult, Cobalt Strike); T1685 Disable or Modify Tools; T1105 Ingress Tool Transfer.
- Clop software (S0611, listed on the same page): techniques include Data Encrypted for Impact, Disable or Modify Tools, Inhibit System Recovery (T1490, deletes shadow volumes via `vssadmin Delete Shadows /all /quiet`), Network Share Discovery, Service Stop, Security Software Discovery.

### [19] Case Studies | MITRE ATLAS — MITRE — current (release referenced in excerpts up to 2026.10) — https://atlas.mitre.org/studies — ATLAS (AI threat) knowledge base (access: search excerpt)

- ATLAS documents attacks on production AI/ML systems as case studies (AML.CS####), each step mapped to techniques/tactics; "Attacks on machine learning (ML) systems are being developed and released with increased regularity ... attacks are increasingly observed on production systems."
- Case studies relevant to an organization using AI services/agents: AML.CS0035 "Data Exfiltration from Slack AI via Indirect Prompt Injection" (exercise, PromptArmor, 20 August 2024) — indirect prompt injection into a RAG index → exfiltration of an API key via rendered link; AML.CS0030 "LLMjacking: Stolen Cloud Credentials Used to Access Cloud LLM Services" (incident); AML.CS0023 "ShadowRay" (incident) — Ray clusters "actively exploited for at least seven months ... value of the compromised machines to be nearly 1 billion USD"; AML.CS0042 "SesameOp" — backdoor abusing the OpenAI Assistants API as covert C2; AML.CS0053 poisoned MCP server email exfiltration (incident); AML.CS0041 "Rules File Backdoor: Supply Chain Attack on AI Coding Assistants" (exercise).
- Technique IDs evidenced in the excerpts: AML.T0051.001 LLM Prompt Injection: Indirect, AML.T0070 RAG Poisoning, AML.T0082 RAG Credential Harvesting, AML.T0077 LLM Response Rendering, AML.T0053 AI Agent Tool Invocation, AML.T0086 Exfiltration via AI Agent Tool Invocation, AML.T0010 Supply Chain Compromise, AML.T0012 Valid Accounts.

### [20] Wet van 8 juli 2026 ... (Cyberbeveiligingswet), Staatsblad 2026, 187 — Government of the Netherlands (Ministry of Justice and Security) — signed 08-07-2026, published 10-07-2026 — https://zoek.officielebekendmakingen.nl/stb-2026-187 — national law (NIS2 implementation) (access: search excerpt)

- Official title: "Wet van 8 juli 2026, houdende regels ter implementatie van Richtlijn (EU) 2022/2555 ... (Cyberbeveiligingswet)" — the Dutch implementation of the NIS2 Directive (EU) 2022/2555. Parliamentary dossier 36764.
- Article 11: "Bij regeling of besluit van Onze Minister van Onderwijs, Cultuur en Wetenschap ... kan een instelling voor hoger onderwijs ... als essentiële entiteit worden aangewezen" — higher education institutions can be designated as essential (or, via article 12/13, important) entities under the Cbw.
- The law distinguishes "essentiële entiteiten" (proactive/ex-ante supervision) and "belangrijke entiteiten" (reactive/ex-post supervision).

### [21] Cyberbeveiligingswet: het hoger onderwijs zet al stappen — Dutch Inspectorate of Education — 05-11-2026 — https://www.onderwijsinspectie.nl/actueel/nieuws/2026/11/05/cyberbeveiligingswet-het-hoger-onderwijs-zet-al-stappen — regulator news (access: search excerpt)

- "De minister van Onderwijs, Cultuur en Wetenschap heeft in 2025 ... besloten om de bekostigde universiteiten en hogescholen aan te wijzen als 'belangrijke entiteiten'" (designated funded universities and universities of applied sciences as important entities under the Cbw; laid down in the "Cyberbeveiligingsregeling hoger onderwijs").
- "Inmiddels hebben al 44 van de (in totaal) 54 bekostigde universiteiten en hogescholen dat gedaan" — 44 of 54 funded institutions had already registered in the NCSC portal (as of Nov 2026).
- Three obligations for higher education under the Cbw: "Een registratieplicht: de instelling registreert zich bij het NCSC; een meldplicht: de instelling meldt significante cyberincidenten; een zorgplicht: de instelling neemt passende maatregelen om haar systemen en informatie te beveiligen." Primary/secondary education and MBO do not fall under the law.
- Corroborating parliamentary document (same search result set, https://zoek.officielebekendmakingen.nl/kst-26643-1535.html): all funded higher-education institutions are designated as "belangrijke entiteiten" with "uitsluitend extern toezicht achteraf (ex-post)".

### [22] CISA Adds 10 Known Exploited Vulnerabilities to Catalog — CISA — 18-12-2026 — https://cisa.gov/news-events/alerts/2026/12/18/cisa-adds-10-known-exploited-vulnerabilities-catalog — US agency KEV alert (access: search excerpt)

- CISA added 10 vulnerabilities to the KEV Catalog "based on evidence of active exploitation", including 8 Mitel MiCollab vulnerabilities (SQL injection, OS command injection, unrestricted upload, hard-coded credentials, privilege escalation) and 2 Acronis Backup vulnerabilities (improper authorization, OS command injection). Catalog: https://cisa.gov/known-exploited-vulnerabilities-catalog.
- Third-party analyses of the KEV feed from the same search (stingrai.io, computed from the official KEV JSON feed, catalog version 2026.11.30): catalog held 1,810 entries on 30 November 2026; 326 added Jan–Nov 2026 (vs 225 same window 2025, 245 total 2025); 20.0% of entries flagged for known ransomware campaign use; median lag CVE-publication-to-KEV-listing in 2026 was 11 days. (Third-party figures — the official catalog count was not opened directly; see Gaps.)

---

## Gaps (looked for, could not find or confirm)

- **Fox-IT "Project Fontana" full report**: only UM's published response containing the Fox-IT management summary is publicly available; the full forensic report itself was not found open-access. Fox-IT's exact evidence for the TA505/Grace-RAT attribution (beyond the Observant quote) is not public.
- **Ransom amount discrepancy**: Observant says "exactly 197 thousand euro, thirty bitcoins" [2]; Reuters headline says "200,000 euros" [3]. Both recorded; the precise bitcoin-denominated amount (30 BTC) is consistent across both.
- **Total incident cost beyond the ransom** (forensics, rebuild, lost research time): UM explicitly declined to itemise it ("premature", [2]); no public figure found.
- **Whether data was actually exfiltrated in the 2019 attack**: Fox-IT found no traces of data collection beyond network topology/credentials but could not exclude it ([1], [4]) — still unresolved publicly.
- **Reuters full text**: direct fetch returned HTTP 403; facts cited from the search excerpt only.
- **CISA KEV catalog page and NVD directly**: HTML fetches were rate-limited this session; KEV figures other than the 18 Dec 2026 alert rely on third-party analyses of the official JSON feed (stingrai.io: 1,810 entries at 2026.11.30; other trackers give 1,825/1,853/1,790 at nearby dates — counts differ by snapshot date, treat as ~1,800). UNVERIFIED against cisa.gov directly.
- **NIS2/Cbw entry-into-force date**: a law-firm alert (twobirds.com, search excerpt) states the Cbw is "expected to enter into force on 15 August 2026", but the official Staatsblad excerpt [20] I saw does not state the in-force date — UNVERIFIED.
- **UM's current (2026) security stack**: Carbon Black EDR + Fox-IT 24/7 monitoring were documented for 2020 [4]; current tooling, SOC arrangement, and whether UM now uses SURFsoc are not publicly confirmed.
- **UM-specific nation-state targeting**: AIVD's December 2020 disruption of "Russische spionageactiviteiten bij hoger onderwijsinstellingen" is mentioned in the SURF Cyberdreigingsbeeld 2020-2021 (surf.nl/files/2021-02/surf-cyberdreigingsbeeld-2020-2021.pdf, search excerpt) but does not name UM; Iranian state hackers targeting Dutch higher education are mentioned generally in [4], not UM specifically. No public source confirms UM itself as a named nation-state target. UNVERIFIED for UM specifically.
- **2026 UM Canvas data impact**: final scope of compromised UM data in the Canvas/ShinyHunters incident (beyond "no sensitive data stolen" per supplier statement [8], possibly an email address list [6]) not publicly resolved.
- **Recent sector incident numbers for the Netherlands specifically** (e.g., NCSC annual incident statistics for education): not found in an openable published form this session; the 2026-era Dutch picture is covered indirectly via SURF [10] and the Inspectorate [21].
- **MITRE ATT&CK Enterprise matrix version number** used by attack.mitre.org at access time: the G0092 page states "Version: 3.0 Created: 28 May 2019 Last Modified: 31 July 2026" but the current Enterprise matrix release version was not confirmed.
