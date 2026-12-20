#!/usr/bin/env python3
"""Render the final prompt (prompt template + org brief) and print its SHA-256.

The runner (run_experiment.py) imports render() so that every model gets
byte-identical input, and records the hash in runs/results.csv.

Usage:
    python task/render_prompt.py                      # print stats only
    python task/render_prompt.py --out rendered.md    # also write the text
    python task/render_prompt.py --prompt task/prompt_v1.md
"""
from __future__ import annotations

import argparse
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
PLACEHOLDER = "{{ORG_BRIEF}}"


def strip_frontmatter(text: str) -> str:
    """Remove a leading '---' ... '---' YAML block (metadata, not part of the prompt)."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5:].lstrip("\n")
    return text


def render(prompt_path: pathlib.Path, brief_path: pathlib.Path) -> str:
    template = strip_frontmatter(prompt_path.read_text(encoding="utf-8"))
    brief = brief_path.read_text(encoding="utf-8").strip()
    if template.count(PLACEHOLDER) != 1:
        raise ValueError(f"{prompt_path} must contain {PLACEHOLDER} exactly once")
    return template.replace(PLACEHOLDER, brief).strip() + "\n"


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prompt", type=pathlib.Path, default=HERE / "prompt_v1.md")
    ap.add_argument("--brief", type=pathlib.Path, default=HERE / "org_brief.md")
    ap.add_argument("--out", type=pathlib.Path, help="write the rendered prompt here")
    args = ap.parse_args()

    text = render(args.prompt, args.brief)
    print(f"prompt file : {args.prompt.name}")
    print(f"brief file  : {args.brief.name}")
    print(f"characters  : {len(text)}")
    print(f"words       : {len(text.split())}")
    print(f"sha256      : {sha256(text)}")
    if args.out:
        args.out.write_text(text, encoding="utf-8", newline="\n")
        print(f"written to  : {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
