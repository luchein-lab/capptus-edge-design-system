---
version: alpha
name: Capptus 2027
description: The Capptus design system for every surface (web, decks, social, documents). A cool paper ground, three worlds (Mist, Cortez, Night), one signal blue that means "a system is working for you", three earth accents that live as grounds and codes and never as buttons, Syne 700 for ideas and Inter for facts, Baja as the place, a single drawn line that shows how a request moves, and the tide: that line with volume. Built from the 2027 Brand Guidelines and the Color Atlas; the website is its reference implementation.
valid_as_of: "2026-12-11"
structure: "Section order and the grammar of worlds, one signal and accents-as-grounds follow the Oura analysis in VoltAgent/awesome-design-md. No token, name or asset comes from it."

colors:
  mist: "#F7F8FA"
  sand: "#EFF0EA"
  night: "#242322"
  cortez: "#16365C"
  blue: "#0094E2"
  clay: "#C87961"
  bloom: "#D4D65A"
  oasis: "#4FA395"
  night-70: "#61615E"
  night-55: "#838383"
  night-14: "#D9DADB"
  mist-72: "#BCC2CA"
  mist-50: "#8E939B"
  mist-18: "#4A5361"
  error: "#A0321F"
  error-soft: "#F6E4DF"
  success: "#1E6A5C"
  success-soft: "#E2EFEC"
  ink: "{colors.night}"
  ground: "{colors.mist}"
  signal: "{colors.blue}"
  on-signal: "{colors.night}"
  link: "{colors.cortez}"
  label: "{colors.cortez}"

typography:
  hero:
    fontFamily: "Syne, Arial, sans-serif"
    fontSize: "clamp(2.625rem, 1.5rem + 5vw, 6.5rem)"
    fontWeight: 700
    lineHeight: 0.98
    letterSpacing: -0.045em
  h1:
    fontFamily: "Syne, Arial, sans-serif"
    fontSize: "clamp(2.5rem, 1.55rem + 4.2vw, 5.5rem)"
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: -0.045em
  h2:
    fontFamily: "Syne, Arial, sans-serif"
    fontSize: "clamp(2.125rem, 1.45rem + 3vw, 4.375rem)"
    fontWeight: 700
    lineHeight: 1.02
    letterSpacing: -0.04em
  h3:
    fontFamily: "Syne, Arial, sans-serif"
    fontSize: "clamp(1.5rem, 1.27rem + 1vw, 2.125rem)"
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: -0.035em
  h4:
    fontFamily: "Syne, Arial, sans-serif"
    fontSize: "clamp(1.1875rem, 1.1rem + 0.4vw, 1.375rem)"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -0.025em
  dot-label:
    fontFamily: "Syne, Arial, sans-serif"
    fontSize: "clamp(1.25rem, 1.16rem + 0.4vw, 1.5rem)"
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: -0.065em
  figure:
    fontFamily: "Syne, Arial, sans-serif"
    fontSize: "clamp(3.5rem, 2.2rem + 5.6vw, 7.5rem)"
    fontWeight: 700
    lineHeight: 0.9
    letterSpacing: -0.055em
  statement:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "clamp(1.4375rem, 1.13rem + 1.35vw, 2.375rem)"
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: -0.028em
  lead:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "clamp(1.125rem, 1.06rem + 0.3vw, 1.3125rem)"
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: -0.01em
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: 1.0625rem
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: 0.9375rem
    fontWeight: 400
    lineHeight: 1.55
  meta:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: 0.8125rem
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0.005em

rounded:
  control: 12px
  card: "clamp(16px, 13px + 0.8vw, 24px)"
  panel: "clamp(24px, 17px + 1.9vw, 44px)"
  pill: 999px

spacing:
  base: 4px
  steps: [4px, 8px, 12px, 16px, 20px, 24px, 32px, 40px, 48px, 64px, 80px, 96px, 128px]
  gutter: "clamp(20px, 6.4px + 3.6vw, 64px)"
  section: "clamp(80px, 51px + 7.6vw, 176px)"
  content-max: 1440px

