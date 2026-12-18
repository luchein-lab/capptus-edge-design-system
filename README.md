# Capptus 2027 design system

vigente al 2026-12-11 · version 2027.2.0

One set of rules for everything Capptus makes: the website, decks, social posts and documents. Built from the 2027 Brand Guidelines and the Color Atlas 2027. The website (`luchein-lab/capptus-website`) is the reference implementation on the web and uses the same values.

## Start here

| You are | Open |
|---|---|
| Anyone, first time | [`index.html`](index.html), the rendered reference (clone, then `python3 -m http.server 8000` and open `http://127.0.0.1:8000`) |
| Design team (es-MX) | [`docs/guia-rapida.md`](docs/guia-rapida.md), the one-page guide in Spanish |
| Designer or developer | [`DESIGN.md`](DESIGN.md), the full system |
| An AI tool (Claude, Lovable, Stitch, Figma Make) | Give it [`DESIGN.md`](DESIGN.md). It follows the DESIGN.md format, tokens in the front matter |
| Code | [`tokens/capptus-2027.css`](tokens/capptus-2027.css) or [`tokens/capptus-2027.json`](tokens/capptus-2027.json) |

## The system in six lines

1. Ocean Mist is the ground. Three worlds: light (Mist, Sand), deep (Cortez Blue), night (Desert Night).
2. Capptus Blue is the one signal: the main action, the dot, the drawn line. Its lettering is Desert Night.
3. Desert Clay, Cactus Bloom and Oasis are whole grounds and story codes, never buttons or links.
4. Syne 700 for ideas, Inter for facts. No third family.
5. Signatures: the tide, the drawn line, the dot label, the agent bars, the handoff drawing, the record card, the proof card with its source.
6. Baja is the place. Gradients are weather behind the work. Generated imagery is atmosphere, never proof.

## Palette

| Name | Hex | Role |
|---|---|---|
| Ocean Mist | `#F7F8FA` | Main ground |
| White Sand | `#EFF0EA` | Second ground |
| Desert Night | `#242322` | Ink, night world |
| Cortez Blue | `#16365C` | Deep world, links |
| Capptus Blue | `#0094E2` | The signal |
| Desert Clay | `#C87961` | Accent ground, retail |
| Cactus Bloom | `#D4D65A` | Accent ground, the person |
| Oasis | `#4FA395` | Accent ground, hospitality |

## Change something

```sh
# edit tokens/capptus-2027.json, then:
python3 scripts/build_tokens.py
python3 scripts/tides.py          # needs: pip install shapely
python3 scripts/check_project.py

# compare with the website (a local clone of luchein-lab/capptus-website):
python3 scripts/check_website.py ../capptus-website
```

The check measures all 36 allowed color pairs and the 6 forbidden ones, confirms the CSS and the tides are current, that tides and functional icons use only allowed colors, that DESIGN.md carries the same palette, that the logo is the master file, and that no em dash slipped in. It doesn't judge taste: a person reviews the result next to `index.html`.

Changes go by pull request. A value that changes here changes on the website too (`src/styles/global.css` and `src/data/pairs.json` there).

## Structure

```text
DESIGN.md            The system: rules, tokens in front matter, formats, do's and don'ts
index.html           Rendered reference, in Spanish
tokens/              capptus-2027.json (source), capptus-2027.css (generated), pairs.json
assets/logo/         The original logo (unchanged master), the negative logo, the bars
assets/tides/        The tides, generated from the tokens (SVG, no background)
assets/icons/        way/ (illustrative, hand-drawn) and ui/ (functional, drafts)
assets/grounds/      One sample gradient per family
assets/imagery/      Four sample images (generated, credited Capptus concept imagery)
assets/fonts/        Syne 700 and Inter variable, with their OFL licenses
docs/                Quick guide (es-MX) and decision log
kits/                Per-tool kits (es-MX): Claude, Antigravity, ChatGPT, Canva, Figma
scripts/             Token build, kit build (build_kits.py) and checks
archive/             Mineral Bloom (Oct 2026) and Raw Bloom: history, not guidance
```

## Rights

This repository is public. Public access is not a license to Capptus marks, artwork or imagery. The logo stays exactly as the master file. Syne and Inter keep their SIL Open Font License notices in `assets/fonts/`.
