#!/usr/bin/env python3
"""Render a named map with canonical geometry locked in code.

Usage:
  python3 render_map.py content.json --ascii
  python3 render_map.py content.json > map.svg
  python3 render_map.py content.json --out map.svg

Two output modes share one coordinate table. --ascii returns a fixed-width grid for
hosts that should not emit vector or generated images. The default returns SVG.

The quadrant coordinates for the scenarioDNA Culture Map, the Johari Window, and
the Greimas Semiotic Square are fixed here rather than described in prose, so the
placement cannot drift during generation. Supply content by semantic key, never by
screen position. The renderer decides where each key lands.

content.json:
{
  "map": "culture" | "johari" | "greimas",
  "title": "optional headline",
  "subtitle": "optional line under the title",
  "cells": {
    "residual":   ["short line", "short line"],
    "dominant":   ["..."],
    "disruptive": ["..."],
    "emergent":   ["..."]
  },
  "accent": "emergent",
  "show_archetypes": false,
  "show_halves": false
}

Keys per map:
  culture  -> residual, dominant, disruptive, emergent
  johari   -> open, blind, hidden, unknown
  greimas  -> s1, s2, not_s2, not_s1

"show_archetypes" (culture only) prints each quadrant's three fixed archetypes in
drawing order (left to right, by position) under its label, so each archetype sits
above or below its tension partner. "show_halves" (culture only) adds Mainstream / Subculture
to the Static / Progressive pole labels. Neither changes a placement.

"accent" is optional and names one quadrant to mark, for the story space or term
the argument turns on. SVG output is 1920x1080 on the house palette.
"""

from __future__ import annotations

import argparse
import html
import json
import sys

# Canonical geometry. TL, TR, BL, BR. Do not reorder.
MAPS = {
    "culture": {
        "name": "scenarioDNA Culture Map",
        "x_left": "Analytic",
        "x_right": "Expressive",
        "y_top": "Static",
        "y_bottom": "Progressive",
        "quadrants": [
            ("TL", "residual", "Residual"),
            ("TR", "dominant", "Dominant"),
            ("BL", "disruptive", "Disruptive"),
            ("BR", "emergent", "Emergent"),
        ],
    },
    "johari": {
        "name": "Johari Window",
        "x_left": "Known to self",
        "x_right": "Not known to self",
        "y_top": "Known to others",
        "y_bottom": "Not known to others",
        "quadrants": [
            ("TL", "open", "Open / Arena"),
            ("TR", "blind", "Blind / Blindspot"),
            ("BL", "hidden", "Hidden / Facade"),
            ("BR", "unknown", "Unknown"),
        ],
    },
    "greimas": {
        "name": "Greimas Semiotic Square",
        "x_left": "",
        "x_right": "",
        "y_top": "contrariety",
        "y_bottom": "subcontrariety",
        "quadrants": [
            ("TL", "s1", "S1"),
            ("TR", "s2", "S2"),
            ("BL", "not_s2", "not-S2"),
            ("BR", "not_s1", "not-S1"),
        ],
    },
}

GROUND = "#F7F4EE"
INK = "#111111"
ACCENT = "#E2521B"
MUTED = "#7A756D"
TYPE = "'HelveticaNeue-CondensedBold', 'Helvetica Neue', 'DejaVu Sans Condensed', 'Arial Narrow', sans-serif"

W, H = 1920, 1080
BOX = {"x": 400, "y": 280, "w": 1120, "h": 640}