components:
  button-primary:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.night}"
    typography: "Inter 600, 16px"
    rounded: "{rounded.pill}"
    height: 48px
  button-secondary:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    border: "1px solid currentColor"
    rounded: "{rounded.pill}"
    height: 48px
  dot-label:
    disc: "{colors.blue}, 1.48em diameter, centre 0.38em above baseline"
    textColor: "{colors.label}"
    typography: "{typography.dot-label}"
  record-card:
    backgroundColor: "{colors.mist}"
    rounded: "{rounded.card}"
    measure: "one accent ground, Night text"
  proof-card:
    backgroundColor: "{colors.clay} | {colors.oasis} | {colors.bloom}"
    textColor: "{colors.night}"
    rounded: "{rounded.card}"
    sourceLine: required
  drawn-line:
    stroke: "{colors.blue}"
    strokeWidth: 2px
    linecap: round
  slide-cover:
    canvas: 1920x1080
    surface: "night | cortez | mist"
    title: "Syne 700, 128px"
  tide:
    forms: "tongue | ribbon"
    bands: "3 to 7 palette colors, outside to inside"
    source: "tokens/capptus-2027.json tide.presets, drawn by scripts/tides.py into assets/tides/"
    text: never on top
  agent-bars:
    color: "{colors.blue}"
    rest: "the logo's own proportions"
    motion: "only while an agent works"
  social-frame:
    canvas: "1080x1080 | 1080x1350 | 1080x1920"
    folio: "Inter 600, 22px, top right: 2027 / 02"
    title: "Syne 700, 88px, bottom left"
---

# Capptus 2027

Source of truth for how Capptus looks and sounds in any medium. Tokens: `tokens/capptus-2027.json` (generated CSS in `tokens/capptus-2027.css`). Color pairs: `tokens/pairs.json`. Rendered reference: `index.html`. The website (`luchein-lab/capptus-website`, `docs/design/system/README.md` and `/sistema/`) is the reference implementation on the web and holds the component code, states and gates; this file sets the rules every other surface follows too.

## Overview

Capptus designs, builds and runs growth systems. The visual system has to say two things at once: a person made this with care, and there is engineering underneath it. It does that with a place, a line, a tide and one blue.

The place is Baja California: coast, desert, cardón, water that finds its way. It shows up as photography and as color. The line is a single thin Capptus Blue stroke that draws how a request travels from a customer to a person, the way the brand's own diagrams do. The tide is the same line with volume: bands of the palette that follow one path, the way many requests move together. The blue is the signal: wherever it appears, something is working for the customer (the main action, the agent, the dot that names a section, the line).

The ground is cool paper, Ocean Mist, not white. Everything sits on it with generous air. Syne 700, wide and heavy, carries the ideas. Inter carries every fact you actually read.

The system runs on **three worlds**:

- **The light world** (Ocean Mist, with White Sand to alternate bands) is home: explanation, lists, forms, documents.
- **The deep world** (Cortez Blue) is for the moments that carry weight: a promise, a method, a closing call.
- **The night world** (Desert Night) frames the edges: the footer, the plate over a photograph, a deck cover, the agent working after hours.

Three **earth accents**, Desert Clay, Cactus Bloom and Oasis, appear as whole grounds: a proof card, a band, a code for one story. They are never buttons, never links and never text on Mist.

**Key characteristics**

- Ocean Mist is the resting state. White is not a Capptus color.
- One signal: Capptus Blue, with Desert Night lettering on it, never white.
- Accents are grounds and codes. Clay is retail, Oasis is hospitality, Bloom is the person in the chain, wherever those stories appear.
- Syne for ideas, Inter for facts. Syne never sets a paragraph.
- Photography leads and the interface recedes to hairlines and quiet labels.
- One drawn line per idea, and it shows a handoff, not a decoration.
- One tide per view: the signature graphic. Gradients stay behind it as weather.
- Pills for actions, soft cards for content, large panels for fields of color.
- Every made-up example says so inside the piece: "Ilustrativo".

## Colors

### Palette

