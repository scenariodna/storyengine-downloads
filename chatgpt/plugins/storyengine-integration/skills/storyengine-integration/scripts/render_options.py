#!/usr/bin/env python3
"""Render the next-step option cards as one small inline visual.

Usage:
  python3 render_options.py options.json

options.json:
  {
    "heading": "Where this can go",            # optional; default "Where this can go"
    "cards": [                                 # two or three cards, exactly one suggested
      {
        "title": "A · Test the explanation",
        "suggested": true,
        "why": "it tests what the record leaves most open: who the guests are",
        "outcome": "which hypothesis holds, and for whom",   # optional
        "items": [
          {"name": "Diagnostic → \\"Subculture Identification\\"", "note": "sober, sober-curious and mixed groups"},
          {"name": "Contrarian → \\"Red Teaming + Semiotic Inversion\\"", "note": "attack the leading hypothesis"}
        ],
        "grows": "competing hypotheses"
      }
    ]
  }

Shared by StoryEngine Integration (Pathways) and StoryEngine Workshop (Other directions);
see references/research-record.md, Option cards. Pass the output to the Visualizer unchanged.
"""

from __future__ import annotations

import html
import json
import pathlib
import sys

CSS = (
    ".oc{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:12px}"
    ".oc .c{background:var(--bg-neutral,color-mix(in srgb,currentColor 6%,transparent));border-radius:12px;padding:14px 16px}"
    ".oc .c.s{border:1px solid #D85A30}"
    ".oc .b{display:inline-block;font-size:11px;font-weight:500;color:#fff;background:#D85A30;border-radius:999px;padding:2px 9px;margin:0 0 6px}"
    ".oc .w{font-size:12px;color:#D85A30;margin:0 0 6px;text-wrap:pretty}"
    ".oc .t{font-size:15px;font-weight:500;margin:0 0 4px;color:var(--text-primary,currentColor)}"
    ".oc .o{font-size:12px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:0 0 8px}"
    ".oc .i{font-size:13px;line-height:1.45;margin:0 0 6px;color:var(--text-primary,currentColor);text-wrap:pretty}"
    ".oc .i span{color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}"
    ".oc .g{font-size:12px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:8px 0 0}"
    ".sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}"
)


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def check(spec: dict) -> list:
    cards = spec.get("cards")
    if not isinstance(cards, list) or not 2 <= len(cards) <= 3:
        raise SystemExit("cards: give two or three")
    suggested = [c for c in cards if c.get("suggested")]
    if len(suggested) != 1:
        raise SystemExit("cards: mark exactly one card suggested")
    if not str(suggested[0].get("why", "")).strip():
        raise SystemExit("the suggested card needs a why: one clause on why it comes first")
    for n, c in enumerate(cards, 1):
        if not str(c.get("title", "")).strip():
            raise SystemExit(f"card {n} needs a title")
        if not str(c.get("grows", "")).strip():
            raise SystemExit(f"card {n} needs grows: the record it adds to")
        items = c.get("items")
        if not isinstance(items, list) or not items:
            raise SystemExit(f"card {n} needs at least one item")
        for item in items:
            if not str(item.get("name", "")).strip() or not str(item.get("note", "")).strip():
                raise SystemExit(f"card {n}: every item needs a name and a note")
    return cards


def render(spec: dict) -> str:
    cards = check(spec)
    heading = esc(spec.get("heading") or "Where this can go")
    out = [f'<h2 class="sr-only">{heading}</h2>', f"<style>{CSS}</style>", '<div class="oc">']
    for c in cards:
        cls = "c s" if c.get("suggested") else "c"
        parts = [f'<div class="{cls}">']
        if c.get("suggested"):
            parts.append('<span class="b">Suggested</span>')
            parts.append(f'<p class="w">Why: {esc(c["why"])}</p>')
        parts.append(f'<p class="t">{esc(c["title"])}</p>')
        if str(c.get("outcome", "")).strip():
            parts.append(f'<p class="o">You end up with: {esc(c["outcome"])}</p>')
        for item in c["items"]:
            parts.append(f'<p class="i">{esc(item["name"])} <span>{esc(item["note"])}</span></p>')
        parts.append(f'<p class="g">Grows: {esc(c["grows"])}</p>')
        parts.append("</div>")
        out.append("".join(parts))
    out.append("</div>")
    return "\n".join(out)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(render(spec))


if __name__ == "__main__":
    main()
