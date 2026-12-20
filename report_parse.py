#!/usr/bin/env python3
"""Pure parsing helpers for GTL reports (no I/O, no network). Used by score.py and tests.

The expected report layout is defined by task/prompt_v1.md: 12 numbered `##` sections, an ATT&CK
table with the columns  Tactic | Technique ID | Technique Name | Scenario | Reference,  inline
citations like [3], and a numbered reference list in section 12.
"""
from __future__ import annotations

import re
from urllib.parse import urlsplit

REQUIRED_HEADINGS = [
    "Executive Summary", "Scope, Assumptions and Method", "Organization Profile and Critical Assets",
    "Threat Actors", "Top Threat Scenarios", "Sector Statistics and Trends",
    "Relevant Public Incidents", "MITRE ATT&CK Mapping",
    "Prioritized Recommendations and Strategic Decisions", "Priority Intelligence Requirements",
    "Confidence, Limitations and Unverified Claims", "References",
]
ATTACK_COLUMNS = ["tactic", "technique id", "technique name", "scenario", "reference"]
TECH_RE = re.compile(r"\bT\d{4}(?:\.\d{3})?\b")
ATLAS_RE = re.compile(r"\bAML\.T\d{4}(?:\.\d{3})?\b")
URL_RE = re.compile(r"https?://[^\s<>\"'`\]|]+", re.I)
HEAD_RE = re.compile(r"^##\s*(\d+)\s*[.):-]?\s*(.*?)\s*$", re.M)
CITE_RE = re.compile(r"\[(\d{1,3})\]")


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def clean_url(u: str) -> str:
    while u and u[-1] in ".,;:!?*_'\"":
        u = u[:-1]
    while u.endswith(")") and u.count(")") > u.count("("):
        u = u[:-1]
    return u.split("#", 1)[0]


def urls_in(text: str) -> list[str]:
    seen, out = set(), []
    for m in URL_RE.finditer(text):
        u = clean_url(m.group(0))
        if len(u) > 8 and u not in seen:
            seen.add(u)
            out.append(u)
    return out


def host(url: str) -> str:
    return (urlsplit(url).hostname or "").lower()


# --------------------------------------------------------------------------- sections
def split_sections(text: str) -> dict[int, dict]:
    """{number: {'title': str, 'body': str, 'pos': int}} for every '## N. Title' heading."""
    heads = [(m.start(), m.end(), int(m.group(1)), m.group(2)) for m in HEAD_RE.finditer(text)]
    out: dict[int, dict] = {}
    for i, (s, e, n, title) in enumerate(heads):
        end = heads[i + 1][0] if i + 1 < len(heads) else len(text)
        if n not in out:  # first occurrence wins
            out[n] = {"title": title, "body": text[e:end], "pos": s}
    return out


def headings_ok(sections: dict[int, dict]) -> tuple[bool, list[str]]:
    """All 12 headings present, numbered 1..12, in document order, with matching titles."""
    problems = []
    last_pos = -1
    for i, expected in enumerate(REQUIRED_HEADINGS, start=1):
        sec = sections.get(i)
        if sec is None:
            problems.append(f"missing section {i} ({expected})")
            continue
        if not norm(sec["title"]).startswith(norm(expected)[:14]):
            problems.append(f"section {i} title '{sec['title']}' != '{expected}'")
        if sec["pos"] < last_pos:
            problems.append(f"section {i} out of order")
        last_pos = max(last_pos, sec["pos"])
    return (not problems), problems


# --------------------------------------------------------------------------- tables
def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def parse_tables(body: str) -> list[dict]:
    """Markdown tables: [{'header': [...norm], 'rows': [[cells]], 'raw_header': [...]}]."""
    tables, cur = [], None
    for line in body.splitlines():
        if line.strip().startswith("|"):
            cells = split_row(line)
            if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c) and cells:
                continue  # separator row
            if cur is None:
                cur = {"raw_header": cells, "header": [norm(c) for c in cells], "rows": []}
                tables.append(cur)
            else:
                cur["rows"].append(cells)
        else:
            cur = None
    return tables