| Name | Hex | Token | Role |
|---|---|---|---|
| Ocean Mist | `#F7F8FA` | `mist` | Main ground. Text on Cortez and Night |
| White Sand | `#EFF0EA` | `sand` | Second ground. Alternates with Mist so bands read apart |
| Desert Night | `#242322` | `night` | The ink. The night world |
| Cortez Blue | `#16365C` | `cortez` | The deep world. Links and dot labels on light grounds |
| Capptus Blue | `#0094E2` | `blue` | The signal. Main action, dot, line. Lettering on it is Desert Night |
| Desert Clay | `#C87961` | `clay` | Accent ground. The retail story |
| Cactus Bloom | `#D4D65A` | `bloom` | Accent ground. The person in the agent chain. Focus ring on dark worlds |
| Oasis | `#4FA395` | `oasis` | Accent ground. The hospitality story |

The printed guideline (page 5) shows the wrong hex under Desert Clay, Cactus Bloom and Oasis. The values above are the Color Atlas's and match the swatches measured on the PDF.

### Derived colors

No new hues. Each is Night or Mist mixed into a ground, or an accent taken darker, fixed as hex so it can be measured.

| Token | Hex | Use | Measured |
|---|---|---|---|
| `night-70` | `#61615E` | Muted text on Mist and Sand | 5.85 / 5.42 |
| `night-55` | `#838383` | Control borders on light grounds | 3.57 |
| `night-14` | `#D9DADB` | Hairlines on light grounds | decoration |
| `mist-72` | `#BCC2CA` | Muted text on Cortez and Night | 6.82 / 8.75 |
| `mist-50` | `#8E939B` | Control borders on dark worlds | 3.96 / 5.08 |
| `mist-18` | `#4A5361` | Hairlines on dark worlds | decoration |
| `error` / `error-soft` | `#A0321F` / `#F6E4DF` | Errors (Clay taken darker) | 6.65 on Mist |
| `success` / `success-soft` | `#1E6A5C` / `#E2EFEC` | Success (Oasis taken darker) | 6.04 on Mist |

### Surfaces

Every band, slide, panel or card declares its ground. The other colors follow from it, so nobody picks a text color for a ground they haven't checked. In CSS: `data-surface="cortez"`. In Figma, Pitch or Slides: one master per surface.

| Surface | Ink | Muted | Link | Focus | Dot | Dot label |
|---|---|---|---|---|---|---|
| Mist, Sand | Night | night-70 | Cortez | Cortez | Blue | Cortez |
| Cortez, Night | Mist | mist-72 | Mist | Bloom | Blue | Mist |
| Blue, Clay, Bloom, Oasis | Night | Night | Night | Night | Mist | Night |

On the four color grounds, muted text and links fail, so everything becomes Desert Night.

### Measured pairs (the ones people get wrong)

| Pair | Ratio | Allowed for |
|---|---|---|
| Night on Blue | 4.73 | Text: the main button, a measure panel |
| Night on Clay / Oasis / Bloom | 4.75 / 5.23 / 10.13 | Text |
| Mist on Blue | 3.12 | Large type only (24px+, or 18.66px bold) |
| White on Blue | 3.32 | Large type only. Never a button label |
| Blue on Mist | 3.12 | Graphics only: the line, dots, marks. Never body text or links |
| Blue on Sand | 2.89 | Nothing that informs |
| Mist on Clay / Oasis | 3.11 / 2.82 | Forbidden for text |

`tokens/pairs.json` holds all 36 allowed pairs and the 6 forbidden ones. `scripts/check_project.py` measures them. To use a pair that isn't listed, add it to the list first.

### Color rules

| Rule | Why |
|---|---|
| One signal moment per view: one blue action per screen, slide or post. The dot and the line don't count against it | The blue means "this is working for you". Spent everywhere, it means nothing |
| Clay, Bloom and Oasis never fill a button or color a link | They are grounds and codes. An action is always blue (primary) or ink (secondary) |
| Clay is retail, Oasis is hospitality, Bloom is the person, everywhere those appear | A reader learns the code once. Pick a new code only for a new recurring story, and write it here |
| Never two bands of the same ground in a row (Mist then Sand, then Cortez, then Mist) | Pacing. Two Mists in a row read as one long page |
| Text never sits straight on a gradient or a photograph. It sits on a panel, a card or a Night plate | The color under every word changes |
| A blue mark floating on a picture wears a 1.5px Desert Night casing | Its edge stays measurable whatever the picture does |
| The logo keeps its own colors. The blue token never recolors it | The logo master is fixed |

