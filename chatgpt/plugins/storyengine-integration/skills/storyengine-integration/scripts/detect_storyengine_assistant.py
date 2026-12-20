#!/usr/bin/env python3
"""Heuristic StoryEngine assistant detector.

Usage:
  python detect_storyengine_assistant.py path/to/output.txt
  cat output.txt | python detect_storyengine_assistant.py -

The signature library lives in ../references/assistant-signatures.json so assistant
names and routing cues can be maintained without editing this script.

Supported rule types:
- {"pattern": "regex", "weight": N}
- {"unordered_terms": ["term", ...], "min_terms": N, "window": N, "weight": N}

The result is intentionally conservative. It is a routing hint; explicit labels and
semantic analysis by the host model take precedence.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

DEFAULT_SIGNATURES = Path(__file__).resolve().parent.parent / "references" / "assistant-signatures.json"


def load_signatures(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def read_text(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8", errors="replace")


def match_unordered_terms(text: str, terms: list[str], min_terms: int, window: int) -> bool:
    """Return True when enough distinct terms occur within a bounded character window.

    Terms are matched as literal whole words. Order does not matter. This is useful for
    conceptual clusters whose wording can be rearranged across real assistant outputs.
    """
    if min_terms < 1 or min_terms > len(terms):
        return False
    if window < 1:
        return False

    occurrences: list[tuple[int, str]] = []
    for term in terms:
        pattern = rf"\b{re.escape(term)}\b"
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            occurrences.append((match.start(), term.lower()))

    if not occurrences:
        return False

    occurrences.sort(key=lambda item: item[0])
    counts: Counter[str] = Counter()
    left = 0

    for right, (right_pos, right_term) in enumerate(occurrences):
        counts[right_term] += 1
        while left <= right and right_pos - occurrences[left][0] > window:
            left_term = occurrences[left][1]
            counts[left_term] -= 1
            if counts[left_term] <= 0:
                del counts[left_term]
            left += 1
        if len(counts) >= min_terms:
            return True

    return False


def rule_matches(normalized: str, rule: dict) -> tuple[bool, str]:
    if "pattern" in rule:
        pattern = str(rule["pattern"])
        matched = re.search(pattern, normalized, flags=re.IGNORECASE | re.DOTALL) is not None
        return matched, pattern

    if "unordered_terms" in rule:
        terms = [str(term) for term in rule["unordered_terms"]]
        min_terms = int(rule.get("min_terms", len(terms)))
        window = int(rule.get("window", 160))
        matched = match_unordered_terms(normalized, terms, min_terms, window)
        label = f"unordered:{'|'.join(terms)};min={min_terms};window={window}"
        return matched, label

    return False, "unsupported-rule"


def detect(text: str, signatures: dict) -> dict:
    normalized = " ".join(text.lower().split())
    scored = []

    for assistant, rules in signatures.items():
        score = 0
        matches = []
        for rule in rules:
            weight = int(rule["weight"])
            matched, label = rule_matches(normalized, rule)
            if matched:
                score += weight
                matches.append(label)
        if score:
            scored.append({"assistant": assistant, "score": score, "matches": matches})

    scored.sort(key=lambda item: (-item["score"], item["assistant"]))
    if not scored:
        return {"best_match": None, "confidence": "low", "candidates": []}

    top = scored[0]["score"]
    second = scored[1]["score"] if len(scored) > 1 else 0

    if top >= 8 and top - second >= 4:
        confidence = "high"
    elif top >= 5 and top - second >= 2:
        confidence = "medium"
    else:
        confidence = "low"

    return {
        "best_match": scored[0]["assistant"],
        "confidence": confidence,
        "candidates": scored[:5],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect likely StoryEngine assistant from text")
    parser.add_argument("path", help="UTF-8 text/markdown file, or - for stdin")
    parser.add_argument(
        "--signatures",
        default=str(DEFAULT_SIGNATURES),
        help="Path to assistant-signatures.json",
    )
    args = parser.parse_args()

    signatures = load_signatures(Path(args.signatures))
    result = detect(read_text(args.path), signatures)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
