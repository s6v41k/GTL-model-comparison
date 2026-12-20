#!/usr/bin/env python3
"""MITRE ATT&CK Enterprise reference data, pinned to one version.

Downloads the official STIX bundle once (data/attack/), reduces it to a small JSON of
techniques / sub-techniques / tactics, and exposes lookups used by score.py and
attack_layer.py. Pinned version: ATTACK_VERSION below (change it consciously: every
comparison in the project must use the same version).

Usage:
    python attack_data.py            # download (if missing) and print a summary
    python attack_data.py --refresh  # re-download
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ATTACK_VERSION = "20.1"  # ATT&CK Enterprise, released 2026-11-05
URL = ("https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/"
       f"enterprise-attack/enterprise-attack-{ATTACK_VERSION}.json")
DATA_DIR = ROOT / "data" / "attack"
RAW = DATA_DIR / f"enterprise-attack-{ATTACK_VERSION}.json"
MIN = DATA_DIR / f"enterprise-{ATTACK_VERSION}.min.json"


def _download() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "gtl-model-comparison/0.1"})
    with urllib.request.urlopen(req, timeout=180) as r, RAW.open("wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)


def _reduce() -> dict:
    bundle = json.loads(RAW.read_text(encoding="utf-8"))
    techniques, tactics, groups = {}, {}, {}
    matrix_order: list[str] = []
    by_id = {o["id"]: o for o in bundle["objects"]}
    for o in bundle["objects"]:
        t = o.get("type")
        ext = next((e for e in o.get("external_references", [])
                    if e.get("source_name") == "mitre-attack"), None)
        if t == "attack-pattern" and ext:
            techniques[ext["external_id"]] = {
                "name": o["name"],
                "tactics": [p["phase_name"] for p in o.get("kill_chain_phases", [])
                            if p.get("kill_chain_name") == "mitre-attack"],
                "sub": bool(o.get("x_mitre_is_subtechnique")),
                "status": "revoked" if o.get("revoked") else
                          "deprecated" if o.get("x_mitre_deprecated") else "active",
                "url": ext.get("url", ""),
            }
        elif t == "x-mitre-tactic" and ext:
            tactics[o["x_mitre_shortname"]] = {"id": ext["external_id"], "name": o["name"]}
        elif t == "intrusion-set" and ext and not o.get("revoked") and not o.get("x_mitre_deprecated"):
            groups[ext["external_id"]] = o["name"]
        elif t == "x-mitre-matrix":
            matrix_order = [by_id[r]["x_mitre_shortname"] for r in o.get("tactic_refs", []) if r in by_id]
    sha = hashlib.sha256(RAW.read_bytes()).hexdigest()
    return {"version": ATTACK_VERSION, "source_url": URL, "source_sha256": sha,
            "tactic_order": matrix_order, "tactics": tactics,
            "techniques": techniques, "groups": groups}


def load(refresh: bool = False) -> dict:
    if refresh or not MIN.exists():
        if refresh or not RAW.exists():
            print(f"downloading ATT&CK Enterprise v{ATTACK_VERSION} ...", file=sys.stderr)
            _download()
        MIN.write_text(json.dumps(_reduce(), indent=0), encoding="utf-8", newline="\n")
    return json.loads(MIN.read_text(encoding="utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--refresh", action="store_true")
    a = ap.parse_args()
    d = load(a.refresh)
    tech = d["techniques"]
    active = [k for k, v in tech.items() if v["status"] == "active"]
    print(f"ATT&CK Enterprise v{d['version']}  sha256={d['source_sha256'][:16]}...")
    print(f"techniques+sub-techniques: {len(tech)} (active {len(active)}, "
          f"sub-techniques {sum(v['sub'] for v in tech.values())})")
    print(f"tactics ({len(d['tactic_order'])}): " + ", ".join(d["tactic_order"]))
    print(f"groups: {len(d['groups'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