## Typography

### Families

- **Syne 700** (display). Headlines, dot labels, figures. Only the bold weight ships, as the guideline names it. Self-hosted in `assets/fonts/syne/` (OFL 1.1), glyphs checked for á é í ó ú ü ñ ¿ ¡.
- **Inter** variable (text). Statements, body, labels, controls. `assets/fonts/inter/` (OFL 1.1).

No italics in either family and no faked ones (`font-synthesis: none`). No third family, on any surface.

### Web scale

Fluid between a 375px phone and a 1440px desktop, in rem so text zoom works.

| Role | Face | Size | Line | Tracking |
|---|---|---|---|---|
| Hero | Syne 700 | 42 to 104px | 0.98 | -0.045em |
| H1 | Syne 700 | 40 to 88px | 1.0 | -0.045em |
| H2 | Syne 700 | 34 to 70px | 1.02 | -0.04em |
| H3 | Syne 700 | 24 to 34px | 1.08 | -0.035em |
| H4 | Syne 700 | 19 to 22px | 1.2 | -0.025em |
| Dot label | Syne 700 | 20 to 24px | 0.95 | -0.065em |
| Figure | Syne 700 | 56 to 120px | 0.9 | -0.055em |
| Statement | Inter 400 | 23 to 38px | 1.2 | -0.028em |
| Lead | Inter 400 | 18 to 21px | 1.5 | -0.01em |
| Body | Inter 400 | 17px | 1.6 | 0 |
| Small | Inter 400 | 15px | 1.55 | 0 |
| Meta | Inter 500 | 13px | 1.5 | 0.005em |

Slides, social and documents have their own scales under "Formats".

### Principles

- **Syne for ideas, Inter for facts.** A headline states one idea. The statement under it, in light large Inter, says it in a full sentence. Body text gives the evidence.
- **Weight never creates hierarchy in Syne; size does.** There is only one weight.
- **Write the headline in Spanish first** (es-MX), then English. Spanish runs longer, so a layout that only fits the English is broken.
- **Two sentences, two lines.** A headline of two sentences sets each on its own lines, so a line never ends on the first words of the next sentence.
- **Balance headlines, avoid widows in text** (`text-wrap: balance` and `pretty` on the web; by hand elsewhere).
- **Figures never sit in a column that has to line up.** Syne has no tabular figures. Tables use Inter with `tnum`.
- **Labels are lowercase** and written that way in the copy, so names and acronyms keep their capitals ("agentes de IA", "Capptus Academy").

## Layout

- **Web:** 12 columns inside a 1440px measure, gutters 20 to 64px, column gap 16 to 32px, sections 80 to 176px apart. Breakpoints sit where the content breaks (30, 40, 48, 56, 60, 64em), not at device widths.
- **The rail.** From 64em a section's dot label sits in the first three columns and everything else starts on the fourth, so the dots line up down the page. The same rail runs on slides (columns 1 to 3) and documents (the left margin).
- **Rows over cards.** A list reads as ruled rows with hairlines. Cards are for things that are objects (a record, a proof, a person). A grid never leaves a short last row.
- **Empty Mist is structure.** Large vertical gaps group content and pace the scroll like chapters. Crowding a section breaks the brand faster than a wrong color.

## Elevation and depth

Mostly flat. Sections separate by changing world, not by shadow.

| Level | Treatment | Use |
|---|---|---|
| 0 | None. Hairline or a change of ground | Default |
| 1 | `float`: soft, warm, low opacity | A card over a picture or a gradient field; the record card |
| 2 | `modal`: deep and diffuse, with a Night backdrop at 55% | Dialogs, the menu drawer |

Depth that matters comes from photography and from the gradient fields, never from hard shadows.

## Shapes

| Token | Value | Use |
|---|---|---|
| `control` | 12px | Fields, small controls |
| `card` | 16 to 24px | Cards, proof cards, record cards |
| `panel` | 24 to 44px | Large fields of color, gradient panels, photo frames inside a page |
| `pill` | full | Buttons, chips, the dot |
| none | 0 | Full-bleed photography and bands |

