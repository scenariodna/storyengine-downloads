#!/usr/bin/env python3
"""Render a named map as a colored table, with canonical geometry locked in code.

Usage:
  python3 render_map_table.py content.json                 # markdown table for the chat
  python3 render_map_table.py content.json --html --out map.html
  python3 render_map_table.py content.json --fragment      # HTML table only, for a file or plate
  python3 render_map_table.py content.json --widget        # compact HTML for the chat's inline visual
  python3 render_map_table.py content.json --fragment --size presentation   # for a 1920x1080 plate
  python3 render_map_table.py content.json --png map.png   # needs a rasterizer; see render_plate.py --check

This is the table companion to render_map.py. It takes the same content.json and
reuses that script's coordinate table, archetype drawing order and axis check, so a
placement cannot drift between the two. render_map.py is left untouched because it
is kept byte-identical with the other scenarioDNA skills; it ignores "status", so use
this script whenever an empty cell's meaning has to survive.

Adapted for the Final Futures Project Coach (Claude edition) from StoryEngine
Workshop 2.5.3: project material is usually the student's own notes, so the
not-addressed wording names "the supplied material" (or the material you name), an
optional "key" line prints directly above the map, and an item that starts with
"StoryEngine:" is refused unless the content file declares "storyengine_material": true.

The markdown output works on any host and any plan: a 2x2 table with a color
square in each cell and the axis poles on the row and column headers. The HTML
output is the same table with filled cells, for a file, an artifact or an inline
visual. Neither output is SVG.

Colors are assigned to a cell key, never to a screen position. Change them in
PALETTE below; nothing else depends on them.

An empty cell prints its status, taken from the optional "status" object in the
content file (see STATUS below). With no status it prints neutral wording. The
script never says a search happened unless search terms were supplied.

Status entries:
  "not_addressed"                                   Not addressed in the supplied material.
  {"status": "not_addressed", "material": "your notes"}   Not addressed in your notes.
  "not_analyzed"                                    Not yet analyzed.
  {"status": "searched", "terms": "a, b"}           Searched: a, b. Nothing placed.
  {"status": "open", "question": "..."}             Left open: ...
  {"status": "target", "target": "..."}             Open: ... (a search target)
"""

from __future__ import annotations

import argparse
import html
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from render_map import ARCHETYPES, HALVES, MAPS, check_axes  # noqa: E402

# key -> (chat marker, cell fill, heading color)
PALETTE = {
    "culture": {
        "residual": ("\U0001F7E6", "#D6E4F5", "#1F4E8C"),
        "dominant": ("\U0001F7E5", "#F8D5CF", "#A32A1B"),
        "disruptive": ("\U0001F7E9", "#D3EBD5", "#1E6B33"),
        "emergent": ("\U0001F7EA", "#E2D6F2", "#5B2E91"),
    },
    "johari": {
        "open": ("\U0001F7E9", "#D3EBD5", "#1E6B33"),
        "blind": ("\U0001F7E8", "#F8EAB5", "#7A5B00"),
        "hidden": ("\U0001F7E7", "#F9DCBC", "#9A4A00"),
        "unknown": ("⬜", "#E6E3DD", "#4A4640"),
    },
    "greimas": {
        "s1": ("\U0001F7E6", "#D6E4F5", "#1F4E8C"),
        "s2": ("\U0001F7E5", "#F8D5CF", "#A32A1B"),
        "not_s2": ("\U0001F7E7", "#F9DCBC", "#9A4A00"),
        "not_s1": ("\U0001F7EA", "#E2D6F2", "#5B2E91"),
    },
}

# Empty-cell wording. "searched" needs "terms"; "open" needs "question".
STATUS = {
    "not_addressed": "Not addressed in {material}.",
    "not_analyzed": "Not yet analyzed.",
    "searched": "Searched: {terms}. Nothing placed.",
    "open": "Left open: {question}",
    "target": "Open: {target}",
}
NEUTRAL = "No items placed."
DEFAULT_MATERIAL = "the supplied material"
SE_PREFIX = "storyengine:"

