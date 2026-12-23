#!/usr/bin/env python3
"""Tests for render_options.py. Run: python3 scripts/test_render_options.py"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_options as ro  # noqa: E402


def card(title, suggested=False, why=""):
    return {"title": title, "suggested": suggested, "why": why,
            "items": [{"name": "Diagnostic → \"Diagnostic Techniques\"", "note": "test <the> lead"}],
            "grows": "competing hypotheses"}


def fails(spec, text):
    try:
        ro.render(spec)
    except SystemExit as e:
        assert text in str(e), (text, str(e))
        return
    raise AssertionError(f"expected failure: {text}")


def main() -> None:
    good = {"cards": [card("A", True, "it tests the weakest row"), card("B"), card("C")]}
    out = ro.render(good)
    assert out.count('class="c s"') == 1 and out.count('<div class="c">') == 2
    assert "Suggested" in out and "Why: it tests the weakest row" in out
    assert "Grows: competing hypotheses" in out
    assert "&lt;the&gt;" in out and "<the>" not in out, "notes must be escaped"
    assert "Where this can go" in out
    assert ro.render({"heading": "Where you can go next", "cards": good["cards"][:2]}).count('class="oc"') == 1
    fails({"cards": [card("A", True, "x")]}, "two or three")
    fails({"cards": [card("A"), card("B")]}, "exactly one")
    fails({"cards": [card("A", True), card("B")]}, "needs a why")
    bad = card("B"); bad["grows"] = ""
    fails({"cards": [card("A", True, "x"), bad]}, "needs grows")
    bad = card("B"); bad["items"] = [{"name": "x", "note": ""}]
    fails({"cards": [card("A", True, "x"), bad]}, "name and a note")
    print("render_options: all tests passed")


if __name__ == "__main__":
    main()