Buttons are pills. Cards are soft rectangles. Nothing is sharp-cornered except full-bleed edges.

## Signatures

These are the assets Capptus owns. Use them the same way every time: their value is in repetition.

| Signature | What it is | Rule |
|---|---|---|
| **The dot label** | A lowercase Syne label with a Capptus Blue disc behind its first letter (guideline pages 8 and 9). Disc 1.48 times the type size, centred 0.38em above the baseline; the first letter starts 0.85em from the disc's left edge, so it overlaps the disc | One per section, in the rail. Minimum 20px, so the letter over the disc counts as large text. Cortez lettering on light grounds, Mist on dark worlds, Night on accents |
| **The drawn line** | One thin Capptus Blue stroke, round ends (guideline page 7). Four shapes: horizon (rises and settles), connect (crosses to another level and back), branch (splits in two), loop (turns back once and goes on) | It shows how something travels: a request, a handoff, a decision. One line per idea. Never on White Sand when it carries information |
| **The handoff drawing** | Loose Desert Night outlines with flat accent fills and the blue line running through: the dealership, the hotel, the store. Every step has a named person or system | Marked "Ilustrativo" when made up. People are drawn, never generated |
| **The record card** | A customer record as the person who answers sees it: a label, one large value, three ruled fields, the measure on the story's accent | Marked "ilustrativo" unless it's a real record with permission |
| **The proof card** | A whole card in Clay, Oasis or Bloom with Night text: one figure in Syne, what it measures, and a source line | No source line, no card. Client results come only from the approved proof inventory |
| **The tide** | The line with volume: palette bands that follow one path. Two forms, the tongue and the ribbon (see Tides) | Adopted 2026-12-11. One per view, never under text, always entering from an edge |
| **The agent bars** | The three bars of the logo, alone, in Capptus Blue | They mean one thing: an agent is working. At rest they keep the logo's exact proportions (see The agent bars) |
| **The gradient field** | A soft field from the 2027 gradient family (light, deep blue, carbon), color near the edges | Weather, not the idea. A ground behind a panel or cards. Never behind text (see Gradient fields) |
| **Baja** | Coast, desert, cardón, light at golden hour and at night | Atmosphere. Never shown as a client, a project or a place we worked |

## Tides

Adopted as a signature by the owner on 2026-12-11. Every tide is drawn by `scripts/tides.py` from `tide.presets` in `tokens/capptus-2027.json` into `assets/tides/` (SVG, no background). Nobody draws one by hand: a new tide is a new preset, so a color change reaches every tide.

| Form | What it is | Use |
|---|---|---|
| **Tongue** | Nested bands that enter from one edge and end in a rounded tip. Every band keeps its share of the width, so the bands thin together where the tide narrows. `flood` (on Night, enters from the right), `ebb` (on White Sand, enters from the left), `flood-wide` (16:9) | Covers, chapter openers, social frames, the hero of a page |
| **Ribbon** | Bands stacked along one wave, both ends off the canvas. `ribbon` (on Mist), `ribbon-night` (on Night) | The closing band of a page or deck, a divider between chapters |
| **Tide chart** | A ribbon whose band widths are numbers. `chart` | Shares of a whole: channels, stages, segments |
| **Line on the tide** | The drawn line riding above a ribbon on the same wave, one dot per step. `handoff` | The handoff told as one picture: each dot is a named step |

Rules:

- A tide always enters from an edge of the canvas. It never floats whole inside a frame.
- 3 to 7 bands, palette colors only, never the same color twice in a row.
- No text on a tide. Text sits beside it, on the ground.
- One tide per view. A view with a tide has no gradient field in front of it.
- **In a chart** the width of a band is its number and never changes along the band; the wave is only the path. Every band carries a text label with its value, so color is never the only cue. Five bands at most. Made-up numbers carry "Ilustrativo".
- **Motion:** a tongue enters once from its own edge (`duration-tide`, 1.4s, `ease-out-soft`) and stays still. A ribbon may reveal from left to right once. Nothing loops. With reduced motion it is simply there.

