#!/usr/bin/env python3
"""Tests for check_reply_layout.py. Run: python3 scripts/test_check_reply_layout.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from check_reply_layout import check

good = (pathlib.Path(__file__).parent / "fixtures" / "reply-layout-good.md").read_text(encoding="utf-8")
assert check(good, False, True) == [], check(good, False, True)

bad = "# McDonald's Global Codebook\n" + good.replace("| # | Signal or code (StoryEngine's words) |", "| # | StoryEngine tension |") \
    .replace("A · Test the explanation", "Option one").replace("https://storyengine.scenariodna.com/", "the Sandbox") \
    .replace("Falsifier: This reading would be wrong if", "Falsifier:")
fails = check(bad, False, True)
for needle in ["document title", "five columns", "Pathways", "both paths", "Falsifier"]:
    assert any(needle in f for f in fails), (needle, fails)

widget = good.split("The card follows.")[0] + good.split("ChatGPT added | Dated local sources |\n| Decision this supports | Which markets to read next |\n")[1]
assert not any("card rows" in f for f in check(widget, True, True))
print("check_reply_layout tests: PASS")

from check_reply_layout import check_pass_json
good_spec = {"map": {"map": "culture", "cells": {"residual": ["◐ a: \"x\""], "emergent": ["◐ b: \"y\""], "dominant": ["Open: z"]}},
             "record": {"johari": {"self": "McDonald's"}}}
assert check_pass_json(good_spec) == [], check_pass_json(good_spec)
no_map = {"record": {"johari": {"self": "Restaurant team"}}}
f = check_pass_json(no_map)
assert any("Culture Map" in x for x in f) and any("Johari self" in x for x in f), f
nomap_md = good.replace("RESIDUAL", "R").replace("Static", "S")
assert any("Culture Map" in x for x in check(nomap_md, False, True))
print("check_reply_layout map and Johari tests: PASS")
