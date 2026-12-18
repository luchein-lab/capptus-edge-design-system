#!/usr/bin/env python3
"""Build the per-tool kits in kits/ from tokens/capptus-2027.json and kits/_fuente/.

    python3 scripts/build_kits.py          # write the kits
    python3 scripts/build_kits.py --check  # exit 1 if any kit is stale

Every kit carries the same rules (kits/_fuente/reglas-base.md) with the palette and the
format scales filled in from the tokens, so a token change reaches every tool.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_tokens  # noqa: E402

RAW = "https://raw.githubusercontent.com/luchein-lab/capptus-edge-design-system/main"
NAMES = {
    "mist": ("Ocean Mist", "Fondo base"),
    "sand": ("White Sand", "Segundo fondo, para alternar bandas"),
    "night": ("Desert Night", "La tinta y el mundo noche"),
    "cortez": ("Cortez Blue", "El mundo profundo; enlaces y etiquetas sobre fondos claros"),
    "blue": ("Capptus Blue", "La señal: botón principal, punto, línea. Su letra es Desert Night"),
    "clay": ("Desert Clay", "Fondo de acento. Retail"),
    "bloom": ("Cactus Bloom", "Fondo de acento. La persona; foco en mundos oscuros"),
    "oasis": ("Oasis", "Fondo de acento. Hotelería"),
}
GPT_LIMIT = 8000


def palette_table(data: dict) -> str:
    rows = ["| Color | Token | Hex | Para qué |", "|---|---|---|---|"]
    for key, tok in data["color"]["palette"].items():
        name, role = NAMES[key]
        rows.append(f"| {name} | `{key}` | {tok['$value']} | {role} |")
    return "\n".join(rows)


def format_table(data: dict) -> str:
    f = data["format"]["slide"]
    t = f["type"]
    return "\n".join([
        "| Formato | Lienzo | Margen | Título | Texto |",
        "|---|---|---|---|---|",
        f"| Lámina | {f['canvas'].replace('x', ' x ')} | {f['margin']} px | Syne {t['title']['size']} (portada {t['cover']['size']}) | Inter {t['body']['size']}, nunca menos de 24 |",
        "| Post | 1080 x 1080 o 1080 x 1350 | 64 px | Syne 88, abajo a la izquierda | Inter 30 |",
        "| Historia | 1080 x 1920 | 64 px; nada en los 250 px de arriba ni los 340 de abajo | Syne 88 | Inter 30 |",
        "| Documento | Carta o A4 | 22 mm | Syne 30 pt | Inter 10.5 pt |",
    ])


def rules(data: dict, heading_level: int = 1) -> str:
    meta = data["$extensions"]["capptus"]
    text = (ROOT / "kits" / "_fuente" / "reglas-base.md").read_text(encoding="utf-8")
    text = (text.replace("{{version}}", meta["version"]).replace("{{valid}}", meta["valid_as_of"])
                .replace("{{palette_table}}", palette_table(data))
                .replace("{{format_table}}", format_table(data)))
    if heading_level > 1:
        text = "\n".join(("#" * (heading_level - 1) + line) if line.startswith("#") else line
                         for line in text.splitlines()) + "\n"
    return text


def compact_rules(data: dict) -> str:
    """Rules without the checklist and with a short palette, for tools with tight limits."""
    text = rules(data)
    return text.split("## Antes de entregar")[0].rstrip() + "\n"


def kits(data: dict) -> dict[str, str]:
    v = data["$extensions"]["capptus"]["version"]
    out: dict[str, str] = {}

    out["kits/claude/capptus-marca/SKILL.md"] = f"""---
name: capptus-marca
description: Reglas de la marca Capptus 2027 (paleta de 8 colores, Syne y Inter, la marea, el logo, imágenes y texto). Úsala antes de diseñar, escribir o revisar cualquier pieza con la marca Capptus: decks, posts, historias, documentos, páginas, correos o imágenes.
---

<!-- Generado por scripts/build_kits.py desde tokens v{v}. No editar a mano. -->

{rules(data)}
## Archivos de la marca

Todo es público y se puede descargar directo:

