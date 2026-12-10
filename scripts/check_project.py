#!/usr/bin/env python3
"""Check the Capptus 2027 design system. Exits 1 on any failure.

    python3 scripts/check_project.py

What it checks:
1. tokens/capptus-2027.css is what scripts/build_tokens.py generates from the JSON.
2. Every pair in tokens/pairs.json meets its minimum (text 4.5, large and graphic 3.0), and every
   forbidden pair really fails 4.5.
3. Every surface's ink, muted and link colors pass 4.5:1 on its ground.
4. DESIGN.md's front matter carries the same eight palette hex values as the JSON.
5. The original logo is byte-for-byte the master.
6. No em dash in DESIGN.md, README.md, AGENTS.md, docs/ or index.html.

It does not prove visual quality, layout or full accessibility. A person still reviews index.html.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_tokens  # noqa: E402

LOGO_SHA = "55f5309be7b3d0e8c36c35c99188a98a6451e15c461bf03ea815af8fb2c73886"
MIN = {"text": 4.5, "large": 3.0, "graphic": 3.0}

failures: list[str] = []


def lum(hex_: str) -> float:
    h = hex_.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def ratio(a: str, b: str) -> float:
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


data = build_tokens.load()
colors = {**{k: v["$value"] for k, v in data["color"]["palette"].items()},
          **{k: v["$value"] for k, v in data["color"]["derived"].items()}}

# 1. Generated CSS is current.
css_path = ROOT / "tokens" / "capptus-2027.css"
if not css_path.exists() or css_path.read_text(encoding="utf-8") != build_tokens.build(data):
    failures.append("tokens/capptus-2027.css is stale: run python3 scripts/build_tokens.py")

# 2. Pairs.
pairs = json.loads((ROOT / "tokens" / "pairs.json").read_text(encoding="utf-8"))
checked = 0
for p in pairs["pairs"]:
    r = ratio(colors[p["fg"]], colors[p["bg"]])
    checked += 1
    need = MIN.get(p["kind"])
    if need and r < need:
        failures.append(f"pair {p['fg']} on {p['bg']} ({p['kind']}) is {r:.2f}, needs {need}")
for p in pairs["forbidden"]:
    r = ratio(colors[p["fg"]], colors[p["bg"]])
    if r >= 4.5:
        failures.append(f"forbidden pair {p['fg']} on {p['bg']} passes at {r:.2f}; take it off the forbidden list")

# 3. Surfaces.
def ref(r: str) -> str:
    return r.strip("{}").split(".")[-1]

for name, s in data["surface"].items():
    if name.startswith("$"):
        continue
    ground = colors[ref(s["ground"])]
    for role in ("ink", "muted", "link"):
        r = ratio(colors[ref(s[role])], ground)
        if r < 4.5:
            failures.append(f"surface {name}: {role} is {r:.2f} on its ground")

# 4. DESIGN.md front matter matches the palette.
design = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
front = design.split("---")[1] if design.startswith("---") else ""
for name, tok in data["color"]["palette"].items():
    if not re.search(rf"^\s+{re.escape(name)}:\s*\"{re.escape(tok['$value'])}\"", front, re.M | re.I):
        failures.append(f"DESIGN.md front matter: {name} is not {tok['$value']}")

# 5. Logo.
logo = ROOT / "assets" / "logo" / "capptus-original.png"
if hashlib.sha256(logo.read_bytes()).hexdigest() != LOGO_SHA:
    failures.append("assets/logo/capptus-original.png is not the master logo")

# 6. Em dashes.
texts = [ROOT / "DESIGN.md", ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "index.html", *sorted((ROOT / "docs").glob("*.md"))]
for t in texts:
    if t.exists() and "—" in t.read_text(encoding="utf-8"):
        failures.append(f"em dash in {t.relative_to(ROOT)}")

if failures:
    print("FAIL")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print(f"OK: CSS current, {checked} pairs and {len(pairs['forbidden'])} forbidden pairs measured, "
      f"{len([k for k in data['surface'] if not k.startswith('$')])} surfaces, front matter, logo, no em dashes.")
