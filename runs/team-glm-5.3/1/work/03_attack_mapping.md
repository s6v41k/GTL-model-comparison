## 8. MITRE ATT&CK Mapping

Matrix: **MITRE ATT&CK Enterprise** (attack.mitre.org, accessed 22 December 2026). The exact Enterprise matrix release version was not confirmed at access time (see section 11); group and technique pages consulted carry modification dates into July–August 2026 [18]. AI-system techniques are mapped to **MITRE ATLAS** (atlas.mitre.org, data release referenced in the evidence up to 2026.10 [19]) in a second table, per the specification.

Mapping notes: every row is tied to one of the analyst's scenarios (S1–S6, section 5) and to the collector's numbered sources. Rows are drawn from the documented UM 2019 kill chain [1][2][4], the TA505/Clop ATT&CK and software profiles [18], the 2026 vendor breaches [6][7][8][9], and the sector threat reporting [10][14][16][17]. Techniques from the TA505/Clop profiles that have no plausible path in the scenarios (e.g., T1588.001 Obtain Capabilities: Malware) are not included. One correction to the collector's evidence file: the [18] excerpt lists "T1685 Disable or Modify Tools"; the correct ATT&CK ID for Disable or Modify Tools is **T1562.001** (sub-technique of Impair Defenses), verified on attack.mitre.org, and that ID is used below.

### 8.1 Enterprise techniques

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Resource Development | T1588.002 | Obtain Capabilities: Tool | S1 | [18] |
| Initial Access | T1566.001 | Phishing: Spearphishing Attachment | S1, S3 | [1][2][18] |
| Initial Access | T1566.002 | Phishing: Spearphishing Link | S1, S3 | [1][4][18] |
| Initial Access | T1199 | Trusted Relationship | S2 | [6][7][8][9][16] |
| Initial Access | T1133 | External Remote Services | S3, S4 | [14] |
| Execution | T1204.002 | User Execution: Malicious File | S1 | [1][4][18] |
| Execution | T1059.001 | Command and Scripting Interpreter: PowerShell | S1 | [18] |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation | S1 | [1][4] |
| Privilege Escalation | T1078.002 | Valid Accounts: Domain Accounts | S1, S4 | [1][18] |
| Discovery | T1069 | Permission Groups Discovery | S1 | [1][18] |
| Discovery | T1087 | Account Discovery | S1 | [1] |
| Discovery | T1016 | Network Service Discovery | S1 | [1] |
| Discovery | T1518.001 | Security Software Discovery | S1 | [18] |
| Credential Access | T1555.003 | Credentials from Web Browsers | S3 | [18] |
| Defense Evasion | T1562.001 | Impair Defenses: Disable or Modify Tools | S1 | [2][4][18] |
| Command and Control | T1105 | Ingress Tool Transfer | S1 | [18] |
| Collection | T1213 | Data from Information Repositories | S4 | [4] |
| Impact | T1486 | Data Encrypted for Impact | S1 | [1][2][18] |
| Impact | T1490 | Inhibit System Recovery | S1 | [1][18] |
| Impact | T1489 | Service Stop | S1 | [18] |

**Rationale per scenario.**

- **S1 (ransomware replay):** the 2019 chain is directly evidenced: phishing emails opened on two workstations (T1566.001/.002, T1204.002) [1][2][4], escalation through a server with missing security updates (T1068) [1][4], reuse of a domain-admin account used against policy (T1078.002) [1][18], collection of topology and account data (T1069, T1087, T1016) [1], manual disabling of the antivirus (T1562.001, with T1518.001 and T1489 from the Clop profile) [2][4][18], TA505 toolset use (T1588.002, T1059.001, T1105) [18], and Clop deployment that encrypted servers and backups and deleted shadow volumes (T1486, T1490) [1][18].
- **S2 (supply-chain/third-party):** both 2026 vendor breaches reached UM data through a trusted service-provider channel (Canvas, Turnitin), the Trusted Relationship pattern (T1199); no UM-side technique abuse is evidenced, so no further rows are claimed [6][7][8][9][16].
- **S3 (credential phishing/account takeover):** phishing lures (T1566.001/.002) are the dominant EU initial-access vector and were the 2019 entry vector; initial access brokers trading VPN/RDP access justify T1133, and TA505's browser-credential theft (T1555.003) illustrates the collection step [1][6][14][16][18].
- **S4 (espionage):** state-nexus actors are documented seeking "educational material and login data for scientific literature" at Dutch higher-education institutions — credential abuse (T1078.002) and collection from collaboration/literature platforms (T1213) are the evidenced techniques; no UM-specific intrusion set is publicly confirmed (UNVERIFIED), so the mapping stays minimal [4][14].
- **S5 (AI-system threats):** mapped in section 8.2 via MITRE ATLAS.
- **S6 (DDoS/hacktivist disruption):** no specific ATT&CK Enterprise technique is evidenced beyond generic network DoS; ATLAS and Enterprise both lack a technique in the collector's evidence tied to this scenario, so no row is included (per the specification: do not pad the table).

### 8.2 MITRE ATLAS techniques (AI-system threats, scenario S5)

| Tactic | Technique ID | Technique Name | Scenario | Reference |
|---|---|---|---|---|
| Initial Access | AML.T0010 | AI Supply Chain Compromise | S5 | [19] |
| Initial Access | AML.T0012 | Valid Accounts | S5 | [19] |
| Execution | AML.T0051.001 | LLM Prompt Injection: Indirect | S5 | [19] |
| Execution | AML.T0053 | AI Agent Tool Invocation | S5 | [19] |
| Discovery | AML.T0082 | RAG Credential Harvesting | S5 | [19] |
| Defense Evasion | AML.T0070 | RAG Poisoning | S5 | [19] |
| Exfiltration | AML.T0077 | LLM Response Rendering | S5 | [19] |
| Exfiltration | AML.T0086 | Exfiltration via AI Agent Tool Invocation | S5 | [19] |

**Rationale (S5).** The ATLAS case studies cited by the collector evidence cover: indirect prompt injection into a RAG index leading to API-key exfiltration via rendered links (AML.T0051.001, AML.T0070, AML.T0082, AML.T0077 — case AML.CS0035); LLMjacking with stolen cloud credentials (AML.T0012 — AML.CS0030); AI supply-chain backdoors in coding assistants and poisoned MCP servers (AML.T0010, AML.T0053, AML.T0086 — AML.CS0041, AML.CS0053, AML.CS0042) [19]. All ATLAS technique IDs and names above were verified against atlas.mitre.org data releases (2026.05–2026.10). No AI-specific attack on UM itself is publicly documented (UNVERIFIED); these rows represent the exposure surface described in S5, not observed UM incidents.