## The agent bars

The owner approved the logo's bars on their own (2026-12-11). They say one thing: an agent is working for the customer.

- **Uses:** the agent's avatar (bars on a Night disc), a loader while an agent processes, a waveform while it speaks, the marker of the "Talk to our agent" control.
- **At rest** the bars keep the logo's exact geometry, measured from the master PNG: three bars 89 units wide with 88 between them, heights 450, 866 and 473 on an 868-unit box (`index.html`, "Las barras"). Capptus Blue only. On Blue grounds they don't appear.
- **In motion** each bar scales on its own center between 45% and 100% of its rest height (`duration-wave`, 260ms). They move only while an agent is actually working and return to rest when it stops. Never as decoration, never looping on a static page.
- The wordmark itself still never animates, and the bars are never redrawn with other proportions.

## Gradient fields

The 18 atmospheric gradients of 2026-11-13 are the brand's weather. They set a mood behind the work; they are never the idea, because a gradient alone looks like every AI brand (25 of the 134 analyses in awesome-design-md lead with one).

- **Three families, 18 files, no new ones.** Light (10 files, on Mist), deep blue (4, on Cortez), carbon (4, on Night). Pick from the library; nobody makes a new gradient in Canva, Figma or a generator. Samples: `assets/grounds/`. Full set: the website's `src/assets/grounds/` and the brand folder.
- Color lives near the edges. The middle stays calm.
- Never text on a field. Text sits on a panel, card or plate with its own surface.
- One field per view, and never in front of a tide.
- On the web the grain is a CSS tile, not baked into the file (website departure 7).

## Icons

Two families that never mix in one view.

- **Illustrative icons** (`assets/icons/way/`): drawn by hand, Desert Night outline, flat accents, the warmth the guideline asks for (page 8). The seven Capptus Way stages exist today. Used large only, 64px or more, as moments: a stage, a service, a step. Their sand tone `#D8C5AA` lives only inside these drawings.
- **Functional icons** (`assets/icons/ui/`): geometric strokes on a 24px grid, 1.75px stroke, round caps and joins, `currentColor`, so they take the ink of their surface. Interface actions only: menu, close, advance, leaves the site, play, pause, download, search, done, open, close a section, expand. Twelve drafts are in the repo for the design lead to refine. No stock icon library.
- The arrow never sits on a link (links carry no arrows); it advances a carousel or a step.
- A new illustrative icon is drawn in the same hand as the seven. A new functional icon is drawn on the same grid and stroke.

## Imagery

### Photography

Three registers:

- **Place.** Baja wide and calm: coast, desert, water finding its way, with room for a plate. Natural light, honest shadows, generous air.
- **Material.** The line and the tide made physical inside the landscape: blue paper, glass, layered sand and terracotta paper. This is where photography and the signatures meet.
- **People.** Real photographs of real people only, with their consent recorded. Candid, at work, never posed at a screen.

Today place and material are generated images (the Capptus Image Bank, 2026-10-29). The owner decided on 2026-12-11 to keep them for now, credited "Capptus concept imagery" wherever a credit is possible. Samples: `assets/imagery/`.

- Photography is place, not proof. Never next to a client name, a number or a quote.
- No teal-and-orange grades, no lens flares, no glossy renders.
- At night a photograph is graded with a Cortez Blue veil, as on the website (departure 15).

### Other imagery

- **Photography is place, not proof.** Baja landscapes and materials, wide and calm, with room for a plate. Generated scenes are credited "Capptus concept imagery" wherever a credit is possible.
- **People.** No generated person is ever shown as the Capptus team, a client, a testimonial or a result, and never next to a client name, a number or a quote. On Capptus's own brand no new generated person is made; existing placements are the owner's call (website departure 10). Real photographs of real people need their consent recorded.
- **Illustration** is the handoff drawing: outline in Night, flat accent fills, the blue line. No 3D, no glossy renders, no stock icons. When the handoff needs to show volume, the line rides on a tide.
- **Other companies' logos.** Client logos in one ink (Night on light, Mist on dark). Partner logos in their own colors on Mist, unaltered, and only with the partner's current guidelines.
- **What we don't ship:** purple-to-blue AI gradients, glowing orbs, robots, circuit brains, handshake stock, people pointing at screens, dark mode with neon.

