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
