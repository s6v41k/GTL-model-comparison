#!/usr/bin/env python3
"""Tests for check_links.py against a local HTTP server (no internet needed).

Run:  python tests/test_links.py
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import check_links as cl  # noqa: E402

HITS: list[str] = []


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):  # silence
        pass

    def do_GET(self):
        HITS.append(self.path)
        p = self.path
        if p == "/ok/page":
            self._send(200, "<html><title>Verizon DBIR</title>real content</html>")
        elif p == "/missing/deep/page":
            self._send(404, "<title>Not Found</title>")
        elif p == "/soft/page":
            self._send(200, "<html><title>Page not found</title></html>")
        elif p == "/moved/deep/page":
            self.send_response(302); self.send_header("Location", "/"); self.end_headers()
        elif p == "/":
            self._send(200, "<html><title>Home</title>welcome home, a regular landing page</html>")
        elif p == "/forbidden/page":
            self._send(403, "nope")
        elif p == "/loop":
            self.send_response(302); self.send_header("Location", "/loop"); self.end_headers()
        else:
            self._send(404, "x")

    def _send(self, code, body):
        b = body.encode()
        self.send_response(code); self.send_header("Content-Length", str(len(b))); self.end_headers()
        self.wfile.write(b)


def main() -> int:
    srv = HTTPServer(("127.0.0.1", 0), H)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{port}"
    res: list[tuple[str, bool]] = []

    def check(name, cond):
        res.append((name, bool(cond)))

    # extraction
    txt = ("See [DBIR](https://a.org/x/y) and (https://b.org/z). Also https://c.org/p. "
           "Dup https://a.org/x/y#frag; <https://d.org/q>, https://e.org/w).")
    check("extract: markdown, paren, punctuation, fragment, dedupe",
          cl.extract_urls(txt) == ["https://a.org/x/y", "https://b.org/z", "https://c.org/p",
                                   "https://d.org/q", "https://e.org/w"])

    # safety
    check("blocks loopback by default", "non-public" in cl.unsafe_reason("http://127.0.0.1:1/x", False))
    check("blocks file:// and credentials", cl.unsafe_reason("file:///etc/passwd", False) and
          cl.unsafe_reason("http://u:p@example.org/", False))

    with tempfile.TemporaryDirectory() as td:
        runs = Path(td) / "runs"
        d = runs / "glm-5.3" / "1"
        d.mkdir(parents=True)
        urls = [f"{base}/ok/page", f"{base}/missing/deep/page", f"{base}/soft/page",
                f"{base}/moved/deep/page", f"{base}/forbidden/page", f"{base}/loop",
                "http://nonexistent-host-xyz.invalid/page", "https://orgsite.example/incident"]
        (d / "report.md").write_text("# Report\n" + "\n".join(f"[{i}] {u}" for i, u in enumerate(urls)) + "\n",
                                     encoding="utf-8")

        # default: loopback is refused -> everything 'skipped' and NO request reaches the server
        HITS.clear()
        p = subprocess.run([sys.executable, "-I", str(ROOT / "check_links.py"), "--runs-dir", str(runs),
                            "--delay", "0", "--org-domains", "orgsite.example"], capture_output=True, text=True)
        check("default run never contacts loopback", p.returncode == 0 and not HITS)

        # now allow private (tests only)
        for f in runs.glob("link_check_cache.json"):
            f.write_text("{}", encoding="utf-8")
        t0 = time.time()
        p = subprocess.run([sys.executable, "-I", str(ROOT / "check_links.py"), "--runs-dir", str(runs),
                            "--delay", "0", "--allow-private", "--refresh", "--org-domains", "orgsite.example",
                            "--timeout", "5"], capture_output=True, text=True)
        out = p.stdout + p.stderr
        links = json.loads((d / "links.json").read_text(encoding="utf-8"))
        cls = {u["url"].replace(base, ""): u["cls"] for u in links["urls"]}
        check("ok page", cls["/ok/page"] == "ok")
        check("404 on deep path = suspicious", cls["/missing/deep/page"] == "suspicious")
        check("200 'not found' = suspicious", cls["/soft/page"] == "suspicious")
        check("redirect to home = suspicious", cls["/moved/deep/page"] == "suspicious")
        check("403 = unknown", cls["/forbidden/page"] == "unknown")
        check("redirect loop = dead", cls["/loop"] == "dead")
        check("DNS failure = dead", cls["http://nonexistent-host-xyz.invalid/page"] == "dead")
        check("org domain skipped, not contacted", cls["https://orgsite.example/incident"] == "skipped")
        s = links["stats"]
        check("valid_ratio = ok/(ok+dead+suspicious) = 1/6", s["ok"] == 1 and s["dead"] == 2 and s["suspicious"] == 3
              and abs(s["valid_ratio"] - round(1 / 6, 3)) < 1e-9)
        check("title captured", links["urls"][0]["title"] == "Verizon DBIR")
        rows = list(csv.DictReader((runs / "links_summary.csv").open(encoding="utf-8")))
        check("summary csv row", len(rows) == 1 and rows[0]["model_key"] == "glm-5.3" and rows[0]["unique_urls"] == "8")

        # cache: second run makes no requests
        HITS.clear()
        subprocess.run([sys.executable, "-I", str(ROOT / "check_links.py"), "--runs-dir", str(runs),
                        "--delay", "0", "--allow-private", "--org-domains", "orgsite.example"],
                       capture_output=True, text=True)
        check("cache: second run sends no requests", not HITS)

    srv.shutdown()
    w = max(len(n) for n, _ in res)
    bad = 0
    for n, ok in res:
        print(f"{'PASS' if ok else 'FAIL'}  {n}")
        bad += not ok
    print(f"\n{len(res) - bad}/{len(res)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