## Components

The website holds the coded versions with every state (`luchein-lab/capptus-website`, `src/components/system/` and `/sistema/`). Every other surface draws the same parts with the same rules.

### Actions

- **`button-primary`.** Capptus Blue pill, Desert Night label in Inter 600. 48px tall on the web (44px small). One per view. On a picture it wears the 1.5px Night casing.
- **`button-secondary`.** Transparent pill with a 1px border in the ink color of its surface.
- **`link-action`.** Text in the surface's link color with a 44px target. No arrows. An external-link icon only when the link leaves the site, tied to the last word.

### Content

- **`dot-label`.** See Signatures.
- **`record-card`.** Mist card, `card` radius, `float` shadow over a picture. Label (meta), one value (Syne), three ruled fields (Inter small), a measure strip on the story's accent.
- **`proof-card`.** Accent ground, Night text: figure in Syne, measure in Inter 600, one sentence of context, source line in meta. The source names who published the number and when.
- **`chip`.** Pill, 1px border in the surface's control border color. A tag, never a control.
- **`rows`.** A list as ruled rows with hairlines. The default for anything that is a list.
- **`alert`.** Soft fill (error-soft, success-soft, or Mist) with text and links in the alert's own strong color.

### Forms

Fields keep their own Mist fill on any ground, 12px radius, a `night-55` border, Cortez focus ring 2px at 3px offset (Bloom on dark worlds). Errors in `error` with a summary that links to each field. Every target 44 by 44px.

## Formats beyond the web

Proposed in this release. The website proves the rules on screen; these carry them to the canvases the team makes every week. Sizes are in px at the canvas size.

### Slides (16:9, 1920 by 1080)

- **Grid:** 96px margins, 12 columns, 24px gutters. The rail is columns 1 to 3. A 72px folio band at the bottom holds the logo (left) and the folio "Capptus · 2027 / 07" (right) in meta.
- **Scale:** cover 128, title 72, subtitle 40, dot label 32, figure 200 (all Syne 700); statement 44, body 28 (Inter 400), meta 18 (Inter 500). Body never under 24px: decks get read on shared screens.
- **Masters:** cover (Night with the `flood-wide` tide, or Cortez with a deep-blue gradient field at the edge; logo, title, one line), section opener (a world change with a dot label and one statement), statement (one sentence in Inter on Mist, nothing else), figure (proof card at full slide on its accent with the source line), handoff (the drawn line across the slide, three to five steps), closing (Cortez, one action).
- **Rhythm:** never two slides of the same world in a row except inside a section. One idea per slide. The deck closes on the `ribbon-night` band.

### Social (1080 by 1080, 1080 by 1350, 1080 by 1920)

The frame comes from the Color Atlas studies, which already work as posts:

- Logo top left, folio top right ("2027 / 02") in Inter 600 22px tracked 0.04em, 64px margins.
- The idea at the bottom left in Syne 700 88px, two lines at most.
- A palette dot row or a source line bottom right.
- One field in the middle: a photograph, a gradient, a tide of accent bands, a handoff drawing or a figure. One, not two.
- Stories: keep text out of the top 250px and the bottom 340px.

### Documents (Letter or A4)

Margins 22mm. Title Syne 30pt, H2 Syne 17pt, H3 Inter 600 12pt, body Inter 10.5pt on 1.5, meta Inter 500 8.5pt. Dot labels mark sections in the left margin. Tables in Inter with tabular figures and hairline rows. Client-facing Word documents follow the `capptus-doc-template` skill until it is rebuilt on these tokens (Known gaps).

## Voice inside the design

Write plainly about an action, the customer and the evidence. Show the handoff: every step has an input and a named person or system. Label invented scenarios "Ilustrativo" / "Illustrative" inside the asset. No em dashes. The website's `docs/content/voice.md` and `docs/design/anti-slop.md` hold the detailed rules.

## Do's and Don'ts

### Do