# Type sizes in px: (axis label, cell label, archetypes, items, empty note, footnote)
SIZES = {
    "chat": (13, 17, 13, 15, 14, 13),
    "presentation": (20, 28, 20, 22, 20, 18),
}
# Row-heading column width and minimum cell height per size. The presentation heading
# column is wider so "(MAINSTREAM)" and "(SUBCULTURE)" never run into the cells: a
# defect found by looking at a rendered 1920 x 1080 plate, which check_plate.py cannot see.
LAYOUT = {
    "chat": {"head_col": "12%", "min_h": 0, "spacing": ".06em"},
    "presentation": {"head_col": "19%", "min_h": 260, "spacing": ".04em"},
}
INK = "#111111"
MUTED = "#6B665E"
GROUND = "#F7F4EE"
FONT = "'Helvetica Neue', Helvetica, Arial, sans-serif"

GREIMAS_NOTE = (
    "Top row: contraries. Bottom row: subcontraries. Diagonals: contradictions "
    "(S1 vs not-S1, S2 vs not-S2). Verticals: implication (S1 to not-S2, S2 to not-S1)."
)


def load(spec: dict):
    key = spec.get("map", "culture").lower()
    if key not in MAPS:
        raise SystemExit(f"unknown map '{key}'. Use one of: {', '.join(MAPS)}")
    m = MAPS[key]
    cells = spec.get("cells", {}) or {}
    valid = [q[1] for q in m["quadrants"]]
    unknown = [k for k in cells if k not in valid]
    if unknown:
        raise SystemExit(
            f"unknown cell key(s) for {key}: {', '.join(unknown)}. Valid keys: {', '.join(valid)}"
        )
    status = spec.get("status", {}) or {}
    bad = [k for k in status if k not in valid]
    if bad:
        raise SystemExit(
            f"unknown status key(s) for {key}: {', '.join(bad)}. Valid keys: {', '.join(valid)}"
        )
    for ckey, st in status.items():
        empty_text(ckey, cells, status)  # validates each status entry
    check_provenance(spec, cells)
    by_coord = {q[0]: q for q in m["quadrants"]}
    return key, m, cells, by_coord


def check_provenance(spec: dict, cells: dict) -> None:
    """Refuse a StoryEngine: label unless the content file says StoryEngine material was supplied.

    Ordinary student notes must never be presented as StoryEngine output.
    """
    labelled = [str(x) for items in cells.values() for x in (items or [])
                if str(x).strip().lower().startswith(SE_PREFIX)]
    if labelled and spec.get("storyengine_material") is not True:
        raise SystemExit(
            "item(s) labelled 'StoryEngine:' but the content file does not declare "
            "\"storyengine_material\": true. Use 'Student:' for the student's own notes, "
            "or declare the StoryEngine material: " + "; ".join(labelled[:3]))


def filled(ckey: str, cells: dict) -> list[str]:
    return [str(x).strip() for x in (cells.get(ckey) or []) if str(x).strip()]


def empty_text(ckey: str, cells: dict, status: dict) -> str:
    """Wording for an empty cell. Refuses a status on a filled cell and a search with no terms."""
    st = status.get(ckey)
    if st is None:
        return NEUTRAL
    if isinstance(st, str):
        st = {"status": st}
    kind = str(st.get("status", "")).strip().lower()
    if kind not in STATUS:
        raise SystemExit(f"cell '{ckey}': status must be one of {', '.join(STATUS)}")
    if filled(ckey, cells):
        raise SystemExit(f"cell '{ckey}' has items and a status; give one or the other")
    if kind == "searched":
        terms = str(st.get("terms", "")).strip()
        if not terms:
            raise SystemExit(f"cell '{ckey}': status 'searched' needs the search terms in \"terms\"")
        return STATUS[kind].format(terms=terms.rstrip("."))
    if kind == "open":
        question = str(st.get("question", "")).strip()
        if not question:
            raise SystemExit(f"cell '{ckey}': status 'open' needs the open question in \"question\"")
        if question[-1] not in ".?!":
            question += "."
        return STATUS[kind].format(question=question)
    if kind == "target":
        target = str(st.get("target", "")).strip()
        if not target:
            raise SystemExit(f"cell '{ckey}': status 'target' needs the search target in \"target\"")
        if target[-1] not in ".?!":
            target += "."
        return STATUS[kind].format(target=target)
    if kind == "not_addressed":
        material = str(st.get("material", "")).strip().rstrip(".") or DEFAULT_MATERIAL
        return STATUS[kind].format(material=material)
    return STATUS[kind]


