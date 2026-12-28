#!/usr/bin/env python3
"""Render the research record (competing hypotheses and Johari Window) as widget HTML.

Used by the card scripts (render_lesson_widget.py, render_pass_widget.py) so the record is
drawn by code inside the same widget as the card and map. Claude fills short slots only.

record:
  {
    "evidence": ["trust rising", "funding cut", ...],       # column labels, E1..En, 2-3 words each
    "hypotheses": [                                          # 2 to 6 rows; the first is the user's prior
      {"text": "Museums as we know them are dying", "prior": true, "marks": ["✕", "◐", "–"]},
      {"text": "The visit holds; funding thins the institution", "lead": true, "marks": ["●", "●", "◐"]}
    ],
    "reading": "One line: the leading hypothesis and what would change the lead.",
    "johari": {"self": "museums", "others": "visitors and the public",
               "arena": "...", "facade": "...", "blind": "...", "unknown": "..."},
    "status": ["Johari: unchanged since lesson 1"]           # optional: lines for structures not redrawn
    "show": ["hypotheses", "johari"]                         # optional: which to draw (default both)
  }

Marks: ● consistent, ◐ mixed, ✕ inconsistent, – no bearing, ? open.
Exactly one row leads, unless every mark is ?: then the user is judging, no row leads, and
"reading" says what would help them choose.
"""

from __future__ import annotations

import html

MARKS = {"●", "◐", "✕", "–", "?"}

CSS = (
    ".rr{margin-top:16px}.rr h3{font-size:14px;font-weight:500;margin:0 0 8px;color:var(--text-primary,currentColor)}"
    ".rr .k2{font-size:12px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:0 0 6px}"
    ".rr table{border-collapse:collapse;width:100%;font-size:12.5px}"
    ".rr th,.rr td{border-bottom:1px solid color-mix(in srgb,currentColor 14%,transparent);padding:6px 6px;text-align:left;vertical-align:top}"
    ".rr th{font-weight:500;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}"
    ".rr td.m{text-align:center;width:1%;white-space:nowrap;font-size:15px}.rr tr.l td{background:color-mix(in srgb,#1D9E75 10%,transparent)}"
    ".rr .pr{color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}"
    ".rr .rd{font-size:13px;line-height:1.5;margin:8px 0 0;color:var(--text-primary,currentColor)}"
    ".rr .jw{display:grid;grid-template-columns:auto repeat(2,minmax(0,1fr));gap:6px;font-size:12.5px;line-height:1.45}"
    ".rr .jw .ax{background:none;padding:4px 2px;font-size:11.5px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}"
    ".rr .jw div{border-radius:8px;padding:8px 10px;background:color-mix(in srgb,currentColor 6%,transparent)}"
    ".rr .jw b{display:block;font-weight:500;color:var(--text-primary,currentColor)}"
    ".rr .st{font-size:12.5px;margin:8px 0 0;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}"
    ".rr .tw{overflow-x:auto}"
)


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def check(rec: dict) -> None:
    show = rec.get("show") or ["hypotheses", "johari"]
    if "hypotheses" in show:
        ev = rec.get("evidence")
        hy = rec.get("hypotheses")
        if not isinstance(ev, list) or not 1 <= len(ev) <= 7:
            raise SystemExit("record.evidence: give one to seven evidence labels")
        if not isinstance(hy, list) or not 2 <= len(hy) <= 6:
            raise SystemExit("record.hypotheses: give two to six rows")
        if not hy[0].get("prior"):
            raise SystemExit("record.hypotheses: the first row is the user's prior (prior: true)")
        # Every mark "?" means the user asked to judge the evidence themselves: no row may lead.
        undecided = all(m == "?" for h in hy for m in h.get("marks", []))
        leads = sum(1 for h in hy if h.get("lead"))
        if undecided and leads:
            raise SystemExit("record.hypotheses: every mark is ?, so no row can lead")
        if not undecided and leads != 1:
            raise SystemExit("record.hypotheses: mark exactly one row lead")
        for h in hy:
            if not str(h.get("text", "")).strip():
                raise SystemExit("record.hypotheses: every row needs text")
            marks = h.get("marks", [])
            if len(marks) != len(ev):
                raise SystemExit("record.hypotheses: each row needs one mark per evidence column")
            bad = [m for m in marks if m not in MARKS]
            if bad:
                raise SystemExit(f"record marks must be one of ● ◐ ✕ – ?; got {bad}")
        if not str(rec.get("reading", "")).strip():
            raise SystemExit("record.reading: one line on the lead and what would change it")
    if "johari" in show:
        j = rec.get("johari") or {}
        for k in ("self", "arena", "facade", "blind", "unknown"):
            if not str(j.get(k, "")).strip():
                raise SystemExit(f"record.johari needs {k}; 'self' is the subject of inquiry")


def render(rec: dict) -> str:
    check(rec)
    show = rec.get("show") or ["hypotheses", "johari"]
    out = ['<div class="rr">', "<h3>Your research record</h3>"]
    if "hypotheses" in show:
        ev = rec["evidence"]
        head = "".join(f"<th>E{i} {esc(e)}</th>" for i, e in enumerate(ev, 1))
        rows = []
        for n, h in enumerate(rec["hypotheses"], 1):
            tag = ' <span class="pr">(your prior)</span>' if h.get("prior") else ""
            lead = " · leading" if h.get("lead") else ""
            cls = ' class="l"' if h.get("lead") else ""
            cells = "".join(f'<td class="m">{esc(m)}</td>' for m in h["marks"])
            rows.append(f"<tr{cls}><td>H{n} {esc(h['text'])}{tag}{lead}</td>{cells}</tr>")
        out.append('<p class="k2">Competing hypotheses · ● consistent ◐ mixed ✕ inconsistent – no bearing ? open</p>')
        out.append(f'<div class="tw"><table><tr><th>Hypothesis</th>{head}</tr>{"".join(rows)}</table></div>')
        out.append(f'<p class="rd">{esc(rec["reading"])}</p>')
    if "johari" in show:
        j = rec["johari"]
        others = esc(j.get("others") or "the public")
        out.append(f'<p class="k2" style="margin-top:12px">Johari Window · Self: {esc(j["self"])} · Others: {others}</p>')
        # Canonical geometry (map-geometry-standards.md): columns Known to self | Not known to self;
        # rows Known to others | Not known to others. TL Arena, TR Blind spot, BL Facade, BR Unknown.
        out.append('<div class="jw">'
                   '<div class="ax"></div><div class="ax">Known to self</div><div class="ax">Not known to self</div>'
                   '<div class="ax">Known to others</div>'
                   f'<div><b>Arena</b>{esc(j["arena"])}</div>'
                   f'<div><b>Blind spot</b>{esc(j["blind"])}</div>'
                   '<div class="ax">Not known to others</div>'
                   f'<div><b>Façade</b>{esc(j["facade"])}</div>'
                   f'<div><b>Unknown</b>{esc(j["unknown"])}</div></div>')
    for line in rec.get("status") or []:
        out.append(f'<p class="st">{esc(line)}</p>')
    out.append("</div>")
    return "\n".join(out)