def wrap(text: str, limit: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = f"{cur} {w_}".strip()
        if len(trial) <= limit:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def esc(s: str) -> str:
    return html.escape(str(s), quote=False)


AXIS_FIELDS = ("x_left", "x_right", "y_top", "y_bottom")

# Half names and older wording for the Culture Map Y axis. Mainstream and Subculture
# name the halves above and below the X axis (Global Method Layer Section 1.1.3); norm
# affirmation / resistance is old wording. Either way, draw the canonical pole label
# and say so, rather than refusing the map.
HALF_NAMES = {
    "culture": {"y_top": ("mainstream",), "y_bottom": ("subculture",)},
}
LEGACY_AXES = {
    "culture": {
        "y_top": ("norm affirmation",),
        "y_bottom": ("norm resistance",),
    },
}

# Twelve Jungian archetypes fixed to their quadrants, in drawing order: left to right
# by position (Section 1.1.3). Along the top row language runs right to left, so
# Residual and Dominant read in reverse of their language order.
# Shown only when the spec sets "show_archetypes": true. Never reassigned.
ARCHETYPES = {
    "residual": ("Everyman", "Ruler", "Caregiver"),
    "dominant": ("Innocent", "Lover", "Hero"),
    "emergent": ("Explorer", "Creator", "Jester"),
    "disruptive": ("Rebel", "Sage", "Magician"),
}
HALVES = {"y_top": "Mainstream", "y_bottom": "Subculture"}


def normalize_axis(value: str) -> str:
    return " ".join(str(value).strip().casefold().split())


def check_axes(spec: dict) -> None:
    """Compare complete labels; substring matching confuses known with not known."""
    key = spec.get("map", "culture").lower()
    if key not in MAPS:
        raise SystemExit(f"unknown map '{key}'")
    m = MAPS[key]
    supplied = dict(spec.get("axes") or {})
    supplied.update({f: spec[f] for f in AXIS_FIELDS if f in spec})
    aliases = {
        ("culture", "y_top"): {"mainstream": "half", "static (mainstream)": "half",
            "static (above the x axis: mainstream)": "half", "norm affirmation": "old",
            "mainstream / norm affirmation": "old"},
        ("culture", "y_bottom"): {"subculture": "half", "progressive (subculture)": "half",
            "progressive (below the x axis: subculture)": "half", "norm resistance": "old",
            "subculture / norm resistance": "old"},
    }
    bad = []
    for f, value in supplied.items():
        if f not in AXIS_FIELDS:
            bad.append(f"unknown axis field '{f}'")
            continue
        got, want = normalize_axis(value), normalize_axis(m[f])
        if got == want:
            continue
        alias = aliases.get((key, f), {}).get(got)
        if alias:
            note = "names a half, not a pole" if alias == "half" else "old axis wording"
            sys.stderr.write(f"note: '{value}' {note}; axis drawn as '{m[f]}'\n")
            continue
        bad.append(f"{f}: got '{value}', canonical is '{m[f]}'")
    if bad and not spec.get("noncanonical_ok"):
        raise SystemExit("NONCANONICAL AXES - check the placements before rendering:\n  " + "\n  ".join(bad))


def display_map(spec: dict) -> dict:
    """Critique exports keep supplied labels and explicitly identify their status."""
    check_axes(spec)
    m = dict(MAPS[spec.get("map", "culture").lower()])
    if spec.get("noncanonical_ok"):
        supplied = dict(spec.get("axes") or {})
        supplied.update({f: spec[f] for f in AXIS_FIELDS if f in spec})
        for f in AXIS_FIELDS:
            if f in supplied:
                m[f] = str(supplied[f])
    return m


def output_cells(spec: dict, m: dict) -> dict:
    # Lazy import shares the table renderer's status and provenance rules.
    from render_map_table import empty_text, check_provenance
    cells = dict(spec.get("cells", {}) or {})
    valid = {q[1] for q in m["quadrants"]}
    status = spec.get("status", {}) or {}
    unknown = (set(cells) | set(status)) - valid
    if unknown:
        raise SystemExit("unknown cell key(s): " + ", ".join(sorted(unknown)))
    check_provenance(spec, cells)
    for cell in valid:
        if cell in status or not cells.get(cell):
            text = empty_text(cell, cells, status)
            if not cells.get(cell):
                cells[cell] = [text]
    return cells


def pole_labels(key: str, m: dict, spec: dict) -> tuple[str, str]:
    if key == "culture" and spec.get("show_halves") and not spec.get("noncanonical_ok"):
        return (f"{m['y_top']} (above the X axis: {HALVES['y_top']})",
                f"{m['y_bottom']} (below the X axis: {HALVES['y_bottom']})")
    return m["y_top"], m["y_bottom"]


def render(spec: dict) -> str:
    key = spec.get("map", "culture").lower()
    if key not in MAPS:
        raise SystemExit(f"unknown map '{key}'. Use one of: {', '.join(MAPS)}")
    m = display_map(spec)
    cells = output_cells(spec, m)
    accent = (spec.get("accent") or "").lower()

    unknown = [k for k in cells if k not in {q[1] for q in m["quadrants"]}]
    if unknown:
        raise SystemExit(
            f"unknown cell key(s) for {key}: {', '.join(unknown)}. "
            f"Valid keys: {', '.join(q[1] for q in m['quadrants'])}"
        )

    x0, y0 = BOX["x"], BOX["y"]
    hw, hh = BOX["w"] / 2, BOX["h"] / 2
    origin = {
        "TL": (x0, y0),
        "TR": (x0 + hw, y0),
        "BL": (x0, y0 + hh),
        "BR": (x0 + hw, y0 + hh),
    }

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'font-family="{TYPE}">',
        f'<rect width="{W}" height="{H}" fill="{GROUND}"/>',
    ]

    title = spec.get("title") or m["name"]
    if spec.get("noncanonical_ok"):
        title = "NONCANONICAL CRITIQUE: " + title
    out.append(
        f'<text x="120" y="140" font-size="64" font-weight="700" fill="{INK}" '
        f'letter-spacing="-1">{esc(title)}</text>'
    )
    if spec.get("subtitle"):
        out.append(
            f'<text x="120" y="190" font-size="28" fill="{MUTED}">{esc(spec["subtitle"])}</text>'
        )
    out.append(f'<rect x="120" y="212" width="1680" height="2" fill="{INK}"/>')

    for coord, ckey, label in m["quadrants"]:
        ox, oy = origin[coord]
        is_accent = ckey == accent
        out.append(
            f'<rect x="{ox}" y="{oy}" width="{hw}" height="{hh}" fill="none" '
            f'stroke="{INK}" stroke-width="2"/>'
        )
        if is_accent:
            out.append(f'<rect x="{ox}" y="{oy}" width="{hw}" height="8" fill="{ACCENT}"/>')
        out.append(
            f'<text x="{ox + 36}" y="{oy + 70}" font-size="38" font-weight="700" '
            f'fill="{ACCENT if is_accent else INK}">{esc(label)}</text>'
        )
        ty = oy + 130
        if key == "culture" and spec.get("show_archetypes"):
            out.append(
                f'<text x="{ox + 36}" y="{oy + 108}" font-size="22" fill="{MUTED}">'
                f'{esc(", ".join(ARCHETYPES[ckey]))}</text>'
            )
            ty = oy + 150
        for line in cells.get(ckey, []) or []:
            for seg in wrap(str(line), 34):
                if ty > oy + hh - 34 or len(seg) > 34:
                    raise SystemExit(f"MAP OVERFLOW in {ckey}: content cannot fit without loss. "
                                     "Use render_map_table.py or the editable notebook; do not omit items.")
                out.append(
                    f'<text x="{ox + 36}" y="{ty}" font-size="24" fill="{INK}">{esc(seg)}</text>'
                )
                ty += 34
            ty += 14

    cx = x0 + BOX["w"] / 2
    cy = y0 + BOX["h"] / 2
    y_top, y_bottom = pole_labels(key, m, spec)
    out.append(
        f'<text x="{cx}" y="{y0 - 26}" font-size="24" fill="{MUTED}" text-anchor="middle">'
        f'{esc(y_top)}</text>'
    )
    out.append(
        f'<text x="{cx}" y="{y0 + BOX["h"] + 48}" font-size="24" fill="{MUTED}" '
        f'text-anchor="middle">{esc(y_bottom)}</text>'
    )
    if m["x_left"]:
        out.append(
            f'<text transform="translate({x0 - 34},{cy}) rotate(-90)" font-size="24" '
            f'fill="{MUTED}" text-anchor="middle">{esc(m["x_left"])}</text>'
        )
        out.append(
            f'<text transform="translate({x0 + BOX["w"] + 52},{cy}) rotate(90)" font-size="24" '
            f'fill="{MUTED}" text-anchor="middle">{esc(m["x_right"])}</text>'
        )

    if spec.get("footer"):
        out.append(
            f'<text x="120" y="{H - 48}" font-size="22" fill="{MUTED}">{esc(spec["footer"])}</text>'
        )

    out.append("</svg>")
    return "\n".join(out)


