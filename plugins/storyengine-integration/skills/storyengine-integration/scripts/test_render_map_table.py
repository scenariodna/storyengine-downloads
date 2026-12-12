#!/usr/bin/env python3
"""Checks that the table renderer keeps canonical geometry, colors, statuses and provenance.

Run: python3 test_render_map_table.py

Adapted from StoryEngine Workshop 2.5.3 for the Final Futures Project Coach (Claude
edition): the not-addressed wording names the supplied material, a key line prints
above the map, and a StoryEngine: label needs a declaration.
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_map_table as t  # noqa: E402


def rows(md: str) -> list[str]:
    return [line for line in md.splitlines() if line.startswith("|")]


def order(line: str, *words: str) -> None:
    pos = [line.index(w) for w in words]
    assert pos == sorted(pos), f"wrong order in: {line}"


def main() -> None:
    culture = {"map": "culture", "show_archetypes": True, "accent": "emergent",
               "cells": {"residual": ["r"], "dominant": ["d"], "emergent": ["e"]}}
    r = rows(t.render_md(culture))
    order(r[0], "Analytic", "Expressive")
    order(r[2], "Static", "RESIDUAL", "DOMINANT")
    order(r[3], "Progressive", "DISRUPTIVE", "EMERGENT")
    order(r[2], "Everyman, Ruler, Caregiver", "Innocent, Lover, Hero")
    order(r[3], "Rebel, Sage, Magician", "Explorer, Creator, Jester")
    # an empty cell with no status gets neutral wording, never an invented research finding
    assert t.NEUTRAL in r[3] and t.NEUTRAL not in r[2], "empty quadrant must show neutral wording, filled ones must not"
    for banned in ("Signal gap", "no material evidence", "Searched"):
        assert banned.lower() not in "".join(r).lower(), f"default wording must not say '{banned}'"
    assert "Mainstream" in r[2] and "Subculture" in r[3]
    # color is fixed to the story space: blue Residual, red Dominant, green Disruptive, purple Emergent
    for key, mark in (("residual", "\U0001F7E6"), ("dominant", "\U0001F7E5"), ("disruptive", "\U0001F7E9"), ("emergent", "\U0001F7EA")):
        assert t.PALETTE["culture"][key][0] == mark, key
    order(r[3], "\U0001F7E9", "DISRUPTIVE", "\U0001F7EA", "EMERGENT")

    j = rows(t.render_md({"map": "johari", "cells": {}}))
    order(j[0], "Known to self", "Not known to self")
    order(j[2], "Known to others", "OPEN / ARENA", "BLIND / BLINDSPOT")
    order(j[3], "Not known to others", "HIDDEN / FACADE", "UNKNOWN")
    assert not any(w in "".join(j).upper() for w in ("RESIDUAL", "DOMINANT", "EMERGENT", "DISRUPTIVE"))

    g = rows(t.render_md({"map": "greimas", "cells": {}}))
    order(g[2], "S1", "S2")
    order(g[3], "NOT-S2", "NOT-S1")

    frag = t.render_fragment(culture)
    order(frag, "RESIDUAL", "DOMINANT", "DISRUPTIVE", "EMERGENT")
    assert "<svg" not in frag and "<svg" not in t.render_html(culture)

    # explicit statuses print their own wording
    st = rows(t.render_md({"map": "culture", "cells": {"residual": ["r"]}, "status": {
        "dominant": "not_addressed",
        "disruptive": {"status": "searched", "terms": "MAHA petition, glyphosate dissent"},
        "emergent": {"status": "open", "question": "Does the pledge belong here or in Residual?"}}}))
    assert "Not addressed in the supplied material." in st[2]
    assert "Searched: MAHA petition, glyphosate dissent. Nothing placed." in st[3]
    assert "Left open: Does the pledge belong here or in Residual?" in st[3]
    assert t.NEUTRAL not in "".join(st[2:4]), "every empty cell had a status"
    nst = rows(t.render_md({"map": "culture", "status": {"residual": "not_analyzed"}}))
    assert "Not yet analyzed." in nst[2]

    # the same wording reaches the HTML fragment, in both sizes
    for size in ("chat", "presentation"):
        f = t.render_fragment({"map": "culture", "cells": {}, "status": {"residual": "not_addressed"}}, size)
        assert "Not addressed in the supplied material." in f and t.NEUTRAL in f
    big = t.render_fragment(culture, "presentation")
    order(big, "RESIDUAL", "DOMINANT", "DISRUPTIVE", "EMERGENT")
    import re
    item_px = [int(x) for x in re.findall(r"font:(\d+)px/1\.4", big)]
    assert item_px and min(item_px) >= 20, f"presentation items must be 20px or more, got {item_px}"
    assert "font:15px/1.4" in t.render_fragment(culture), "chat size keeps the compact scale"

    # a status cannot claim a search without terms, sit on a filled cell, or use an unknown kind
    for bad in ({"map": "culture", "status": {"emergent": "searched"}},
                {"map": "culture", "status": {"emergent": {"status": "open"}}},
                {"map": "culture", "cells": {"emergent": ["e"]}, "status": {"emergent": "not_analyzed"}},
                {"map": "culture", "status": {"emergent": "signal_gap"}},
                {"map": "culture", "status": {"contrarian": "not_addressed"}}):
        try:
            t.render_md(bad)
        except SystemExit:
            continue
        raise AssertionError(f"accepted a bad status: {bad}")

    for bad in ({"map": "culture", "cells": {"contrarian": ["x"]}},
                {"map": "johari", "cells": {"residual": ["x"]}}):
        try:
            t.render_md(bad)
        except SystemExit:
            continue
        raise AssertionError(f"accepted a wrong cell key: {bad}")

    try:
        t.check_axes({"map": "culture", "axes": {"y_top": "Progressive"}})
    except SystemExit:
        pass
    else:
        raise AssertionError("accepted an inverted Y axis")

    coach_checks()
    widget_checks()
    print("MAP TABLE TESTS: PASS")


def coach_checks() -> None:
    """Behavior added for the Claude coach."""
    # not-addressed names the material it refers to
    named = rows(t.render_md({"map": "culture", "status": {
        "residual": {"status": "not_addressed", "material": "your notes"},
        "dominant": {"status": "not_addressed", "material": "the StoryEngine output"}}}))
    assert "Not addressed in your notes." in named[2], named[2]
    assert "Not addressed in the StoryEngine output." in named[2], named[2]
    assert "StoryEngine output" not in t.render_md({"map": "culture", "status": {"emergent": "not_addressed"}}), \
        "default wording must not attribute the material to StoryEngine"

    # a StoryEngine: label needs the declaration; student notes are never relabelled
    try:
        t.render_md({"map": "culture", "cells": {"residual": ["StoryEngine: rules"]}})
    except SystemExit:
        pass
    else:
        raise AssertionError("accepted a StoryEngine: label without storyengine_material")
    try:
        t.render_md({"map": "culture", "storyengine_material": False,
                     "cells": {"residual": ["storyengine: rules"]}})
    except SystemExit:
        pass
    else:
        raise AssertionError("accepted a StoryEngine: label with storyengine_material false")
    ok = t.render_md({"map": "culture", "storyengine_material": True,
                      "cells": {"residual": ["StoryEngine: rules"], "dominant": ["Student: ritual"]}})
    assert "StoryEngine: rules" in ok and "Student: ritual" in ok

    # the key sits directly above the map, in markdown and in HTML
    spec = {"map": "johari", "key": "Key: Student: from your notes · ◐ hypothesis about knowledge",
            "cells": {"open": ["Student: policy"]}}
    md = t.render_md(spec)
    lines = md.splitlines()
    k = next(i for i, x in enumerate(lines) if x.startswith("*Key:"))
    first = next(i for i, x in enumerate(lines) if x.startswith("|"))
    assert k < first and all(not x.strip() for x in lines[k + 1:first]), "key must sit directly above the map"
    frag = t.render_fragment(spec, "presentation")
    assert frag.index("Key:") < frag.index("<table"), "HTML key must precede the table"

    # drawing order puts each archetype directly above its tension partner
    partners = [("Everyman", "Rebel"), ("Ruler", "Sage"), ("Caregiver", "Magician"),
                ("Hero", "Jester"), ("Lover", "Creator"), ("Innocent", "Explorer")]
    top = {"residual": "disruptive", "dominant": "emergent"}
    for upper, lower in partners:
        uq = next(q for q in ("residual", "dominant") if upper in t.ARCHETYPES[q])
        assert lower in t.ARCHETYPES[top[uq]], f"{lower} must sit below {uq}"
        assert t.ARCHETYPES[uq].index(upper) == t.ARCHETYPES[top[uq]].index(lower), \
            f"{upper} must sit directly above {lower}"
    r = rows(t.render_md({"map": "culture", "show_archetypes": True}))
    assert r[2].index("Everyman") < r[2].index("Hero") and r[3].index("Rebel") < r[3].index("Jester")

    # Johari and Greimas cells never carry story-space words, even with archetypes requested
    for m in ("johari", "greimas"):
        out = t.render_md({"map": m, "show_archetypes": True}).upper()
        for word in ("RESIDUAL", "DOMINANT", "EMERGENT", "DISRUPTIVE", "EVERYMAN", "REBEL"):
            assert word not in out, f"{m} map must not show {word}"

    # Greimas open positions keep their question; the logical note is printed
    g = t.render_md({"map": "greimas", "cells": {"s1": ["Student: institutional permission"],
                                                 "s2": ["Student: institutional prohibition"]},
                     "status": {"not_s2": {"status": "open", "question": "Name the term for not explicitly prohibited"},
                                "not_s1": {"status": "open", "question": "Name the term for not explicitly permitted"}}})
    gr = rows(g)
    assert "Left open: Name the term for not explicitly prohibited." in gr[3].split("NOT-S1")[0]
    assert "contraries" in g.lower() and "implication" in g.lower()


def widget_checks() -> None:
    """The inline-visual map keeps geometry, fills and statuses, stays compact and follows
    the chat visual's type rules (weights 400 and 500 only, no all-caps transform)."""
    import re
    spec = {"map": "culture", "storyengine_material": True,
            "cells": {"residual": ["StoryEngine: rules"], "dominant": ["\u25cf sourced item"],
                      "disruptive": ["\u25d0 inferred item", "Open: clubs that ban dating"]},
            "status": {"emergent": {"status": "target", "target": "new rituals"}}}
    w = t.render_widget(spec)
    pos = [w.index(x) for x in ("Residual", "Dominant", "Disruptive", "Emergent")]
    assert pos == sorted(pos), "widget cells out of canonical order"
    assert w.index("Static") < w.index("Progressive") and w.index("Analytic") < w.index("Expressive")
    for ckey, (_, fill, _) in t.PALETTE["culture"].items():
        assert fill in w, f"widget missing fill for {ckey}"
    assert "Open: new rituals." in w, "empty cell status missing from widget"
    assert 'class="o"' in w, "an Open: item in a filled cell should be styled as a search target"
    assert not re.search(r"font-weight:\s*[6-9]00|font:\s*[6-9]00", w), "widget uses a weight above 500"
    assert "uppercase" not in w and "RESIDUAL" not in w, "widget labels must be sentence case"
    assert 'class="sr-only"' in w, "widget needs a screen-reader summary"
    assert "scenarioDNA Culture Map" in w, "widget must carry the map name"
    assert len(w) < 2600, f"widget too large for chat use: {len(w)} bytes"
    j = t.render_widget({"map": "johari", "cells": {"open": ["a"], "blind": ["b"], "hidden": ["c"], "unknown": ["d"]}})
    pos = [j.index(x) for x in ("Open / Arena", "Blind / Blindspot", "Hidden / Facade", "Unknown")]
    assert pos == sorted(pos) and "Johari Window" in j


if __name__ == "__main__":
    main()
