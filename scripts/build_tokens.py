#!/usr/bin/env python3
"""Generate tokens/capptus-2027.css from tokens/capptus-2027.json.

The JSON is the source of truth. Run after every edit:
    python3 scripts/build_tokens.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "tokens" / "capptus-2027.json"
OUT = ROOT / "tokens" / "capptus-2027.css"


def load() -> dict:
    return json.loads(SRC.read_text(encoding="utf-8"))


def resolve(ref: str, data: dict) -> str:
    """Turn '{color.palette.mist}' into the CSS variable that holds it."""
    m = re.fullmatch(r"\{color\.(palette|derived)\.([a-z0-9-]+)\}", ref)
    if not m:
        raise ValueError(f"Unknown reference: {ref}")
    group, name = m.groups()
    if name not in data["color"][group]:
        raise ValueError(f"Reference to a missing color: {ref}")
    return f"var(--p-{name})"


def family(name: str, data: dict) -> str:
    stack = data["font"][name]["$value"]
    return ", ".join(f"'{f}'" if " " in f or f[0].isupper() else f for f in stack)


def build(data: dict) -> str:
    v = data["$extensions"]["capptus"]["version"]
    lines = [
        "/* Capptus 2027 design tokens. GENERATED from tokens/capptus-2027.json by scripts/build_tokens.py.",
        f"   Version {v}. Do not edit by hand. */",
        "",
        "@font-face { font-family: 'Syne'; font-style: normal; font-weight: 700; font-display: swap;",
        "  src: url('../assets/fonts/syne/syne-latin-700-normal.woff2') format('woff2');",
        "  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2212; }",
        "@font-face { font-family: 'Syne'; font-style: normal; font-weight: 700; font-display: swap;",
        "  src: url('../assets/fonts/syne/syne-latin-ext-700-normal.woff2') format('woff2');",
        "  unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+20A0-20AB, U+20AD-20C0; }",
        "@font-face { font-family: 'Inter'; font-style: normal; font-weight: 100 900; font-display: swap;",
        "  src: url('../assets/fonts/inter/inter-latin-wght-normal.woff2') format('woff2-variations');",
        "  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2212; }",
        "@font-face { font-family: 'Inter'; font-style: normal; font-weight: 100 900; font-display: swap;",
        "  src: url('../assets/fonts/inter/inter-latin-ext-wght-normal.woff2') format('woff2-variations');",
        "  unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+20A0-20AB, U+20AD-20C0; }",
        "",
        ":root {",
        "  /* Primitives: the only raw hex. */",
    ]
    for group in ("palette", "derived"):
        for name, tok in data["color"][group].items():
            lines.append(f"  --p-{name}: {tok['$value'].lower()};")
    lines.append("")
    lines.append(f"  --font-display: {family('display', data)};")
    lines.append(f"  --font-text: {family('text', data)};")
    lines.append("")
    for role, t in data["type"].items():
        if role.startswith("$"):
            continue
        lines.append(f"  --text-{role}: {t['size']};")
    lines.append("")
    for k, val in data["space"].items():
        if k.startswith("$"):
            continue
        lines.append(f"  --space-{k}: {val};")
    lines.append("")
    for k, val in data["layout"].items():
        if k == "columns":
            continue
        lines.append(f"  --{k}: {val};")
    for k, val in data["radius"].items():
        lines.append(f"  --radius-{k}: {val};")
    for k, val in data["shadow"].items():
        lines.append(f"  --shadow-{k}: {val};")
    for k, val in data["motion"].items():
        lines.append(f"  --{k}: {val};")
    lines.append("}")
    lines.append("")
    lines.append("/* Surfaces. A band, slide, panel or card sets data-surface; the semantic colors follow. */")
    surfaces = {k: s for k, s in data["surface"].items() if not k.startswith("$")}
    for name, s in surfaces.items():
        sel = ":root, [data-surface='mist']" if name == "mist" else f"[data-surface='{name}']"
        lines.append(f"{sel} {{")
        for role in ("ground", "ink", "muted", "line", "link", "focus", "dot", "label"):
            lines.append(f"  --color-{role}: {resolve(s[role], data)};")
        lines.append("}")
    lines.append("[data-surface] { background-color: var(--color-ground); color: var(--color-ink); }")
    lines.append("")
    lines.append("/* Type roles. */")
    for role, t in data["type"].items():
        if role.startswith("$"):
            continue
        fam = "var(--font-display)" if t["family"] == "display" else "var(--font-text)"
        lines.append(
            f".type-{role} {{ font-family: {fam}; font-weight: {t['weight']}; font-size: var(--text-{role}); "
            f"line-height: {t['lineHeight']}; letter-spacing: {t['tracking']}; }}"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    OUT.write_text(build(load()), encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