- Logo original: {RAW}/assets/logo/capptus-original.png
- Logo negativo: {RAW}/assets/logo/capptus-negative.png
- Mareas (SVG): {RAW}/assets/tides/flood.svg, ebb.svg, flood-wide.svg, ribbon.svg, ribbon-night.svg, chart.svg, handoff.svg
- Tokens: {RAW}/tokens/capptus-2027.json (para código: {RAW}/tokens/capptus-2027.css)
- Pares de color medidos: {RAW}/tokens/pairs.json
- Sistema completo: {RAW}/DESIGN.md

## Cómo trabajar con esta skill

1. Antes de diseñar, elige el mundo (claro, profundo o noche) y el formato. Dilo en una línea.
2. En código usa los nombres de token o las variables CSS de `capptus-2027.css`, nunca hex sueltos.
3. Si un par de colores no está en `pairs.json`, no lo uses.
4. Al terminar, recorre la lista "Antes de entregar" y di qué revisaste.
"""

    out["kits/claude/CLAUDE-fragmento.md"] = f"""<!-- Pega este bloque en el CLAUDE.md del repo del equipo. Generado desde tokens v{v}. -->

## Marca Capptus 2027

Toda pieza con la marca Capptus sigue el sistema Capptus 2027. Antes de diseñar, escribir o revisar algo de Capptus, usa la skill `capptus-marca` (en `.claude/skills/capptus-marca/`). Fuente de verdad: https://github.com/luchein-lab/capptus-edge-design-system.

Lo que nunca se rompe:

- Ocho colores, ni uno más. Fondo base Ocean Mist (#F7F8FA), nunca blanco.
- Texto en Desert Night (#242322) sobre Capptus Blue, Clay, Oasis y Bloom. Nunca blanco.
- Syne Bold para títulos, Inter para todo lo demás. Nada más.
- La marea se toma de `assets/tides/` del repo de marca, una por vista, sin texto encima.
- Degradados: solo los 18 existentes. Nunca uno nuevo.
- Ninguna persona generada con IA en la marca Capptus.
- El logo es el archivo maestro, sin tocar.
- "The future won't grow itself" siempre en inglés.
- Español (es-MX) primero. Sin rayas largas.
"""

    out["kits/antigravity/capptus-marca.md"] = f"""---
trigger: always_on
description: Reglas de la marca Capptus 2027 para cualquier pieza, página o componente con la marca Capptus.
---

<!-- Generado por scripts/build_kits.py desde tokens v{v}. No editar a mano. -->

{rules(data)}
## Archivos

- Tokens para código: {RAW}/tokens/capptus-2027.css y {RAW}/tokens/capptus-2027.json
- Pares de color medidos: {RAW}/tokens/pairs.json
- Mareas (SVG): {RAW}/assets/tides/
- Logo: {RAW}/assets/logo/capptus-original.png
- Sistema completo: {RAW}/DESIGN.md

En código: usa las variables CSS de `capptus-2027.css` o los nombres de token, nunca hex sueltos. Fuentes: Syne 700 e Inter variable, autoalojadas desde `assets/fonts/` del repo de marca.
"""

    out["kits/chatgpt/instrucciones-proyecto.md"] = f"""Eres el asistente de marca de Capptus. Todo lo que diseñes, escribas o revises para Capptus sigue estas reglas y los archivos del proyecto (DESIGN.md, capptus-2027.json, pairs.json, guia-rapida.md). Si algo no está cubierto, dilo y no lo inventes.

{compact_rules(data)}
Al terminar una pieza, revisa: logo tapado (¿podría ser de otra marca?), un solo botón azul con letra Desert Night, nada de texto blanco sobre azul o acentos, ninguna persona generada, cada cifra con fuente, lo inventado dice "Ilustrativo". Di qué revisaste.
"""
    return out


def main() -> int:
    data = build_tokens.load()
    stale = []
    for rel, text in kits(data).items():
        path = ROOT / rel
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(rel)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    gpt = kits(data)["kits/chatgpt/instrucciones-proyecto.md"]
    if len(gpt) > GPT_LIMIT:
        print(f"ChatGPT instructions are {len(gpt)} characters, over {GPT_LIMIT}")
        return 1
    if stale:
        print("Stale kits, run python3 scripts/build_kits.py: " + ", ".join(stale))
        return 1
    print(f"kits ok ({len(kits(data))} files; ChatGPT instructions {len(gpt)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
