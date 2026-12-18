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
7. Every tide in tide.presets exists in assets/tides/, uses only palette colors, and (when shapely is
   installed) matches what scripts/tides.py draws today.
8. Functional icons in assets/icons/ui/ draw in currentColor only, on the 24px grid.
9. The kits in kits/ are what scripts/build_kits.py generates from the tokens.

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

# 9. Kits are current.
import build_kits  # noqa: E402
for _rel, _text in build_kits.kits(data).items():
    _p = ROOT / _rel
    if not _p.exists() or _p.read_text(encoding="utf-8") != _text:
        failures.append(f"{_rel} is stale: run python3 scripts/build_kits.py")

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
texts = [ROOT / "DESIGN.md", ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "index.html", *sorted((ROOT / "docs").glob("*.md")), *sorted((ROOT / "kits").rglob("*.md"))]
for t in texts:
    if t.exists() and "—" in t.read_text(encoding="utf-8"):
        failures.append(f"em dash in {t.relative_to(ROOT)}")

# 7. Tides.
hexes = {v.upper() for v in colors.values()}
tide_dir = ROOT / "assets" / "tides"
presets = data.get("tide", {}).get("presets", {})
for name in presets:
    f = tide_dir / f"{name}.svg"
    if not f.exists():
        failures.append(f"assets/tides/{name}.svg is missing: run python3 scripts/tides.py")
        continue
    for h in re.findall(r'(?:fill|stroke)="(#[0-9A-Fa-f]{6})"', f.read_text(encoding="utf-8")):
        if h.upper() not in hexes:
            failures.append(f"assets/tides/{name}.svg uses {h}, not a token color")
tides_checked = "existence and colors"
try:
    import tides as tide_builder  # noqa: E402
    import shapely  # noqa: F401
    for fname, text in tide_builder.build_all(data).items():
        f = tide_dir / fname
        if f.exists() and f.read_text(encoding="utf-8") != text:
            failures.append(f"assets/tides/{fname} is stale: run python3 scripts/tides.py")
    tides_checked = "regenerated and compared"
except ImportError:
    pass

# 8. Functional icons.
for f in sorted((ROOT / "assets" / "icons" / "ui").glob("*.svg")):
    t = f.read_text(encoding="utf-8")
    if 'viewBox="0 0 24 24"' not in t or re.search(r"#[0-9A-Fa-f]{3,6}", t):
        failures.append(f"{f.relative_to(ROOT)} must use viewBox 0 0 24 24 and currentColor only")

if failures:
    print("FAIL")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print(f"OK: CSS current, {checked} pairs and {len(pairs['forbidden'])} forbidden pairs measured, "
      f"{len([k for k in data['surface'] if not k.startswith('$')])} surfaces, front matter, logo, no em dashes, "
      f"{len(presets)} tides ({tides_checked}), functional icons.")