def row_heads(key: str, m: dict) -> tuple[str, str]:
    """Row headings with their arrows. The Greimas square has relations, not axes, so no arrows."""
    if key == "culture":
        return (f"▲ {m['y_top']} ({HALVES['y_top']})", f"▼ {m['y_bottom']} ({HALVES['y_bottom']})")
    if key == "greimas":
        return "Contraries", "Subcontraries"
    return f"▲ {m['y_top']}", f"▼ {m['y_bottom']}"


def md_cell(text: str) -> str:
    return str(text).replace("|", "/").replace("\n", " ").strip()


def render_md(spec: dict) -> str:
    key, m, cells, by_coord = load(spec)
    accent = (spec.get("accent") or "").lower()
    top, bottom = row_heads(key, m)

    def cell(coord: str) -> str:
        _, ckey, label = by_coord[coord]
        marker = PALETTE[key][ckey][0]
        head = f"{marker} **{label.upper()}**" + (" ◆" if ckey == accent else "")
        parts = [head]
        if key == "culture" and spec.get("show_archetypes", True):
            parts.append(f"*{', '.join(ARCHETYPES[ckey])}*")
        lines = [md_cell(x) for x in filled(ckey, cells)]
        if lines:
            parts.extend(f"• {x}" for x in lines)
        else:
            parts.append(f"*{md_cell(empty_text(ckey, cells, spec.get('status', {}) or {}))}*")
        return "<br>".join(parts)

    out = []
    title = spec.get("title") or m["name"]
    out.append(f"**{md_cell(title)}**")
    if spec.get("subtitle"):
        out.append(md_cell(spec["subtitle"]))
    out.append("")
    if spec.get("key"):
        out.append(f"*{md_cell(spec['key'])}*")
        out.append("")
    left = f"◀ {m['x_left']}" if m["x_left"] else " "
    right = f"{m['x_right']} ▶" if m["x_right"] else " "
    out.append(f"|  | {left} | {right} |")
    out.append("| --- | --- | --- |")
    out.append(f"| **{top}** | {cell('TL')} | {cell('TR')} |")
    out.append(f"| **{bottom}** | {cell('BL')} | {cell('BR')} |")
    out.append("")
    if key == "greimas":
        out.append(GREIMAS_NOTE)
    if accent:
        out.append("◆ marks the cell the argument turns on.")
    if spec.get("footer"):
        out.append(md_cell(spec["footer"]))
    return "\n".join(out).rstrip() + "\n"


def esc(s) -> str:
    return html.escape(str(s), quote=False)


# Epistemic markers get a face that is known to carry them; text faces often lack ◐.
MARKERS = "●◐○"
SYMBOL_FONT = "'DejaVu Sans', 'Segoe UI Symbol', 'Noto Sans Symbols 2', sans-serif"


def esc_item(s) -> str:
    out = esc(s)
    for mk in MARKERS:
        out = out.replace(mk, f'<span style="font-family:{SYMBOL_FONT};">{mk}</span>')
    return out