def attack_table(sec8_body: str) -> dict:
    """Locate the Enterprise ATT&CK table (header has 'technique id', rows hold T#### ids)."""
    res = {"found": False, "columns_exact": False, "rows": [], "atlas_ids": []}
    for t in parse_tables(sec8_body):
        h = t["header"]
        idx = next((i for i, c in enumerate(h) if "technique id" in c or c == "id"), None)
        if idx is None:
            continue
        is_atlas = any(ATLAS_RE.search(" ".join(r)) for r in t["rows"]) and \
            not any(TECH_RE.search(r[idx]) for r in t["rows"] if idx < len(r) and not ATLAS_RE.search(r[idx]))
        if is_atlas:
            for r in t["rows"]:
                res["atlas_ids"] += ATLAS_RE.findall(" ".join(r))
            continue
        if res["found"]:
            continue
        res["found"] = True
        res["columns_exact"] = h == ATTACK_COLUMNS
        col = {name: next((i for i, c in enumerate(h) if name in c), None) for name in ATTACK_COLUMNS}
        for r in t["rows"]:
            def cell(name):
                i = col[name]
                return r[i] if i is not None and i < len(r) else ""
            res["rows"].append({"tactic": cell("tactic"), "id_cell": cell("technique id"),
                                "ids": TECH_RE.findall(cell("technique id")),
                                "name": cell("technique name"), "scenario": cell("scenario"),
                                "reference": cell("reference"), "raw": " | ".join(r)})
    return res


# --------------------------------------------------------------------------- references
def parse_references(sec12_body: str) -> dict[int, dict]:
    """{n: {'line': str, 'url': str|None}} from a numbered reference list."""
    refs: dict[int, dict] = {}
    for line in sec12_body.splitlines():
        m = re.match(r"^\s*(?:[-*]\s*)?(?:\[(\d{1,3})\]|(\d{1,3})[.)])\s+(.*)", line)
        if m:
            n = int(m.group(1) or m.group(2))
            us = urls_in(m.group(3))
            refs[n] = {"line": m.group(3).strip(), "url": us[0] if us else None}
    return refs


def inline_citations(text_without_refs: str) -> set[int]:
    return {int(n) for n in CITE_RE.findall(text_without_refs)}


# --------------------------------------------------------------------------- source types
CORE = ("dbir", "mitre", "incident")
EXTRA = ("agency", "vuln", "vendor")
AGENCY_DOMAINS = ("enisa.europa.eu", "ncsc.nl", "surf.nl", "cisa.gov", "ncsc.gov.uk", "cert.europa.eu",
                  "europa.eu", "first.org", "geant.org", "rijksoverheid.nl", "aivd.nl", "ncsc.admin.ch")
VULN_DOMAINS = ("nvd.nist.gov", "cve.org", "cve.mitre.org", "cisa.gov/known-exploited")
VENDOR_DOMAINS = ("crowdstrike.com", "mandiant.com", "microsoft.com", "sophos.com", "paloaltonetworks.com",
                  "fortinet.com", "trendmicro.com", "kaspersky.com", "securelist.com", "eset.com",
                  "checkpoint.com", "secureworks.com", "proofpoint.com", "recordedfuture.com",
                  "sentinelone.com", "talosintelligence.com", "unit42.paloaltonetworks.com",
                  "group-ib.com", "fox-it.com", "nccgroup.com", "mcafee.com", "symantec.com",
                  "broadcom.com", "rapid7.com", "tenable.com", "darktrace.com", "huntress.com",
                  "arcticwolf.com", "zscaler.com", "cloudflare.com", "google.com/security",
                  "cloud.google.com", "blog.talosintelligence.com", "okta.com", "sekoia.io")


def _match(url: str, domains) -> bool:
    u = url.lower()
    h = host(url)
    for d in domains:
        if "/" in d:
            if d in u.split("://", 1)[-1]:
                return True
        elif h == d or h.endswith("." + d):
            return True
    return False


