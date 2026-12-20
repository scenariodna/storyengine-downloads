#!/usr/bin/env python3
"""Check a StoryEngine export or returned response. Standard library only.

  python3 scripts/check_response.py export.txt
  python3 scripts/check_response.py export.txt --assistant "Diagnostic"
  python3 scripts/check_response.py export.txt --choose "Hypothesis index"
  cat export.txt | python3 scripts/check_response.py -

Prints JSON with:
  flags          wording worth a second look (questions, not verdicts)
  archetype_slips  lines placing an archetype in a quadrant it is not fixed to
  tension_slips    archetype pairs given as tensions that are not tension partners
  menu           menu choices the export ends with, if any
  registry       how those choices compare with references/assistant-menus.json
  choice         with --choose: the matching menu label, or null if none matches

The script cannot judge meaning. The checks in references/checks.md still apply
when it finds nothing.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTRY = HERE.parent / "references" / "assistant-menus.json"

# Global Method Layer Section 1.1.3: twelve archetypes fixed to their quadrants,
# in language order (counterclockwise from Rebel), and tension partners
# mirrored straight across the X axis.
ARCHETYPES = {
    "Residual": ("Caregiver", "Ruler", "Everyman"),
    "Dominant": ("Hero", "Lover", "Innocent"),
    "Emergent": ("Explorer", "Creator", "Jester"),
    "Disruptive": ("Rebel", "Sage", "Magician"),
}
TENSIONS = {"Everyman": "Rebel", "Ruler": "Sage", "Caregiver": "Magician",
            "Hero": "Jester", "Lover": "Creator", "Innocent": "Explorer"}
TENSIONS.update({v: k for k, v in list(TENSIONS.items())})
ARCHETYPE_NAMES = [a.lower() for group in ARCHETYPES.values() for a in group]

TRIPWIRES = [
    (r"\b(no|not|without)\b[^.]{0,60}\b(evidence|reported|data|sign|found)\b[^.]*"
     r"\b(so|therefore|thus|merely|proves?|shows?|means?)\b",
     "absence read as proof: missing evidence should stay unknown"),
    (r"\b(disproven|refuted|debunked|collapses)\b",
     "verdict word: check that it follows from the evidence and the exact thesis"),
    (r"\balways\b|\bnever\b|\buniversal(ly)?\b|\binherently\b",
     "universal wording: compare with the thesis's own quantifier"),
    (r"\b(y[- ]?axis|vertical axis)\b[^.\n]{0,40}\b(mainstream|subculture)\b"
     r"|\bmainstream\b\s*(<->|\u2194)\s*\bsubculture\b"
     r"|\bnorm (affirmation|resistance)\b",
     "Culture Map axis wording: poles are Static / Progressive; Mainstream / Subculture name the halves"),
    (r"\b(static|progressive|analytic|expressive)\s+(archetypes?|codes?)\b",
     "pole named as an archetype or code: poles only place language"),
    (r"\b(" + "|".join(ARCHETYPE_NAMES) + r")\s+(codes?|patterns?|signals?)\b"
     r"|\barchetypal\s+(codes?|signals?|patterns?)\b",
     "code or signal named with an archetype: name the behavior behind the signals"),
    (r"\bcodes?\s*[:=|]\s*(residual|dominant|emergent|disruptive)\s*(\||$)",
     "quadrant name in a Code field: a code is a behavior that sits in a quadrant"),
    (r"(?<![a-z-])clockwise\b",
     "clockwise wording: movement runs counterclockwise (Disruptive, Emergent, Dominant, Residual)"),
    (r"\bconfidence:\s*(high|medium|low|moderate)\b",
     "confidence without its kind: structural or evidentiary"),
    (r"\b(most likely|probable)\b",
     "probability label: check that a basis is stated"),
    (r"\b(broader|wider) (cultural )?(movement|shift)\b",
     "wide pattern: check the scope of the evidence behind it"),
    (r"\bminimum (of )?\w+ signals?\b|\bsignals? (gate|threshold) (met|passed)\b",
     "signal count claimed: check that each signal is listed"),
]

MENU_CUE = re.compile(
    r"(choose|select|pick|would you like|how would you like|before i proceed|"
    r"which (option|would)|reply with|type (a|the) (number|letter))", re.I)
OPTION = re.compile(r"^\s*(?:[-*•]\s*)?(?:\(?([0-9]{1,2}|[A-Ha-h])[.):]|[-*•])\s+(.+?)\s*$")


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def archetype_slips(text: str) -> list[str]:
    """Lines that name exactly one quadrant and an archetype fixed to another one."""
    home = {a: q for q, group in ARCHETYPES.items() for a in group}
    out = []
    for line in text.splitlines():
        quads = {q for q in ARCHETYPES if re.search(rf"\b{q}\b", line)}
        if len(quads) != 1:
            continue
        quad = quads.pop()
        names = re.findall(r"\b(" + "|".join(home) + r")\b", line)
        if re.search(r"\b(vs\.?|versus|tension|partner|mirror)\b", line, re.I):
            continue
        wrong = sorted({n for n in names if home[n] != quad})
        if wrong:
            out.append(f"{quad} line names {', '.join(wrong)} "
                       f"(fixed to {', '.join(sorted({home[n] for n in wrong}))})")
    return out


def tension_slips(text: str) -> list[str]:
    """Pairs written as a tension ("A vs B", "A-B tension") that are not partners."""
    names = "|".join(TENSIONS)
    pair = re.compile(rf"\b({names})\b\s*(?:vs\.?|versus|\u2194|<->|[-\u2013\u2014])\s*\b({names})\b", re.I)
    out = []
    for line in text.splitlines():
        for a, b in pair.findall(line):
            a, b = a.capitalize(), b.capitalize()
            if a == b or TENSIONS.get(a) == b:
                continue
            if "-" in line and not re.search(r"\b(vs\.?|versus|tension|partner|pair)", line, re.I):
                continue
            out.append(f"{a} and {b} are not tension partners "
                       f"({a}'s partner is {TENSIONS[a]}; {b}'s is {TENSIONS[b]})")
    return out


def tripwires(text: str) -> list[str]:
    flags = [label for pattern, label in TRIPWIRES if re.search(pattern, text, re.I | re.M)]
    if archetype_slips(text):
        flags.append("archetype outside its quadrant: archetypes are fixed to their quadrant")
    if tension_slips(text):
        flags.append("tension pair mismatch: partners mirror straight across the X axis")
    return flags


HEADING = re.compile(r"^(?:(?:full )?diagnostic menu|menu(?:\s+\d+)?(?:\s*:.*)?|steps:|states:|actions:|commands:)\s*:?$", re.I)
STOP = re.compile(r"^(?:reply with|next:|present state:|current location:|requests /|retry$|copy$)", re.I)


def clean_line(line: str) -> str:
    return re.sub(r"\*\*|__", "", line.strip()).lstrip("# ").strip()


def read_menu(text: str) -> list[dict]:
    """Read ONE assistant response, not a transcript of prompts and replies.

    Accept numbered, bulleted, plain-line and fenced menus, with a leading or
    trailing selection cue. Keep alternate submenu groups separate.
    """
    lines = [clean_line(line) for line in text.strip().splitlines()]
    for i, line in enumerate(lines):
        if re.match(r"^(Requests /|Retry$)", line, re.I):
            lines = lines[:i]
            break
    headers = [i for i, line in enumerate(lines) if HEADING.fullmatch(line)
               and not re.match(r"^(actions|commands):", line, re.I)]
    if headers:
        start, allow_plain = headers[0], True
    else:
        if not any(MENU_CUE.search(line) for line in lines):
            return []
        numbered = [i for i, line in enumerate(lines)
                    if (match := OPTION.match(line)) and match.group(1)]
        if not numbered:
            return []
        start, allow_plain = min(numbered), False
    options = []
    group = "menu"
    for line in lines[start:]:
        if not line or line.startswith("~~~") or line.startswith(chr(96) * 3):
            continue
        if line.lower().startswith("commands:"):
            break
        if HEADING.fullmatch(line):
            group = line.rstrip(":")
            continue
        if STOP.match(line):
            break
        if line.lower().startswith("actions:"):
            group = "Actions"
            line = line.split(":", 1)[1].strip()
            if not line:
                continue
        chunks = re.split(r"\s+(?=[A-H][.)]\s+)", line) if re.match(r"[A-H][.)]\s", line) else [line]
        for chunk in chunks:
            m = OPTION.match(chunk)
            if m:
                key, label = m.group(1) or "", m.group(2).strip()
            elif allow_plain and len(chunk) < 160 and not chunk.endswith((".", "?")):
                key, label = "", chunk
            else:
                if options:
                    return options
                continue
            if not any(o["label"] == label and o["group"] == group for o in options):
                options.append({"key": key, "label": label, "group": group})
    return options


def match_label(options: list[dict], wanted: str, aliases: list[str] | None = None) -> str | None:
    """Match exact normalized labels or declared aliases; fail on ambiguity."""
    if re.fullmatch(r"[0-9]+|[A-Ha-h]", wanted.strip()):
        return None
    if re.search(r"\{[^}]+\}|\[[^]]+\]", wanted):
        return None
    targets = {norm(wanted)} | {norm(a) for a in (aliases or []) if a}
    matches = [o["label"] for o in options if norm(o["label"]) in targets]
    return matches[0] if len(matches) == 1 else None


def registry_view(assistant: str | None, menu: list[dict]) -> dict:
    if not assistant:
        return {"status": "no assistant given"}
    try:
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return {"status": f"menu list unreadable: {exc}"}
    entry = data.get("assistants", {}).get(assistant)
    if entry is None:
        return {"status": f"'{assistant}' is not one of the nine assistants in the list"}
    view = {"warnings": entry.get("warnings", [])}
    if data.get("framework_rules"):
        view["framework_rules"] = data["framework_rules"].get("rules", [])
    for key in ("startup_inputs", "one_state_per_response", "live_rules"):
        if key in entry:
            view[key] = entry[key]
    if not entry.get("menu_recorded"):
        view["status"] = "menu not yet recorded in the list; use the export's own labels"
        return view
    if not menu:
        view["status"] = "no menu in response; registry is guidance, not proof of execution"
        return view
    known = []
    for stage in entry.get("stages", []):
        for opt in stage.get("options", []):
            known.append(opt)
    placeholders = [o["label"] for o in menu if re.search(r"\{[^}]+\}|\[[^]]+\]", o["label"])]
    unknown = [o["label"] for o in menu if o["label"] not in placeholders
               if not any(match_label([o], k.get("label", ""), k.get("aliases")) for k in known)]
    view["status"] = "menu differs from the list; trust the export and update the list" \
        if unknown else "menu matches the list"
    view["labels_not_in_list"] = unknown
    view["unfilled_placeholders"] = placeholders
    if placeholders and not unknown:
        view["status"] = "recorded menu; dynamic placeholders require actual runtime labels"
    return view


def required_state(assistant: str | None, label: str) -> str | None:
    """Return the state a stateful assistant must run before this menu choice, if recorded."""
    if not assistant:
        return None
    try:
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    for stage in data.get("assistants", {}).get(assistant, {}).get("stages", []):
        for opt in stage.get("options", []):
            if opt.get("label") == label and "requires_state" in opt:
                return opt["requires_state"]
    return None


def check(text: str, assistant: str | None = None, choose: str | None = None,
          menu_group: str | None = None) -> dict:
    menu = read_menu(text)
    flags = tripwires(text)
    if menu:
        flags.append("export ends at a menu: answer it in the next prompt")
    out = {"flags": flags, "menu": menu, "registry": registry_view(assistant, menu)}
    slips = archetype_slips(text)
    if slips:
        out["archetype_slips"] = slips
    tslips = tension_slips(text)
    if tslips:
        out["tension_slips"] = tslips
    if choose is not None:
        current = [o for o in menu if norm(o.get("group", "")) == norm(menu_group)] if menu_group else menu
        out["choice"] = match_label(current, choose)
        out["choice_status"] = "matched current response" if out["choice"] else "unmatched or ambiguous; do not submit"
        if out["choice"]:
            out["requires_state"] = required_state(assistant, out["choice"])
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", help="file to check, or - for stdin")
    ap.add_argument("--assistant", help="assistant name, to compare with the menu list")
    ap.add_argument("--choose", help="menu label to look for (matched by name, not number)")
    ap.add_argument("--menu-group", help="exact current menu heading when alternate menus are shown")
    args = ap.parse_args()
    text = sys.stdin.read() if args.path == "-" else Path(args.path).read_text(encoding="utf-8")
    print(json.dumps(check(text, args.assistant, args.choose, args.menu_group), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
