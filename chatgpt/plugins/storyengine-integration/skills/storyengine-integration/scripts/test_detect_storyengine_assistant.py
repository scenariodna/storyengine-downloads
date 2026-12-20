#!/usr/bin/env python3
"""Regression tests for StoryEngine assistant detection."""

from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODULE_PATH = HERE / "detect_storyengine_assistant.py"
SIGNATURES_PATH = HERE.parent / "references" / "assistant-signatures.json"

spec = importlib.util.spec_from_file_location("detector", MODULE_PATH)
detector = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(detector)

with SIGNATURES_PATH.open("r", encoding="utf-8") as handle:
    SIGNATURES = json.load(handle)

EXPECTED_ASSISTANTS = {
    "Primer",
    "Diagnostic",
    "Contrarian",
    "Packaging Analysis",
    "Brand Decoder",
    "Regional Codes",
    "Culture Mapping",
    "Speculative Futures",
    "Crisis Simulator",
}


class DetectionRegressionTests(unittest.TestCase):
    def test_registry_is_exactly_nine_current_assistants(self):
        self.assertEqual(set(SIGNATURES), EXPECTED_ASSISTANTS)
        self.assertEqual(len(SIGNATURES), 9)

    def test_primer_alias_routes_to_primer(self):
        result = detector.detect(
            "Cultural Intelligence Primer: explicit and implicit meanings, knowns and unknowns, hypothesis index.",
            SIGNATURES,
        )
        self.assertEqual(result["best_match"], "Primer")
        self.assertEqual(result["confidence"], "high")

    def test_regional_codes_label_routes_to_regional_codes(self):
        result = detector.detect(
            "Regional Codes: local cultural logic and market-specific translation risk.",
            SIGNATURES,
        )
        self.assertEqual(result["best_match"], "Regional Codes")
        self.assertEqual(result["confidence"], "high")

    def test_culture_mapping_explicit_label_routes(self):
        result = detector.detect(
            "Culture Mapping: meaning migration across residual, dominant and emergent codes.",
            SIGNATURES,
        )
        self.assertEqual(result["best_match"], "Culture Mapping")
        self.assertEqual(result["confidence"], "high")

    def test_packaging_analysis_routes(self):
        result = detector.detect(
            "Packaging Analysis: category convention, packaging material, shelf cue and unboxing ritual.",
            SIGNATURES,
        )
        self.assertEqual(result["best_match"], "Packaging Analysis")
        self.assertEqual(result["confidence"], "high")

    def test_crisis_simulator_requires_more_than_generic_stakeholder(self):
        result = detector.detect("A stakeholder commented on the launch.", SIGNATURES)
        crisis = [c for c in result["candidates"] if c["assistant"] == "Crisis Simulator"]
        self.assertTrue(not crisis or crisis[0]["score"] < 5)

    def test_unknown_legacy_label_does_not_become_candidate(self):
        result = detector.detect("Legacy Assistant: platform-native rituals and memes.", SIGNATURES)
        self.assertNotIn("Legacy Assistant", {c["assistant"] for c in result["candidates"]})
        self.assertNotEqual(result["best_match"], "Legacy Assistant")


if __name__ == "__main__":
    unittest.main()