def render_ascii(spec: dict, width: int = 78) -> str:
    """Fixed-width grid using the same coordinate table as the SVG path."""
    key = spec.get("map", "culture").lower()
    if key not in MAPS:
        raise SystemExit(f"unknown map '{key}'. Use one of: {', '.join(MAPS)}")
    m = display_map(spec)
    cells = output_cells(spec, m)
    accent = (spec.get("accent") or "").lower()

    valid = {q[1] for q in m["quadrants"]}
    unknown = [k for k in cells if k not in valid]
    if unknown:
        raise SystemExit(
            f"unknown cell key(s) for {key}: {', '.join(unknown)}. "
            f"Valid keys: {', '.join(q[1] for q in m['quadrants'])}"
        )

    col = max(24, (width - 5) // 2)
    by_coord = {q[0]: q for q in m["quadrants"]}

    def block(coord: str) -> list[str]:
        _, ckey, label = by_coord[coord]
        head = f"{label} *" if ckey == accent else label
        lines = [head, "-" * len(head)]
        if key == "culture" and spec.get("show_archetypes"):
            lines.append(", ".join(ARCHETYPES[ckey]))
        for line in cells.get(ckey, []) or []:
            for seg in wrap(str(line), col - 2):
                lines.append(seg)
        return lines

    out: list[str] = []
    title = spec.get("title") or m["name"]
    if spec.get("noncanonical_ok"):
        title = "NONCANONICAL CRITIQUE: " + title
    out.append(title)
    if spec.get("subtitle"):
        out.append(str(spec["subtitle"]))
    out.append("=" * min(width, max(len(title), 12)))
    out.append("")
    y_top, y_bottom = pole_labels(key, m, spec)
    out.append(f"TOP: {y_top}".center(col * 2 + 5).rstrip())
    out.append("")

    bar = "+" + "-" * (col + 2) + "+" + "-" * (col + 2) + "+"
    out.append(bar)
    for top, bottom in (("TL", "TR"), ("BL", "BR")):
        left, right = block(top), block(bottom)
        for i in range(max(len(left), len(right))):
            l = left[i] if i < len(left) else ""
            r = right[i] if i < len(right) else ""
            out.append(f"| {l:<{col}} | {r:<{col}} |")
        out.append(bar)

    out.append("")
    out.append(f"BOTTOM: {y_bottom}".center(col * 2 + 5).rstrip())
    if m["x_left"]:
        out.append("")
        out.append(f"LEFT: {m['x_left']}    RIGHT: {m['x_right']}")
    if spec.get("footer"):
        out.append("")
        out.append(str(spec["footer"]))
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("spec", help="path to content JSON, or - for stdin")
    ap.add_argument("--out", help="write output here instead of stdout")
    ap.add_argument("--ascii", action="store_true", help="render a fixed-width grid instead of SVG")
    ap.add_argument("--width", type=int, default=78, help="column width for --ascii")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.spec == "-" else open(args.spec, encoding="utf-8").read()
    spec = json.loads(raw)
    check_axes(spec)
    text = render_ascii(spec, args.width) if args.ascii else render(spec)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