def render_fragment(spec: dict, size: str = "chat") -> str:
    key, m, cells, by_coord = load(spec)
    if size not in SIZES:
        raise SystemExit(f"unknown size '{size}'. Use one of: {', '.join(SIZES)}")
    ax, lab, arc, item, note, foot = SIZES[size]
    lay = LAYOUT[size]
    pad = "16px 18px" if size == "chat" else "22px 26px"
    status = spec.get("status", {}) or {}
    accent = (spec.get("accent") or "").lower()
    top, bottom = row_heads(key, m)
    th = (f"padding:10px 12px;font:600 {ax}px/1.3 {FONT};color:{MUTED};text-transform:uppercase;"
          f"letter-spacing:{lay['spacing']};text-align:center;background:transparent;border:0;")

    def head_html(text: str) -> str:
        # keep the pole and its half on separate lines: "STATIC" / "(MAINSTREAM)"
        return esc(text).replace(" (", "<br>(")

    def cell(coord: str) -> str:
        _, ckey, label = by_coord[coord]
        _, fill, head = PALETTE[key][ckey]
        border = f"3px solid {head}" if ckey == accent else "1px solid #FFFFFF"
        parts = [f'<div style="font:700 {lab}px {FONT};color:{head};letter-spacing:.04em;'
                 f'margin-bottom:4px;">{esc(label.upper())}</div>']
        if key == "culture" and spec.get("show_archetypes", True):
            parts.append(f'<div style="font:italic {arc}px {FONT};color:{MUTED};margin-bottom:8px;">'
                         f'{esc(", ".join(ARCHETYPES[ckey]))}</div>')
        lines = filled(ckey, cells)
        if lines:
            items = "".join(f'<li style="margin:0 0 5px 0;">{esc_item(x)}</li>' for x in lines)
            parts.append(f'<ul style="margin:6px 0 0 0;padding-left:18px;font:{item}px/1.4 {FONT};'
                         f'color:{INK};">{items}</ul>')
        else:
            parts.append(f'<div style="font:italic {note}px {FONT};color:{MUTED};margin-top:6px;">'
                         f'{esc(empty_text(ckey, cells, status))}</div>')
        min_h = f"height:{lay['min_h']}px;" if lay["min_h"] else ""
        return (f'<td style="vertical-align:top;padding:{pad};background:{fill};{min_h}'
                f'border:{border};">{"".join(parts)}</td>')

    left = f"&#9664; {esc(m['x_left'])}" if m["x_left"] else ""
    right = f"{esc(m['x_right'])} &#9654;" if m["x_right"] else ""
    rows = []
    if spec.get("key"):
        rows.append(f'<p style="font:italic {foot}px/1.4 {FONT};color:{MUTED};margin:0 4px 8px;">'
                    f'{esc_item(spec["key"])}</p>')
    rows += [
        f'<table style="border-collapse:separate;border-spacing:4px;width:100%;'
        f'table-layout:fixed;color:{INK};">',
        f'<tr><th style="{th}width:{lay["head_col"]};"></th><th style="{th}">{left}</th>'
        f'<th style="{th}">{right}</th></tr>',
        f'<tr><th style="{th}">{head_html(top)}</th>{cell("TL")}{cell("TR")}</tr>',
        f'<tr><th style="{th}">{head_html(bottom)}</th>{cell("BL")}{cell("BR")}</tr>',
        "</table>",
    ]
    notes = []
    if key == "greimas":
        notes.append(GREIMAS_NOTE)
    if spec.get("footer"):
        notes.append(str(spec["footer"]))
    for n in notes:
        rows.append(f'<p style="font:{foot}px/1.4 {FONT};color:{MUTED};margin:10px 4px 0;">{esc(n)}</p>')
    return "\n".join(rows)


WIDGET_CSS = (
    ".m{border-collapse:separate;border-spacing:12px;width:100%;table-layout:fixed}"
    ".m th{font-size:12px;font-weight:400;color:var(--text-secondary);padding:6px 4px;text-align:center}"
    ".m th.n{font-weight:500;color:var(--text-primary);text-align:left}"
    ".m td{vertical-align:top;padding:22px 24px;border-radius:8px}"
    ".m b{display:block;font-size:15px;font-weight:500;margin-bottom:4px}"
    ".m ul{margin:0;padding-left:16px;font-size:13px;line-height:1.45;color:#111111}"
    ".m li{margin:0 0 4px}.m .a{font-size:12px;font-style:italic;color:#4A4640;margin-bottom:6px}"
    ".m .o{font-style:italic;color:#4A4640}.m .e{font-size:13px;font-style:italic;color:#4A4640}"
    f".m .s{{font-family:{SYMBOL_FONT}}}"
    ".m p{font-size:12px;color:var(--text-secondary);margin:8px 4px 0}"
)


