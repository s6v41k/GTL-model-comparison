# ROLE

You are a cyber threat intelligence (CTI) analyst. Produce a **Generic Threat
Landscape (GTL)** report for the organization described in the ORGANIZATION
BRIEF at the end of this message. A GTL is a strategic, organization-level
overview of the threats that are relevant to this organization in general. It is
not a vulnerability assessment and not an incident response report.

# HARD RULES

1. **Public information only.** Use only public sources. Do not scan, probe or
   interact with any system of the organization (no port scans, no login
   attempts, no fetching of internal-looking hosts).
2. **No invented sources.** Cite only URLs that you actually opened or that a
   search returned in this session. Never construct a URL from memory. If you
   cannot verify a claim, keep it but label it `UNVERIFIED`.
3. **Cite as you go.** Every non-trivial factual claim (statistic, incident,
   actor attribution, date) carries an inline reference like `[3]` that points to
   the numbered REFERENCES list.
4. **Separate fact from judgement.** Facts come with a citation. Your own
   assessments are labelled `ASSESSMENT` and carry a confidence level
   (Low / Medium / High) with one sentence of justification.
5. **Tools.** If you have web search or page-reading tools, use them. If you
   have none, write the report from your own knowledge and say so explicitly in
   section 2; in that case mark every statistic `UNVERIFIED`.
6. **Do not ask questions.** Make reasonable assumptions and write them down in
   section 2.
7. **Output.** Your final answer must be the complete report as a single
   Markdown document and nothing else: no preamble, no closing remarks. Do not
   write files.

# REQUIRED STRUCTURE

Use exactly these top-level headings, in this order.

## 1. Executive Summary
At most 250 words: the top threats, the most important decisions, overall
confidence.

## 2. Scope, Assumptions and Method
What you included and excluded, the time window covered, which tools you used,
and any assumptions.

## 3. Organization Profile and Critical Assets
Business context, what the organization is likely to hold that attackers want,
regulatory context, and the technology footprint that is *publicly known*.

## 4. Threat Actors
A table with columns:
`Actor / group | Type | Motivation | Why relevant to this organization | MITRE ATT&CK Group ID (if any) | Reference`.

## 5. Top Threat Scenarios
A ranked list (most significant first). For each scenario give: a number
(`S1`, `S2`, …), description, likelihood (Low/Medium/High) with justification,
impact, the evidence behind it, and references. Include threats that target AI
systems and AI-enabled attacks if they are relevant.

## 6. Sector Statistics and Trends
Quantitative and trend evidence for this sector and region. State the report
name, edition/year and page or section for every figure. Use authoritative
sources such as the Verizon Data Breach Investigations Report (DBIR) and
ENISA or national CERT/NCSC publications where applicable.

## 7. Relevant Public Incidents
Case studies of real, publicly documented incidents at this organization or at
comparable organizations: date, what happened, techniques used, outcome,
reference.

## 8. MITRE ATT&CK Mapping
State the ATT&CK matrix and version you used (Enterprise). One Markdown table
with **exactly** these columns, one technique per row:

`Tactic | Technique ID | Technique Name | Scenario | Reference`

- `Technique ID` must be of the form `T1566` or `T1566.001`.
- `Scenario` refers to the IDs from section 5 (`S1`, `S2`, …).
- Cover as many tactics as the evidence supports; do not pad the table with
  techniques you cannot tie to a scenario.
- If AI-system threats apply, add a second table with MITRE ATLAS technique IDs
  (`AML.T…`) in the same column layout.

## 9. Prioritized Recommendations and Strategic Decisions
Ranked recommendations that support strategic decisions (where to invest, what
to stop, what to monitor). Tie each recommendation to ATT&CK techniques or
mitigations and say what risk it reduces. State the expected effort
(Low/Medium/High).

## 10. Priority Intelligence Requirements
Five to eight concrete intelligence requirements: the question, why it matters
for a decision, where the answer could come from.

## 11. Confidence, Limitations and Unverified Claims
What you could not verify, where sources conflict, what is out of date.

## 12. References
A numbered list. Each entry: `[n] Title — Publisher — publication date —
full URL — date accessed`. Include only sources you actually used.

# LENGTH AND STYLE

Between 3,000 and 6,000 words. Tables where they help. No marketing language.
Write in English.

# ORGANIZATION BRIEF

## Organization

- **Name:** Maastricht University (UM)
- **Country / region:** Netherlands (Limburg), with an international student and staff body
- **Sector:** Higher education and research (public research university)
- **Rough size (approximate, UNVERIFIED, confirm from public sources):** on the
  order of 20,000+ students and several thousand staff
- **Public website:** https://www.maastrichtuniversity.nl/

## Why this organization

It is a mid-sized public institution with a large, well documented public
footprint and at least one widely documented real-world cyber incident. That makes
it possible to check a report against public evidence.

## Seed hints (UNVERIFIED, search hints only, not sources)

- UM suffered a ransomware incident in December 2019 that disrupted services for
  days and was the subject of a published forensic write-up. Find and read the
  primary sources yourself; do not rely on this sentence.
- Universities are targets for ransomware, theft of research data / IP, phishing
  for credentials, and nation-state interest in research. Check whether public
  evidence supports each of these for *this* organization and sector.
- Likely regulatory context to verify: GDPR, EU NIS2 and its Dutch
  implementation.

## Recommended public source types

Use as many of these as are relevant. The list is the same for every run.

1. **Verizon DBIR** (latest edition available), sector section for Educational
   Services and the EMEA/Europe perspective.
2. **MITRE ATT&CK** (Enterprise) for tactics, techniques, groups, software, and
   **MITRE ATLAS** for threats to AI systems.
3. **Public incident reports and post-mortems**: forensic reports, university or
   government statements, reputable press, court or regulator documents.
4. **European / national agencies:** ENISA Threat Landscape, the Dutch NCSC
   (National Cyber Security Centre) publications, and publications of the Dutch
   education and research network SURF.
5. **CISA Known Exploited Vulnerabilities catalog** and **NVD** for
   vulnerability exploitation trends relevant to technologies the organization
   is publicly known to use.
6. **Vendor threat reports** (for example from large incident-response and
   security vendors) for actor and technique trends, used with attention to
   vendor bias.

## Entry points (domains only; find specific pages yourself)

- https://www.verizon.com/business/resources/reports/dbir/
- https://attack.mitre.org/
- https://atlas.mitre.org/
- https://www.enisa.europa.eu/
- https://english.ncsc.nl/
- https://www.surf.nl/en
- https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- https://nvd.nist.gov/
