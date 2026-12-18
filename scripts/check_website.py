#!/usr/bin/env python3
"""Compare this system's colors with the website's. Exits 1 when they disagree.

    python3 scripts/check_website.py ../capptus-website

Until the website loads its tokens from this repository (DESIGN.md, Known gaps 9), each keeps its own
copy of the same values. This check reads the website's src/styles/global.css (the --p-* primitives)
and src/data/pairs.json and reports every color or pair that differs from tokens/. Run it before
merging a color change here or there.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: python3 scripts/check_website.py <path to a clone of luchein-lab/capptus-website>")
    site = Path(sys.argv[1]).resolve()
    css_path = site / "src" / "styles" / "global.css"
    pairs_path = site / "src" / "data" / "pairs.json"
    for f in (css_path, pairs_path):
        if not f.exists():
            sys.exit(f"not found: {f}")

    data = json.loads((ROOT / "tokens" / "capptus-2027.json").read_text(encoding="utf-8"))
    ours = {k: v["$value"].lower() for g in ("palette", "derived") for k, v in data["color"][g].items()}
    theirs = {m.group(1): m.group(2).lower()
              for m in re.finditer(r"--p-([a-z0-9-]+):\s*(#[0-9a-fA-F]{6})", css_path.read_text(encoding="utf-8"))}

    problems: list[str] = []
    for name, hex_ in ours.items():
        if name not in theirs:
            problems.append(f"--p-{name} is missing on the website")
        elif theirs[name] != hex_:
            problems.append(f"--p-{name}: here {hex_}, website {theirs[name]}")
    for name in sorted(set(theirs) - set(ours)):
        problems.append(f"--p-{name} exists on the website only")

    def keyset(doc: dict, section: str) -> set[tuple]:
        return {(p["fg"], p["bg"], p.get("kind", "")) for p in doc[section]}

    a = json.loads((ROOT / "tokens" / "pairs.json").read_text(encoding="utf-8"))
    b = json.loads(pairs_path.read_text(encoding="utf-8"))
    for section in ("pairs", "forbidden"):
        for p in sorted(keyset(a, section) - keyset(b, section)):
            problems.append(f"{section}: {p} is here, not on the website")
        for p in sorted(keyset(b, section) - keyset(a, section)):
            problems.append(f"{section}: {p} is on the website, not here")

    if problems:
        print("DRIFT")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print(f"OK: {len(ours)} colors and {len(a['pairs'])} + {len(a['forbidden'])} pairs match the website.")


if __name__ == "__main__":
    main()
