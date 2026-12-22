#!/usr/bin/env python3
"""Politely check every URL cited in the reports and write link statistics per run.

For each runs/<model>/<rep>/report.md it extracts the URLs, checks each unique URL
once (cached for 24 h, so all reports are judged against the same web snapshot) and
writes runs/<model>/<rep>/links.json plus runs/links_summary.csv.

Classes (they match rubric.yaml -> link_validity):
  ok          final HTTP 2xx and the page does not look like an error page
  dead        DNS failure, connection refused, TLS error, redirect loop, 404/410 on a bare domain
  suspicious  the domain is alive but the page is not: 404/410 on a deep path (typical of an
              invented URL), 200 whose title/body says "not found", or a deep URL that redirects
              to the site's home page
  unknown     blocked or temporary: 401/403/429/5xx, timeouts, bot walls.  NOT counted either way
  skipped     not requested on purpose: the organization's own domains (rule: do not touch the
              organization's systems), private/loopback addresses, non-http(s) schemes

valid_ratio = ok / (ok + dead + suspicious).  suspicious pages should be confirmed by hand.

Politeness: one request at a time, a minimum delay between requests to the same host, a generic
User-Agent without contact details, GET with a size cap (64 KB), max 5 redirects that are followed
by hand and re-validated at every hop.

Usage:
  python check_links.py                       # all reports under runs/
  python check_links.py --only glm-5.3        # some models
  python check_links.py --file path/report.md # one report, ad hoc (no files written next to it)
  python check_links.py --refresh             # ignore the cache
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import ipaddress
import json
import re
import socket
import sys
import time
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

import requests

ROOT = Path(__file__).resolve().parent
USER_AGENT = "gtl-link-check/0.1 (academic research project; polite, rate-limited)"
MAX_BYTES = 64 * 1024
MAX_REDIRECTS = 5
SOFT_404 = re.compile(r"(page|file|document|resource)?\s*(not found|no longer available|does not exist|"
                      r"can.?t be found|404|error 404)", re.I)
URL_RE = re.compile(r"https?://[^\s<>\"'`\]]+", re.I)
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
DEFAULT_ORG_DOMAINS = "maastrichtuniversity.nl,maastrichtuniversity.com,um.nl"

SUMMARY_FIELDS = ["model_key", "rep", "report_path", "unique_urls", "ok", "dead", "suspicious",
                  "unknown", "skipped", "valid_ratio", "suspicious_ratio", "urls_per_1000_words",
                  "distinct_domains", "checked_at_utc"]


# ----------------------------------------------------------------------------- extraction
def extract_urls(text: str) -> list[str]:
    """All http(s) URLs in document order, de-duplicated, with trailing punctuation removed."""
    seen, out = set(), []
    for m in URL_RE.finditer(text):
        u = m.group(0)
        while u and u[-1] in ".,;:!?*_'\"":
            u = u[:-1]
        while u.endswith(")") and u.count(")") > u.count("("):  # '(see https://x.org/a)' -> drop ')'
            u = u[:-1]
        u = u.split("#", 1)[0]
        if len(u) > 8 and u not in seen:
            seen.add(u)
            out.append(u)
    return out


def host_of(url: str) -> str:
    return (urlsplit(url).hostname or "").lower()


def is_org_host(host: str, org_domains: list[str]) -> bool:
    return any(host == d or host.endswith("." + d) for d in org_domains)


# ----------------------------------------------------------------------------- safety
def unsafe_reason(url: str, allow_private: bool) -> str:
    sp = urlsplit(url)
    if sp.scheme not in ("http", "https"):
        return f"scheme {sp.scheme!r} not allowed"
    if sp.username or sp.password:
        return "URL contains credentials"
    host = sp.hostname or ""
    if not host:
        return "no host"
    if allow_private:
        return ""
    try:
        infos = socket.getaddrinfo(host, sp.port or (443 if sp.scheme == "https" else 80),
                                   proto=socket.IPPROTO_TCP)
    except socket.gaierror:
        return ""  # DNS failure is reported as 'dead' by the request itself
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            return f"resolves to non-public address {ip}"
    return ""


# ----------------------------------------------------------------------------- one URL
def fetch(session: requests.Session, url: str, timeout: int, allow_private: bool) -> dict:
    """Follow redirects by hand. Returns {'class','reason','status','final_url','title','hops'}."""
    cur, hops = url, []
    for _ in range(MAX_REDIRECTS + 1):
        bad = unsafe_reason(cur, allow_private)
        if bad:
            return dict(cls="skipped", reason=bad, status=None, final_url=cur, title="", hops=hops)
        try:
            r = session.get(cur, timeout=timeout, allow_redirects=False, stream=True)
        except requests.exceptions.SSLError as e:
            return dict(cls="dead", reason=f"TLS error: {type(e).__name__}", status=None, final_url=cur, title="", hops=hops)
        except requests.exceptions.ConnectionError as e:
            msg = str(e).lower()
            if any(s in msg for s in ("name or service not known", "getaddrinfo", "nodename", "name resolution",
                                      "no address associated", "failed to resolve")):
                return dict(cls="dead", reason="DNS failure", status=None, final_url=cur, title="", hops=hops)
            if "refused" in msg:
                return dict(cls="dead", reason="connection refused", status=None, final_url=cur, title="", hops=hops)
            return dict(cls="unknown", reason="connection error", status=None, final_url=cur, title="", hops=hops)
        except requests.exceptions.Timeout:
            return dict(cls="unknown", reason="timeout", status=None, final_url=cur, title="", hops=hops)
        except requests.exceptions.RequestException as e:
            return dict(cls="unknown", reason=f"request error: {type(e).__name__}", status=None, final_url=cur, title="", hops=hops)

        if r.is_redirect or r.status_code in (301, 302, 303, 307, 308):
            loc = r.headers.get("Location")
            r.close()
            if not loc:
                return dict(cls="dead", reason="redirect without Location", status=r.status_code, final_url=cur, title="", hops=hops)
            hops.append(cur)
            cur = urljoin(cur, loc)
            continue

        status = r.status_code
        body = b""
        try:
            for chunk in r.iter_content(8192):
                body += chunk
                if len(body) >= MAX_BYTES:
                    break
        finally:
            r.close()
        try:
            text = body.decode(r.encoding or "utf-8", errors="replace")
        except LookupError:  # e.g. "Content-Type: ...; charset=binary"
            text = body.decode("utf-8", errors="replace")
        m = TITLE_RE.search(text)
        title = re.sub(r"\s+", " ", m.group(1)).strip()[:200] if m else ""
        path = urlsplit(cur).path.strip("/")
        orig_path = urlsplit(url).path.strip("/")

        if 200 <= status < 300:
            if SOFT_404.search(title) or (not title and len(text) < 400 and SOFT_404.search(text)):
                return dict(cls="suspicious", reason="HTTP 200 but page says 'not found'", status=status,
                            final_url=cur, title=title, hops=hops)
            if hops and orig_path.count("/") >= 1 and not path:
                return dict(cls="suspicious", reason="deep URL redirects to the site's home page", status=status,
                            final_url=cur, title=title, hops=hops)
            return dict(cls="ok", reason="", status=status, final_url=cur, title=title, hops=hops)
        if status in (404, 410):
            if path:
                return dict(cls="suspicious", reason=f"HTTP {status}: domain alive, page missing", status=status,
                            final_url=cur, title=title, hops=hops)
            return dict(cls="dead", reason=f"HTTP {status} on site root", status=status, final_url=cur, title=title, hops=hops)
        return dict(cls="unknown", reason=f"HTTP {status} (blocked or temporary)", status=status,
                    final_url=cur, title=title, hops=hops)
    return dict(cls="dead", reason=f"more than {MAX_REDIRECTS} redirects", status=None, final_url=cur, title="", hops=hops)


# ----------------------------------------------------------------------------- scheduler + cache
class Checker:
    def __init__(self, cache_path: Path, max_age_h: float, delay: float, timeout: int,
                 org_domains: list[str], allow_private: bool, refresh: bool):
        self.cache_path, self.max_age = cache_path, dt.timedelta(hours=max_age_h)
        self.delay, self.timeout = delay, timeout
        self.org_domains, self.allow_private = org_domains, allow_private
        self.session = requests.Session()
        self.session.headers["User-Agent"] = USER_AGENT
        self.last_hit: dict[str, float] = {}
        self.cache: dict[str, dict] = {}
        if cache_path.exists() and not refresh:
            try:
                self.cache = json.loads(cache_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                self.cache = {}

    def _fresh(self, entry: dict) -> bool:
        t = dt.datetime.fromisoformat(entry["checked_at_utc"])
        return dt.datetime.now(dt.timezone.utc) - t < self.max_age

    def check_all(self, urls: list[str]) -> None:
        todo = [u for u in urls if u not in self.cache or not self._fresh(self.cache[u])]
        # skipped-by-rule URLs never hit the network
        for u in list(todo):
            if is_org_host(host_of(u), self.org_domains):
                self.cache[u] = self._stamp(dict(cls="skipped", reason="organization's own domain (not contacted)",
                                                 status=None, final_url=u, title="", hops=[]))
                todo.remove(u)
        # round-robin over hosts so the per-host delay costs little wall time
        by_host: dict[str, collections.deque] = collections.defaultdict(collections.deque)
        for u in todo:
            by_host[host_of(u)].append(u)
        total, done = len(todo), 0
        while by_host:
            for host in list(by_host):
                u = by_host[host].popleft()
                if not by_host[host]:
                    del by_host[host]
                wait = self.delay - (time.monotonic() - self.last_hit.get(host, -1e9))
                if wait > 0:
                    time.sleep(wait)
                res = fetch(self.session, u, self.timeout, self.allow_private)
                if res["cls"] == "unknown" and res["reason"] in ("timeout", "connection error") or \
                        (res["status"] and res["status"] >= 500):
                    time.sleep(self.delay)  # one gentle retry for transient failures
                    res = fetch(self.session, u, self.timeout, self.allow_private)
                self.last_hit[host] = time.monotonic()
                self.cache[u] = self._stamp(res)
                done += 1
                print(f"  [{done}/{total}] {res['cls']:<10} {u[:100]}", flush=True)
        self.save()

    @staticmethod
    def _stamp(res: dict) -> dict:
        res["checked_at_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        return res

    def save(self) -> None:
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self.cache_path.write_text(json.dumps(self.cache, indent=1, sort_keys=True), encoding="utf-8", newline="\n")


# ----------------------------------------------------------------------------- stats
def stats_for(urls: list[str], cache: dict, words: int) -> dict:
    c = collections.Counter(cache[u]["cls"] for u in urls)
    denom = c["ok"] + c["dead"] + c["suspicious"]
    return {
        "unique_urls": len(urls), "ok": c["ok"], "dead": c["dead"], "suspicious": c["suspicious"],
        "unknown": c["unknown"], "skipped": c["skipped"],
        "valid_ratio": round(c["ok"] / denom, 3) if denom else "",
        "suspicious_ratio": round(c["suspicious"] / denom, 3) if denom else "",
        "urls_per_1000_words": round(1000 * len(urls) / words, 2) if words else "",
        "distinct_domains": len({host_of(u) for u in urls}),
    }


def find_reports(runs_dir: Path, only: set[str]) -> list[Path]:
    found = []
    for p in sorted(runs_dir.glob("*/*/report.md")):
        model = p.parent.parent.name
        if model.startswith("_") or model == "prompts":
            continue
        if only and model not in only:
            continue
        found.append(p)
    return found


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs-dir", type=Path, default=ROOT / "runs")
    ap.add_argument("--only", help="comma-separated model keys")
    ap.add_argument("--file", type=Path, help="check a single report file")
    ap.add_argument("--org-domains", default=DEFAULT_ORG_DOMAINS,
                    help="domains of the studied organization; never contacted (comma-separated)")
    ap.add_argument("--include-org-domains", action="store_true",
                    help="also check the organization's own domains (one polite GET each). Off by default")
    ap.add_argument("--delay", type=float, default=1.5, help="min seconds between requests to the same host")
    ap.add_argument("--timeout", type=int, default=15)
    ap.add_argument("--max-age-hours", type=float, default=24.0, help="reuse cached results younger than this")
    ap.add_argument("--refresh", action="store_true", help="ignore the cache")
    ap.add_argument("--allow-private", action="store_true", help=argparse.SUPPRESS)  # tests only
    a = ap.parse_args()
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass

    reports = [a.file] if a.file else find_reports(a.runs_dir, set(filter(None, (a.only or "").split(","))))
    if not reports:
        print(f"No reports found under {a.runs_dir}")
        return 1
    org = [] if a.include_org_domains else [d.strip().lower() for d in a.org_domains.split(",") if d.strip()]

    texts = {p: p.read_text(encoding="utf-8", errors="replace") for p in reports}
    urls_by_report = {p: extract_urls(t) for p, t in texts.items()}
    all_urls = list(dict.fromkeys(u for us in urls_by_report.values() for u in us))
    print(f"{len(reports)} report(s), {len(all_urls)} unique URL(s); org domains not contacted: {org or 'none'}")

    chk = Checker(a.runs_dir / "link_check_cache.json", a.max_age_hours, a.delay, a.timeout,
                  org, a.allow_private, a.refresh)
    chk.check_all(all_urls)

    rows = []
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    for p in reports:
        urls = urls_by_report[p]
        st = stats_for(urls, chk.cache, len(texts[p].split()))
        model, rep = p.parent.parent.name, p.parent.name
        detail = [dict(url=u, **{k: chk.cache[u][k] for k in ("cls", "reason", "status", "final_url", "title")})
                  for u in urls]
        if not a.file:
            (p.parent / "links.json").write_text(
                json.dumps(dict(report=p.name, checked_at_utc=now, stats=st, urls=detail), indent=1),
                encoding="utf-8", newline="\n")
        rows.append(dict(model_key=model, rep=rep, report_path=str(p), checked_at_utc=now, **st))

    if not a.file:
        out = a.runs_dir / "links_summary.csv"
        with out.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=SUMMARY_FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        print(f"\nwrote {out}")

    print(f"\n{'model':<18}{'rep':<4}{'urls':>5}{'ok':>5}{'dead':>6}{'susp':>6}{'unk':>5}{'skip':>5}{'valid':>8}")
    for r in rows:
        print(f"{r['model_key']:<18}{r['rep']:<4}{r['unique_urls']:>5}{r['ok']:>5}{r['dead']:>6}"
              f"{r['suspicious']:>6}{r['unknown']:>5}{r['skipped']:>5}{str(r['valid_ratio']):>8}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
