#!/usr/bin/env python3
"""Check a finished reply to a StoryEngine response against the reply skeleton in SKILL.md.

Usage:
  python3 scripts/check_reply_layout.py reply.md [--widget] [--several-cases]

  --widget         the card, record and Pathways were drawn with render_pass_widget.py,
                   so their markdown tables are not expected in the text
  --several-cases  the pass covers several cases, markets or brands, so
                   Following the sign on the map is required

Prints PASS, or FAIL with one line per missing or changed part. Fix every line and
run it again before sending. Standard library only.
"""
from __future__ import annotations

import re
import sys

HEADINGS = [
    "Your question, read through StoryEngine",
    "What StoryEngine structured",
    "Evidence against the structure",
    "Following the sign on the map",
    "What changed",
    "What this means for your question",
    "Your research record",
    "How to continue",
]
STRUCTURE_COLS = ["#", "Signal or code (StoryEngine's words)", "Placement, and the words that place it",
                  "Code, archetype and movement", "Where it stands"]
EVIDENCE_COLS = ["#", "Evidence (source, date)", "Role", "Status"]
SIGN_COLS = ["Sign, where, who places it", "Earlier: words and story space (date)",
             "Now: words and story space (date)", "Movement", "Code (the behavior)"]
CARD_ROWS = ["Pass", "Question", "Step", "StoryEngine structured", "Result",
             "Evidence against the structure", "Usable now", "StoryEngine contributed", "Decision this supports"]
RESULTS = ["preserved", "sharpened", "split", "localized", "challenged", "unchanged"]


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\u2019", "'").replace("*", "").strip()).lower()


def table_headers(text: str) -> list[list[str]]:
    lines = text.splitlines()
    out = []
    for i, line in enumerate(lines[:-1]):
        if line.strip().startswith("|") and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            out.append([norm(c) for c in line.strip().strip("|").split("|")])
    return out


def section(text: str, heading: str) -> str:
    m = re.search(r"^#{2,3}\s*" + re.escape(heading) + r"\s*$", text, re.M | re.I)
    if not m:
        return ""
    rest = text[m.end():]
    n = re.search(r"^#{2,3}\s", rest, re.M)
    return rest[: n.start()] if n else rest


def check(text: str, widget: bool, several: bool) -> list[str]:
    fails = []
    t = text.replace("\u2019", "'")
    first = next((l for l in t.splitlines() if l.strip()), "")
    if re.match(r"^#\s", first):
        fails.append("Remove the document title: the reply opens with the status line, not a heading.")
    if not re.search(r"^\**Pass [^\n·]+·[^\n·]+·\s*\"[^\"]+\"\s*·\s*\w", t, re.M):
        fails.append('Status line missing or changed: Pass [ID] · [assistant] · "[menu choice]" · [status]')

    found = []
    for h in HEADINGS:
        m = re.search(r"^#{2,3}\s*" + re.escape(h) + r"\s*$", t, re.M | re.I)
        if m:
            found.append((m.start(), h))
        elif h == "Following the sign on the map" and not several:
            continue
        elif h == "Your research record" and widget:
            continue
        else:
            fails.append(f"Heading missing: ## {h}")
    if [h for _, h in sorted(found)] != [h for _, h in found]:
        fails.append("Headings are out of order: use the skeleton order.")
    extra = [h for h in re.findall(r"^#{1,3}\s*(.+?)\s*$", t, re.M)
             if norm(h) not in {norm(x) for x in HEADINGS}]
    if extra:
        fails.append("Headings not in the skeleton: " + "; ".join(extra[:5]))

    heads = table_headers(t)
    def has(cols): return [norm(c) for c in cols] in heads
    if not has(STRUCTURE_COLS):
        fails.append("What StoryEngine structured: use the five columns exactly: | " + " | ".join(STRUCTURE_COLS) + " |")
    if not has(EVIDENCE_COLS):
        fails.append("Evidence against the structure: use | # | Evidence (source, date) | Role | Status |")
    if several and not has(SIGN_COLS):
        fails.append("Following the sign on the map: use | " + " | ".join(SIGN_COLS) + " |")

    if not widget:
        card_text = norm(t)
        missing = [r for r in CARD_ROWS if not re.search(r"\|\s*" + re.escape(norm(r)) + r"\s*\|", card_text)]
        if missing:
            fails.append("Pass card rows missing: " + ", ".join(missing))
        rec = section(t, "Your research record")
        if rec and rec.count("|") < 8:
            fails.append("Your research record: give the competing hypotheses and Johari Window tables.")

    se = section(t, "What StoryEngine structured")
    for label, pat in [("Falsifier", r"would be wrong if"), ("scenarioDNA Analysis", r"scenariodna analysis"),
                       ("Recommended", r"recommended")]:
        if not re.search(pat, se, re.I):
            fails.append(f"Under What StoryEngine structured: add StoryEngine's {label} line.")

    wc = section(t, "What changed").lower()
    if wc and not any(r in wc for r in RESULTS):
        fails.append("What changed: name the result (preserved, sharpened, split, localized, challenged or unchanged).")

    hc = section(t, "How to continue")
    if not widget and not all(re.search(p, hc, re.I) for p in [r"\bA\b.{0,6}Test the explanation",
                                                                r"\bB\b.{0,6}Code book", r"\bC\b.{0,6}Futures"]):
        fails.append("How to continue: give Pathways A · Test the explanation, B · Code book and platforms, C · Futures and stress tests.")
    if "what you could add" not in hc.lower():
        fails.append("How to continue: add What you could add.")
    blocks = re.findall(r"```[^\n]*\n(.*?)```", hc, re.S)
    prompt = next((b for b in blocks if b.lstrip().startswith("Pass:")), "")
    if not prompt and "collect" not in hc.lower():
        fails.append("How to continue: give the next prompt in a code block starting with the Pass: header (or what to collect).")
    if prompt:
        for need in ["Assistant:", "Menu choice:", "Warnings:", "Run it now.", "Bring back:"]:
            if need not in prompt:
                fails.append(f"Next prompt: missing '{need}' line from the fast-path template.")
    if prompt and "storyengine.scenariodna.com" not in hc:
        fails.append("How to continue: give both paths: run it yourself at https://storyengine.scenariodna.com/ and paste it back, or reply \"run it\".")
    if "utm_" in t:
        fails.append("Remove utm_ tracking tags from links.")
    return fails


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    text = open(argv[1], encoding="utf-8").read()
    fails = check(text, "--widget" in argv, "--several-cases" in argv)
    if fails:
        print("FAIL")
        for f in fails:
            print(" - " + f)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
