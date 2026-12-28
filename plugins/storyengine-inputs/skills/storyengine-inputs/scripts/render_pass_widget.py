#!/usr/bin/env python3
"""Render the pass card for a StoryEngine response, and its map, as ONE inline visual.

Usage:
  python3 render_pass_widget.py pass.json

pass.json:
  {
    "card": {
      "pass": "P2", "assistant": "Diagnostic", "menu": "Root Cause Analysis",
      "host": "Claude",                     # the host's own name: Claude, ChatGPT or Codex
      "status": "response received",       # prepared, awaiting your run, submitted,
                                            # response received, partial, complete
      "question": "...",                    # the working question, client's terms
      "step": 2,                            # 0 Question, 1 Structure, 2 Evidence, 3 Model, 4 Next pass
      "frame": "...", "frame_note": "...",  # what StoryEngine structured, in its own terms
      "result": "Sharpened",                # Preserved, Sharpened, Split, Localized, Challenged, Unchanged
      "supported": 3, "complicated": 2, "countered": 0, "open": 1,
      "evidence_note": "...",               # the one finding that moved the model
      "use": "...", "use_note": "...",      # what the client can act on now, and its limit
      "se_did": "...", "claude_did": "...", "decision": "..."
    },
    "map": { ... the same content as render_map_table.py takes ... },  # optional
    "record": { ... see render_record.py ... },                       # optional: the research record
    "options": { ... see render_options.py ... }                       # optional: the Pathways cards
  }

The map comes from render_map_table.render_widget, so geometry, fills and empty-cell
statuses stay locked in code. One widget holds both, so the reply needs one tool call.
Pass the output to the Visualizer unchanged.
"""

from __future__ import annotations

import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_map_table as maps  # noqa: E402
import render_options  # noqa: E402
import render_record  # noqa: E402

STEPS = [("Question", "client"), ("Structure", "StoryEngine"), ("Evidence", "{host}"),
         ("Model", "client and {host}"), ("Next pass", "")]
RESULTS = {"Preserved", "Sharpened", "Split", "Localized", "Challenged", "Unchanged"}
STATUSES = {"prepared", "awaiting your run", "submitted", "response received", "partial", "complete"}
SLOTS = ("pass", "assistant", "status", "question", "frame", "frame_note", "result",
         "evidence_note", "use", "use_note", "se_did", "claude_did", "decision")
COUNTS = (("supported", "#1D9E75"), ("complicated", "#BA7517"), ("countered", "#C0392B"), ("open", "#5B7DB1"))

CARD_CSS = (
    ".sr-only{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}"
    ".c,.r{box-sizing:border-box;min-width:0}.q,.t,.d,.r{overflow-wrap:break-word;text-wrap:pretty}"
    ".h{font-size:13px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:0 0 6px}.h b{font-weight:500;color:var(--text-primary,currentColor)}"
    ".q{font-size:16px;line-height:1.45;margin:0 0 10px;color:var(--text-primary,currentColor)}"
    ".p{display:flex;flex-wrap:wrap;gap:4px 8px;font-size:13px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:0 0 12px}"
    ".p b{font-weight:500;color:var(--text-primary,currentColor)}.p .now,.p .now b{color:#D85A30}"
    ".g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(180px,100%),1fr));gap:12px}"
    ".c{background:var(--bg-neutral,color-mix(in srgb,currentColor 7%,transparent));border-radius:12px;padding:14px 16px}.c.f{border:1px solid #D85A30}"
    ".k{font-size:12px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:0 0 6px}.c.f .k{color:#D85A30}"
    ".t{font-size:15px;line-height:1.45;margin:0 0 6px;color:var(--text-primary,currentColor)}"
    ".d{font-size:13px;line-height:1.5;margin:0;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}"
    ".n{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:13px;margin:0 0 6px;color:var(--text-primary,currentColor)}"
    ".n span{border-left:3px solid;padding-left:6px}"
    ".r{border-top:3px solid;padding-top:8px;font-size:13px;line-height:1.5;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}"
    ".r b{display:block;font-weight:500;color:var(--text-primary,currentColor)}"
)


def esc(s) -> str:
    return html.escape(str(s or ""), quote=True)


def strip(step: int, host: str = "") -> str:
    parts = []
    for i, (name, who) in enumerate(STEPS):
        who = who.replace("{host}", host or "this session")
        who_txt = f" {esc(who)}" if who else ""
        if i < step:
            parts.append(f"<span><b>{name}</b>{who_txt} ✓</span>")
        elif i == step:
            parts.append(f'<span class="now">▸ <b>{name}</b>{who_txt}</span>')
        else:
            parts.append(f"<span><b>{name}</b>{who_txt}</span>")
    return "<span>→</span>".join(parts)


