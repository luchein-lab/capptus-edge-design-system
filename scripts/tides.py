#!/usr/bin/env python3
"""Draw the Capptus tides as SVG from tokens/capptus-2027.json.

    pip install shapely        # once
    python3 scripts/tides.py   # writes assets/tides/*.svg

A tide is the drawn line with volume: bands of the palette that follow one path. Two forms:

- tongue: nested bands that enter from one edge of the canvas and end in a rounded tip
  (the Color Atlas studies "Flood tide" and "Ebb tide"). Every band keeps its share of the
  tide's width, so the bands thin together where the tide narrows.
- ribbon: bands stacked side by side along one wave, both ends off the canvas. The closing band
  of a page, a slide divider and, with widths set by numbers, a chart.

The SVGs have no background: the preset names the ground it was made for. Colors come only from
the palette, and the files are regenerated from the JSON, so a color change reaches every tide.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "tides"


def load() -> dict:
    return json.loads((ROOT / "tokens" / "capptus-2027.json").read_text(encoding="utf-8"))


def palette(data: dict) -> dict[str, str]:
    return {k: v["$value"].upper() for k, v in data["color"]["palette"].items() if not k.startswith("$")}


def catmull(points: list[tuple[float, float]], steps: int) -> list[tuple[float, float]]:
    """A smooth curve through the points (centripetal Catmull-Rom, ends repeated)."""
    pts = [points[0]] + points + [points[-1]]
    out: list[tuple[float, float]] = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for s in range(steps):
            t = s / steps
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                       + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3)
                for j in (0, 1)
            ))
    out.append(points[-1])
    return out


def interp(profile: list[list[float]], t: float) -> float:
    """Piecewise smooth value of a [[t, value], ...] profile at t."""
    for (t0, v0), (t1, v1) in zip(profile, profile[1:]):
        if t0 <= t <= t1:
            u = (t - t0) / (t1 - t0) if t1 > t0 else 0.0
            u = u * u * (3 - 2 * u)
            return v0 + (v1 - v0) * u
    return profile[-1][1]


def path_d(geom, w: float, h: float) -> str:
    from shapely.geometry import MultiPolygon, Polygon

    polys = [geom] if isinstance(geom, Polygon) else list(getattr(geom, "geoms", []))
    parts = []
    for p in polys:
        if p.is_empty or not isinstance(p, Polygon):
            continue
        for ring in [p.exterior, *p.interiors]:
            c = list(ring.coords)
            parts.append("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in c[:-1]) + "Z")
    return " ".join(parts)


def tongue(preset: dict, pal: dict[str, str]) -> str:
    from shapely.geometry import Point, box
    from shapely.ops import unary_union

    w, h = preset["size"]
    unit = min(w, h)
    pts = [(x * w, y * h) for x, y in preset["path"]]
    line = catmull(pts, 40)
    n = len(line)
    bands = preset["bands"]
    core = preset.get("core", 0.16)
    canvas = box(0, 0, w, h)
    shapes = []
    for k, _ in enumerate(bands):
        f = 1 - k * (1 - core) / (len(bands) - 1)
        circles = []
        for i, (x, y) in enumerate(line):
            r = interp(preset["width"], i / (n - 1)) * preset["radius"] * unit * f
            circles.append(Point(x, y).buffer(r, quad_segs=24))
        s = unary_union(circles).buffer(unit * 0.07, quad_segs=24).buffer(-unit * 0.07, quad_segs=24)
        shapes.append(s.intersection(canvas).simplify(0.35))
    body = "\n".join(
        f'  <path fill="{pal[c]}" d="{path_d(s, w, h)}"/>' for c, s in zip(bands, shapes)
    )
    return svg(w, h, preset, body)


def ribbon_edges(preset: dict, w: float, h: float, widths: list[float]):
    """Top-to-bottom edges of stacked bands along the wave, sampled across the canvas."""
    xs = [(-0.05 + 1.1 * i / 240) * w for i in range(241)]
    amp, freq, phase = preset["wave"]
    mid = preset.get("center", 0.5)
    swell = preset.get("swell", 0.0)
    total = sum(widths)
    edges = []
    for x in xs:
        yc = h * (mid + amp * math.sin(2 * math.pi * freq * x / w + phase))
        s = 1 + swell * math.sin(2 * math.pi * 0.5 * x / w + phase * 0.7)
        y = yc - total * s / 2
        col = [y]
        for bw in widths:
            y += bw * s
            col.append(y)
        edges.append((x, col))
    return edges


def ribbon(preset: dict, pal: dict[str, str]) -> str:
    w, h = preset["size"]
    bands = preset["bands"]
    if "values" in preset:
        span = preset["span"] * h
        tot = sum(preset["values"])
        widths = [span * v / tot for v in preset["values"]]
    else:
        widths = [preset["band"] * h] * len(bands)
    edges = ribbon_edges(preset, w, h, widths)
    paths = []
    for k, c in enumerate(bands):
        top = [(x, col[k]) for x, col in edges]
        bot = [(x, col[k + 1]) for x, col in reversed(edges)]
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in top + bot) + "Z"
        paths.append(f'  <path fill="{pal[c]}" d="{d}"/>')
    extra = ""
    if preset.get("line"):
        # The drawn line riding above the tide: same wave, a fixed gap over the top band.
        gap = preset["line"]["gap"] * h
        pts = [(x, col[0] - gap) for x, col in edges]
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        sw = preset["line"]["stroke"]
        extra += f'\n  <path fill="none" stroke="{pal["blue"]}" stroke-width="{sw}" stroke-linecap="round" d="{d}"/>'
        for frac in preset["line"]["steps"]:
            i = round(frac * (len(edges) - 1))
            x, col = edges[i]
            extra += f'\n  <circle cx="{x:.1f}" cy="{col[0] - gap:.1f}" r="{sw * 2.6:.1f}" fill="{pal["blue"]}"/>'
    return svg(w, h, preset, "\n".join(paths) + extra)


def svg(w: float, h: float, preset: dict, body: str) -> str:
    title = preset["title"]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{title}">\n'
        f"  <!-- Capptus 2027 tide, generated by scripts/tides.py from tokens/capptus-2027.json. "
        f"Ground: {preset['ground']}. Do not edit by hand. -->\n{body}\n</svg>\n"
    )


def build_all(data: dict) -> dict[str, str]:
    pal = palette(data)
    files = {}
    for name, preset in data["tide"]["presets"].items():
        for c in preset["bands"]:
            if c not in pal:
                raise SystemExit(f"tide {name}: {c} is not a palette color")
        files[f"{name}.svg"] = tongue(preset, pal) if preset["form"] == "tongue" else ribbon(preset, pal)
    return files


def main() -> None:
    try:
        import shapely  # noqa: F401
    except ImportError:
        sys.exit("scripts/tides.py needs shapely: pip install shapely")
    OUT.mkdir(parents=True, exist_ok=True)
    files = build_all(load())
    for fname, text in files.items():
        (OUT / fname).write_text(text, encoding="utf-8")
        print(f"wrote assets/tides/{fname}")


if __name__ == "__main__":
    main()
