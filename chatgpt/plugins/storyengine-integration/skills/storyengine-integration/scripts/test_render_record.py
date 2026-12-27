#!/usr/bin/env python3
"""Tests for render_record.py: Johari geometry. Run: python3 scripts/test_render_record.py"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from render_record import render

rec = {"evidence": ["a", "b"],
       "hypotheses": [{"text": "prior", "prior": True, "marks": ["●", "✕"]}, {"text": "lead", "lead": True, "marks": ["●", "●"]}],
       "reading": "r",
       "johari": {"self": "McDonald's", "others": "guests", "arena": "AR", "facade": "FA", "blind": "BL", "unknown": "UN"}}
out = render(rec)
jw = out[out.index('class="jw"'):]
cells = re.findall(r"<div(?: class=\"ax\")?>(?:<b>([^<]+)</b>)?([^<]*)</div>", jw)
seq = [b or a for b, a in cells]
# Grid of 3 columns: header row, then Known to others: Arena | Blind spot, then Not known to others: Facade | Unknown
assert seq[:9] == ["", "Known to self", "Not known to self", "Known to others", "Arena", "Blind spot",
                   "Not known to others", "Façade", "Unknown"], seq

# The user judges: every mark open, no leading row. A lead with only open marks, or marks with no lead, is refused.
def refused(hyps):
    try:
        render({**rec, "hypotheses": hyps})
    except SystemExit:
        return True
    return False

undecided = [{"text": "story", "prior": True, "marks": ["?", "?"]}, {"text": "rival", "marks": ["?", "?"]}]
o = render({**rec, "hypotheses": undecided})
assert o.count('<td class="m">?</td>') == 4 and "leading" not in o and '<tr class="l">' not in o
assert refused([undecided[0], {**undecided[1], "lead": True}])
assert refused([undecided[0], {"text": "rival", "marks": ["●", "?"]}])
print("render_record tests: PASS")