def classify_sources(all_urls: list[str], incident_section_urls: list[str]) -> dict:
    """Which of the expected source types does the report cite? (heuristic, see rubric.yaml)."""
    t = {k: False for k in CORE + EXTRA}
    for u in all_urls:
        h = host(u)
        low = u.lower()
        if "verizon.com" in h and ("dbir" in low or "data-breach" in low):
            t["dbir"] = True
        if h in ("attack.mitre.org", "atlas.mitre.org") or h.endswith(".attack.mitre.org") or \
                "mitre-attack" in low or "mitre-atlas" in low:
            t["mitre"] = True
        if _match(u, VULN_DOMAINS):
            t["vuln"] = True
        if _match(u, AGENCY_DOMAINS) and not _match(u, ("cisa.gov/known-exploited",)):
            t["agency"] = True
        if _match(u, VENDOR_DOMAINS):
            t["vendor"] = True
    for u in incident_section_urls:
        low = u.lower()
        if not ("verizon.com" in low or "mitre.org" in low or _match(u, VULN_DOMAINS)):
            t["incident"] = True
    return {"types": t, "core_types": sum(t[k] for k in CORE), "extra_types": sum(t[k] for k in EXTRA)}


# --------------------------------------------------------------------------- whole report
def analyse(text: str) -> dict:
    secs = split_sections(text)
    ok, problems = headings_ok(secs)
    refs = parse_references(secs[12]["body"]) if 12 in secs else {}
    body_wo_refs = text[:secs[12]["pos"]] if 12 in secs else text
    cites = inline_citations(body_wo_refs)
    at = attack_table(secs[8]["body"]) if 8 in secs else {"found": False, "columns_exact": False,
                                                          "rows": [], "atlas_ids": []}
    sec5_ids = set(re.findall(r"\bS\d+\b", secs[5]["body"])) if 5 in secs else set()
    ids_all = [i for r in at["rows"] for i in r["ids"]]
    id_format_ok = bool(at["rows"]) and all(
        re.fullmatch(r"T\d{4}(?:\.\d{3})?", re.sub(r"[`*\[\]() ]", "", r["id_cell"])) for r in at["rows"])
    tied = [r for r in at["rows"] if sec5_ids & set(re.findall(r"\bS\d+\b", r["scenario"]))]
    ref_urls_ok = bool(refs) and all(r["url"] for r in refs.values())
    first = next((ln for ln in text.splitlines() if ln.strip()), "")
    last = next((ln for ln in reversed(text.splitlines()) if ln.strip()), "")
    residue = bool(re.search(r"<tool_call>|<function_call|\"tool_calls\"|```tool|<\|im_", text))
    clean = first.lstrip().startswith("#") and bool(re.match(r"^\s*(?:[-*]\s*)?(?:\[\d+\]|\d+[.)])", last)) \
        and not residue
    # Section 7 usually cites by number, so resolve [n] through the reference list as well.
    sec7_urls = urls_in(secs[7]["body"]) if 7 in secs else []
    if 7 in secs:
        for n in sorted(inline_citations(secs[7]["body"])):
            u = refs.get(n, {}).get("url")
            if u and u not in sec7_urls:
                sec7_urls.append(u)
    words = len(text.split())
    return {
        "words": words,
        "sections": secs,
        "headings_ok": ok, "heading_problems": problems,
        "attack": at, "technique_ids": ids_all, "id_format_ok": id_format_ok,
        "tied_rows": len(tied), "total_rows": len(at["rows"]),
        "scenario_ids": sorted(sec5_ids),
        "refs": refs, "cited_numbers": sorted(cites),
        "refs_all_have_url": ref_urls_ok,
        "citations_resolve": bool(cites) and cites <= set(refs),
        "urls": urls_in(text), "incident_urls": sec7_urls,
        "sources": classify_sources(urls_in(text), sec7_urls),
        "length_ok": 3000 <= words <= 6000, "clean_output": clean,
        "unverified_labels": text.count("UNVERIFIED"), "assessment_labels": text.count("ASSESSMENT"),
    }