def render_card(card: dict) -> str:
    card = dict(card)
    missing = [k for k in ("question", "frame", "result") if not str(card.get(k, "")).strip()]
    if missing:
        raise SystemExit(f"card is missing: {', '.join(missing)}")
    for k in SLOTS:  # fill the rest rather than stop, so one render call is enough
        card.setdefault(k, "")
        if not str(card[k]).strip():
            card[k] = "not stated" if k not in ("pass", "assistant") else "?"
    result = str(card["result"]).strip().capitalize()
    if result not in RESULTS:
        raise SystemExit(f"result must be one of: {', '.join(sorted(RESULTS))}")
    card["result"] = result
    status = str(card["status"]).strip().lower()
    card["status"] = status if status in STATUSES else "response received"
    card["decision"] = str(card["decision"]).replace("?", ".")
    step = int(card.get("step", 2))
    if not 0 <= step <= 4:
        raise SystemExit("step must be 0 to 4")
    counts = []
    for name, color in COUNTS:
        try:
            value = int(card.get(name, 0) or 0)
        except (TypeError, ValueError):
            raise SystemExit(f"{name} must be a whole number")
        if value < 0:
            raise SystemExit(f"{name} cannot be negative")
        if value:
            counts.append(f'<span style="border-color:{color}">{value} {name}</span>')
    if not counts:
        counts.append('<span style="border-color:#5B7DB1">no claims tested yet</span>')
    c = {k: esc(card[k]) for k in SLOTS}
    host = str(card.get("host", "") or "").strip()
    added = f"{esc(host)} added" if host else "Added in this session"
    menu = f' · “{esc(card["menu"])}”' if str(card.get("menu", "")).strip() else ""
    return "\n".join([
        f'<h2 class="sr-only">StoryEngine pass {c["pass"]}: {c["question"]}</h2>',
        f"<style>{CARD_CSS}</style>",
        f'<p class="h"><b>Pass {c["pass"]}</b> · {c["assistant"]}{menu} · {c["status"]}</p>',
        f'<p class="q">{c["question"]}</p>',
        f'<div class="p">{strip(step, host)}</div>',
        '<div class="g">',
        f'<div class="c"><p class="k">StoryEngine structured</p><p class="t">{c["frame"]}</p><p class="d">{c["frame_note"]}</p></div>',
        f'<div class="c f"><p class="k">Evidence against the structure</p><p class="t">{c["result"]}</p>'
        f'<div class="n">{"".join(counts)}</div><p class="d">{c["evidence_note"]}</p></div>',
        f'<div class="c"><p class="k">Usable now</p><p class="t">{c["use"]}</p><p class="d">{c["use_note"]}</p></div>',
        "</div>",
        '<div class="g" style="margin-top:12px">',
        f'<div class="r" style="border-color:#1D9E75"><b>StoryEngine contributed</b>{c["se_did"]}</div>',
        f'<div class="r" style="border-color:#D85A30"><b>{added}</b>{c["claude_did"]}</div>',
        f'<div class="r" style="border-color:#BA7517"><b>Decision this supports</b>{c["decision"]}</div>',
        "</div>",
    ])


def compact_map(spec: dict) -> tuple[str, str]:
    """The map widget without its own heading and style block, plus only the CSS rules it uses."""
    html_out = maps.render_widget(spec)
    body = "\n".join(line for line in html_out.splitlines()
                     if not line.startswith("<h2") and not line.startswith("<style>"))
    keep = []
    for rule in re.findall(r"[^{}]+\{[^{}]*\}", maps.WIDGET_CSS):
        sel = rule.split("{", 1)[0]
        if any(sel.startswith(f".m {cls}") and f'class="{cls[1:]}"' not in body for cls in (".a", ".o", ".e", ".s")):
            continue
        if sel.startswith(".m p") and "<p>" not in body:
            continue
        keep.append(rule)
    body = body.replace('<table class="m">', '<table class="m" style="margin-top:16px">', 1)
    return body, "".join(keep)


def render(spec: dict) -> str:
    card = render_card(spec["card"])
    css = CARD_CSS
    parts = [card]
    if spec.get("map"):
        map_body, map_css = compact_map(spec["map"])
        css += map_css
        parts.append(map_body)
    if spec.get("record"):
        css += render_record.CSS
        parts.append(render_record.render(spec["record"]))
    if spec.get("options"):
        css += render_options.CSS
        opts = render_options.render(spec["options"])
        body = "\n".join(line for line in opts.splitlines() if not line.startswith("<style>"))
        heading = render_options.esc(spec["options"].get("heading") or "Where this can go")
        body = body.replace(f'<h2 class="sr-only">{heading}</h2>',
                            f'<p style="margin:16px 0 8px;font-size:14px;font-weight:500;color:var(--text-primary,currentColor)">{heading}</p>', 1)
        parts.append(body)
    out = "\n".join(parts)
    return out.replace(f"<style>{CARD_CSS}</style>", f"<style>{css}</style>", 1)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(render(spec))


if __name__ == "__main__":
    main()