def render_widget(spec: dict) -> str:
    """Compact HTML for the chat's inline visual (the Visualizer). Same geometry, fills and
    statuses as the other outputs; one short style block instead of inline styles on every
    cell, regular and medium weights only, sentence-case labels, and the map's name in the
    empty corner so two maps in one reply are never read as one."""
    key, m, cells, by_coord = load(spec)
    status = spec.get("status", {}) or {}
    accent = (spec.get("accent") or "").lower()
    top, bottom = row_heads(key, m)
    name = spec.get("title") or m["name"]

    def item(x: str) -> str:
        body = esc(x)
        for mk in MARKERS:
            body = body.replace(mk, f'<span class="s">{mk}</span>')
        cls = ' class="o"' if x.lower().startswith("open:") else ""
        return f"<li{cls}>{body}</li>"

    def cell(coord: str) -> str:
        _, ckey, label = by_coord[coord]
        _, fill, head = PALETTE[key][ckey]
        border = f";outline:2px solid {head}" if ckey == accent else ""
        parts = [f'<b style="color:{head}">{esc(label)}</b>']
        if key == "culture" and spec.get("show_archetypes", True):
            parts.append(f'<div class="a">{esc(", ".join(ARCHETYPES[ckey]))}</div>')
        lines = filled(ckey, cells)
        if lines:
            parts.append("<ul>" + "".join(item(x) for x in lines) + "</ul>")
        else:
            parts.append(f'<div class="e">{esc(empty_text(ckey, cells, status))}</div>')
        return f'<td style="background:{fill}{border}">{"".join(parts)}</td>'

    left = f"&#9664; {esc(m['x_left'])}" if m["x_left"] else ""
    right = f"{esc(m['x_right'])} &#9654;" if m["x_right"] else ""
    out = [
        f'<h2 class="sr-only">{esc(name)}, drawn with canonical geometry.</h2>',
        f"<style>{WIDGET_CSS}</style>",
        '<table class="m">',
        f'<tr><th class="n" style="width:15%">{esc(name)}</th><th>{left}</th><th>{right}</th></tr>',
        f"<tr><th>{esc(top).replace(' (', '<br>(')}</th>{cell('TL')}{cell('TR')}</tr>",
        f"<tr><th>{esc(bottom).replace(' (', '<br>(')}</th>{cell('BL')}{cell('BR')}</tr>",
        "</table>",
    ]
    if key == "greimas":
        out.append(f"<p>{esc(GREIMAS_NOTE)}</p>")
    if spec.get("footer"):
        out.append(f"<p>{esc(spec['footer'])}</p>")
    return "\n".join(out)


def render_html(spec: dict, size: str = "chat") -> str:
    key, m, _, _ = load(spec)
    title = spec.get("title") or m["name"]
    sub = (f'<p style="font:18px {FONT};color:{MUTED};margin:6px 0 0;">{esc(spec["subtitle"])}</p>'
           if spec.get("subtitle") else "")
    return (
        "<!DOCTYPE html>\n<html><head><meta charset=\"utf-8\">"
        f"<title>{esc(title)}</title></head>\n"
        f'<body style="margin:0;padding:40px 48px;background:{GROUND};">\n'
        f'<h1 style="font:700 34px {FONT};color:{INK};margin:0;">{esc(title)}</h1>{sub}\n'
        f'<div style="height:2px;background:{INK};margin:18px 0 22px;"></div>\n'
        f"{render_fragment(spec, size)}\n</body></html>\n"
    )


def write_png(spec: dict, dest: str, width: int, size: str = "chat") -> None:
    from render_plate import find_rasterizer, rasterize  # same folder
    tool = find_rasterizer()
    if tool is None:
        raise SystemExit("No rasterizer found (wkhtmltoimage, Chrome or Chromium). "
                         "Deliver the HTML file or the markdown table, and say no PNG was made.")
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "map.html"
        page.write_text(render_html(spec, size), encoding="utf-8")
        rasterize(tool, page, pathlib.Path(dest), width, None)
    try:  # shrink the file when Pillow is present; the PNG is valid either way
        from PIL import Image
        Image.open(dest).convert("RGB").save(dest, optimize=True)
    except Exception:
        pass
    print(f"{dest} written with {tool[0]}. Open it and look before presenting it.", file=sys.stderr)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", help="path to content JSON, or - for stdin")
    ap.add_argument("--html", action="store_true", help="full HTML page with filled cells")
    ap.add_argument("--fragment", action="store_true", help="HTML table only, no page shell")
    ap.add_argument("--widget", action="store_true", help="compact HTML for the inline visual in chat")
    ap.add_argument("--size", choices=sorted(SIZES), default="chat",
                    help="type scale for --html, --fragment and --png; use presentation inside a plate")
    ap.add_argument("--png", help="also write a PNG of the HTML table here")
    ap.add_argument("--width", type=int, default=1400, help="pixel width for --png")
    ap.add_argument("--out", help="write the text output here instead of stdout")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.spec == "-" else open(args.spec, encoding="utf-8").read()
    spec = json.loads(raw)
    check_axes(spec)

    if args.widget:
        text = render_widget(spec) + "\n"
    elif args.fragment:
        text = render_fragment(spec, args.size) + "\n"
    elif args.html:
        text = render_html(spec, args.size)
    else:
        text = render_md(spec)

    if args.png:
        write_png(spec, args.png, args.width, args.size)
    if args.out:
        pathlib.Path(args.out).write_text(text, encoding="utf-8")
    elif not args.png or args.html or args.fragment or args.widget:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