- Start every piece on Ocean Mist and choose the world on purpose.
- Use one blue action per view, with Desert Night lettering.
- Let Clay, Bloom and Oasis be whole grounds that pace the page, the deck or the feed.
- Put the dot label in the rail, one per section.
- Draw the handoff with the line, and label it "Ilustrativo" when it's made up.
- Write in es-MX first and let the Spanish set the layout.
- Give every number a source line next to it.
- Leave the logo exactly as the master file has it.
- Generate a tide from its preset, and let it enter from an edge.

### Don't

- Don't use white (`#FFFFFF`) as a ground or white text on Capptus Blue.
- Don't put an accent on a button, a link or body text.
- Don't set text on a gradient or a photograph without a plate.
- Don't set a paragraph in Syne, and don't fake bold, light or italic weights.
- Don't add a ninth color, a third family, or a new icon style.
- Don't stack two bands, slides or posts of the same ground in a row.
- Don't show a generated person as a client, a team member or a result.
- Don't redraw, recolor, stretch, outline or animate the logo. The bars alone move only while an agent works.
- Don't draw a tide by hand, set text on it, or put two in one view.
- Don't make a new gradient. Pick one of the 18.

## Responsive behavior

- Fluid type and spacing between 375 and 1440px, set in rem; nothing is lost at 320px wide, at 200% text, or with wider text spacing.
- The rail starts at 64em; below it the dot label sits above its section.
- Card grids go 3, 2, 1 columns and never leave a short last row.
- Every control is 44 by 44px. Focus is always visible: 2px ring, 3px offset.
- Motion: 140ms for a state, 220ms for a control, 320ms for an overlay, on `ease-standard`. Everything works with reduced motion and without JavaScript. Nothing loops except where the owner asked for it.

## Iteration guide (for people and agents)

1. Read this file, then `tokens/capptus-2027.json`. Use token names, never raw hex.
2. Pick the surface first (`mist`, `sand`, `cortez`, `night`, or an accent), then let its ink, muted and link colors follow.
3. Check every new color pair against `tokens/pairs.json`. If it isn't there, it doesn't ship until it's measured and added.
4. One idea, one blue action, one drawn line per view.
5. Write the copy in Spanish first; check facts against the proof inventory.
6. Run `python3 scripts/check_project.py`. Then a person looks at the result next to `index.html` and asks: with the logo covered, could this be anyone else's? If yes, it isn't done.

Prompt for an AI design or coding tool: "Use DESIGN.md as the design system. Ocean Mist ground, one Capptus Blue action with Desert Night text, Syne 700 for headlines and Inter for everything else, accents only as whole grounds, one dot label per section, no text on gradients, Spanish first."

## Known gaps and open decisions

| # | Matter | State | Who decides |
|---|---|---|---|
| 1 | A later edit of the guideline deck (2026-11-30) | Unread; built from the PDF of 2026-11-24 | Owner |
| 2 | Vector logo | None exists; PNG only | Owner, from the logo's designer |
| 3 | The logo's bars on their own | Decided 2026-12-11: approved (see The agent bars) | Owner |
| 4 | Tides as a signature | Decided 2026-12-11: adopted (see Tides). The tide chart and the line on the tide are new and not yet proven on a shipped piece | Owner, then first pieces |
| 5 | The Way icons' sand tone `#D8C5AA` | Kept inside the illustrative icons only, not in the palette | Owner |
| 6 | Generated people on Capptus's own brand | Two placements on the website by the owner; rule open | Owner |
| 7 | Pitch deck template | Still on the older Living Oasis system | Design lead, from the slide masters above |
| 8 | Word template (`capptus-doc-template` skill) | Not yet on these tokens | Owner |
| 9 | Website consumes these tokens from this repo | Recommended after the website's 1.0 launch. Until then the website stays the master on the web, and `scripts/check_website.py` fails when the two disagree | Owner and the Capptus Web project |
| 10 | Slide, social and document scales | Proposed here; not yet proven on a shipped piece | First pieces made with them |
| 11 | Real photography of Baja and of Capptus people | Decided 2026-12-11: not now. Generated place and material images stay, credited | Owner |
| 12 | Functional icons | Twelve drafts in `assets/icons/ui/`; to be refined and completed | Design lead |
