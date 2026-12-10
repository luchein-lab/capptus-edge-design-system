# Capptus 2027 design system: instructions for agents

Read `DESIGN.md` completely before designing or building anything. Then `tokens/capptus-2027.json`.

## Rules

- `tokens/capptus-2027.json` is the source of truth. Edit it, run `python3 scripts/build_tokens.py`, then `python3 scripts/check_project.py`. Never edit `tokens/capptus-2027.css` by hand.
- Use token names, never raw hex, in anything you build from this system.
- A color pair ships only if it is in `tokens/pairs.json`. Add and measure it there first, and mirror it in the website repo's `src/data/pairs.json`.
- Capptus Blue takes Desert Night lettering. Clay, Bloom and Oasis are grounds, never buttons, links or body text.
- Preserve the logo byte for byte (`assets/logo/capptus-original.png`). Never redraw, recolor, retype, stretch or generate a substitute.
- No invented facts, client names, results or quotes. Made-up examples carry "Ilustrativo" inside the piece.
- No generated person shown as Capptus staff, a client, a testimonial or a result. Don't generate people for Capptus's own brand.
- Spanish (es-MX) first for anything the team or a client reads. No em dashes.
- Anything marked "Proposed" or listed under "Known gaps" in DESIGN.md is not approved. Don't present it as approved.
- This repository is public. No client material, proof, pricing, team information or internal notes.
- Work on a branch and open a pull request. Never push to main, never merge.
- `archive/` is history. Don't take colors, fonts or rules from it.
