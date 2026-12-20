#!/usr/bin/env python3
"""Checks the client pass card: slots, status and result words, counts, map geometry kept.

Run: python3 test_render_pass_widget.py
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_pass_widget as w  # noqa: E402

CARD = {
    "pass": "P2", "assistant": "Diagnostic", "menu": "Root Cause Analysis", "status": "response received",
    "question": "q", "step": 2, "frame": "f", "frame_note": "fn", "result": "Sharpened",
    "supported": 3, "complicated": 1, "countered": 0, "open": 2, "evidence_note": "en",
    "use": "u", "use_note": "un", "se_did": "se", "claude_did": "cd", "decision": "d",
}


def refused(spec: dict) -> bool:
    try:
        w.render(spec)
    except SystemExit:
        return True
    return False


def main() -> None:
    out = w.render({"card": CARD})
    assert out.count('class="now"') == 1 and "▸ <b>Evidence</b>" in out, "current step marked once"
    assert "Pass P2</b> · Diagnostic · “Root Cause Analysis” · response received" in out, "pass line"
    assert "3 supported" in out and "2 open" in out and "countered" not in out, "zero counts are left out"
    assert "<table" not in out, "card alone has no map"
    none = w.render({"card": {**CARD, "supported": 0, "complicated": 0, "open": 0}})
    assert "no claims tested yet" in none, "no counts says so"

    both = w.render({"card": CARD, "map": {"map": "culture", "cells": {"residual": ["◐ a"], "emergent": ["Open: b"]}}})
    assert both.index("StoryEngine structured") < both.index('<table class="m"'), "card before map"
    tl, tr = both.index("Residual"), both.index("Dominant")
    bl, br = both.index("Disruptive"), both.index("Emergent")
    assert tl < tr < bl < br, "canonical order Residual, Dominant, Disruptive, Emergent"
    assert both.count("<style>") == 1 and both.count("<h2") == 1, "one style block and one heading"

    assert refused({"card": {**CARD, "result": "Confirmed"}}), "result words are fixed"
    assert "response received" in w.render({"card": {**CARD, "status": "done"}}), "unknown status falls back"
    assert "Which one." in w.render({"card": {**CARD, "decision": "Which one?"}}), "decision is never a question"
    assert refused({"card": {**CARD, "open": -1}}), "counts cannot be negative"
    assert "not stated" in w.render({"card": {k: v for k, v in CARD.items() if k != "use_note"}}), "a missing minor slot is filled, not refused"
    assert refused({"card": {k: v for k, v in CARD.items() if k != "frame"}}), "the frame is required"
    assert "&lt;b&gt;" in w.render({"card": {**CARD, "frame": "<b>"}}), "slot text is escaped"
    codex = w.render({"card": {**CARD, "host": "Codex"}})
    assert "<b>Codex added</b>" in codex and "<b>Evidence</b> Codex" in codex and "client and Codex" in codex, "host name on label and strip"
    assert "Claude" not in codex, "no fixed host name"
    assert "<b>Added in this session</b>" in out and "<b>Evidence</b> this session" in out, "no host never names the wrong one"
    assert ".sr-only{position:absolute" in out, "screen-reader heading hidden in any host"
    assert "var(--bg-neutral," in out and "var(--text-primary," in out and "var(--text-secondary," in out, "colors have fallbacks outside Claude"
    assert "minmax(min(180px,100%),1fr)" in out, "columns can shrink on narrow screens"

    rec = {"evidence": ["a", "b"], "hypotheses": [
        {"text": "prior", "prior": True, "marks": ["✕", "◐"]},
        {"text": "lead", "lead": True, "marks": ["●", "●"]}],
        "reading": "lead holds", "johari": {"self": "museums", "arena": "x", "facade": "y", "blind": "z", "unknown": "u"}}
    opts = {"cards": [
        {"title": "A", "suggested": True, "why": "weakest row", "items": [{"name": "n", "note": "t"}], "grows": "competing hypotheses"},
        {"title": "B", "items": [{"name": "n", "note": "t"}], "grows": "Culture Map"}]}
    allw = w.render({"card": CARD, "record": rec, "options": opts})
    assert allw.count("<style>") == 1, "record and cards share the one style block"
    assert allw.index("Your research record") < allw.index("Suggested"), "record before the cards"
    assert "(your prior)" in allw and "Self: museums" in allw and "Grows: Culture Map" in allw
    bad = dict(rec); bad["hypotheses"] = [dict(rec["hypotheses"][1]), dict(rec["hypotheses"][0])]
    try:
        w.render({"card": CARD, "record": bad}); raise AssertionError("prior must be the first row")
    except SystemExit:
        pass
    print("render_pass_widget: all checks passed")


if __name__ == "__main__":
    main()
