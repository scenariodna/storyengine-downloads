#!/usr/bin/env python3
"""Tests for validate_project.py. Each fixture builds a small project in a temp folder."""
from __future__ import annotations

import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_project import CLAIM_FIELDS, SOURCE_FIELDS, validate  # noqa: E402

SOURCE = {"source_id": "S001", "title": "Report", "publisher": "Publisher", "url_or_path": "https://example.org/report", "published_at": "2026-11-02", "accessed_at": "2026-12-20", "source_kind": "news", "inspected": "yes", "scope": "US", "what_it_establishes": "the event happened", "limitations": "one market"}
CLAIM = {"claim_id": "C001", "original_text": "Shoppers trade down on ingredients", "origin_type": "storyengine", "origin_ref": "handoffs/S01-response.txt", "epistemic_status": "observed", "evidence_assessment": "supported", "structural_confidence": "unspecified", "evidentiary_confidence": "high", "source_ids": "S001", "effect": "supports", "disposition": "proceed", "analyst_notes": ""}
STEP = {"id": "S01", "assistant": "Diagnostic", "status": "complete", "prompt_ref": "handoffs/S01-prompt.txt", "response_ref": "handoffs/S01-response.txt", "coverage": {"mechanisms": "complete"}}


def build(root: Path, claims=None, sources=None, steps=None, gates=None) -> Path:
    for d in ("project", "evidence", "handoffs", "analysis"):
        (root / d).mkdir(parents=True, exist_ok=True)
    for f in ("project/brief.md", "analysis/decisions.md", "handoffs/S01-prompt.txt", "handoffs/S01-response.txt"):
        (root / f).write_text("x\n", encoding="utf-8")
    state = {"schema_version": 1, "status": "active", "next_action": "Run Contrarian", "steps": steps if steps is not None else [dict(STEP)], "gates": gates or [], "connections": [], "unresolved": [], "record_paths": {"brief": "project/brief.md", "claims": "evidence/claims.csv", "sources": "evidence/sources.csv", "decisions": "analysis/decisions.md"}}
    (root / "project/state.json").write_text(json.dumps(state), encoding="utf-8")
    for name, fields, data in (("claims", CLAIM_FIELDS, claims if claims is not None else [dict(CLAIM)]), ("sources", SOURCE_FIELDS, sources if sources is not None else [dict(SOURCE)])):
        with (root / f"evidence/{name}.csv").open("w", encoding="utf-8", newline="") as s:
            w = csv.DictWriter(s, fieldnames=fields)
            w.writeheader()
            w.writerows(data)
    return root


class ValidatorTests(unittest.TestCase):
    def run_case(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            warns: list[str] = []
            errs = validate(build(Path(d), **kw), warns)
            return errs, warns

    def assertHas(self, errs, fragment):
        self.assertTrue(any(fragment in e for e in errs), f"{fragment!r} not in {errs}")

    def test_valid_project_passes(self):
        errs, warns = self.run_case()
        self.assertEqual(errs, [])
        self.assertEqual(warns, [])

    # Failing fixture 1: unsupported certainty (the synthetic case from the independent audit).
    def test_unsupported_certainty_fails(self):
        src = dict(SOURCE, inspected="no", published_at="", accessed_at="")
        errs, _ = self.run_case(sources=[src])
        self.assertHas(errs, "observed claim requires an inspected source")
        self.assertHas(errs, "supported claim requires an inspected source")
        self.assertHas(errs, "high evidence confidence requires a fully inspected source")

    def test_high_confidence_needs_supported(self):
        errs, _ = self.run_case(claims=[dict(CLAIM, epistemic_status="inferred", evidence_assessment="unresolved")])
        self.assertHas(errs, "high evidence confidence requires a supported assessment")

    def test_partial_inspection_supports_but_not_high(self):
        errs, _ = self.run_case(sources=[dict(SOURCE, inspected="partial")])
        self.assertEqual(errs, ["C001: high evidence confidence requires a fully inspected source (inspected yes)"])
        errs, _ = self.run_case(sources=[dict(SOURCE, inspected="partial")], claims=[dict(CLAIM, evidentiary_confidence="medium")])
        self.assertEqual(errs, [])

    # Failing fixture 2: incomplete original.
    def test_incomplete_original_fails(self):
        errs, _ = self.run_case(claims=[dict(CLAIM, original_text=" ", origin_ref="")])
        self.assertHas(errs, "original_text is required")
        self.assertHas(errs, "origin_ref is required")

    def test_direct_origin_needs_no_ref(self):
        errs, _ = self.run_case(claims=[dict(CLAIM, origin_type="user", origin_ref="")])
        self.assertEqual(errs, [])

    # Failing fixture 3: unsupported completion (the synthetic case from the independent audit).
    def test_unsupported_completion_fails(self):
        errs, _ = self.run_case(steps=[dict(STEP, coverage={}, response_ref="")])
        self.assertHas(errs, "complete step needs its coverage recorded")
        self.assertHas(errs, "complete step needs response_ref")

    def test_unfinished_coverage_fails(self):
        errs, _ = self.run_case(steps=[dict(STEP, coverage={"2028": "complete", "2036": "missing"})])
        self.assertHas(errs, "complete step has unfinished coverage")

    # Honest states stay valid.
    def test_honest_partial_and_manual_states_pass(self):
        steps = [dict(STEP, status="partial", coverage={"2036": "missing"}, reason="cut off"), dict(STEP, id="S02", status="pending", response_ref="", coverage={}), dict(STEP, id="S03", status="deferred", response_ref="", coverage={}, reason="client chose to wait")]
        errs, warns = self.run_case(steps=steps)
        self.assertEqual(errs, [])
        self.assertEqual(warns, [])

    def test_unchecked_hypothesis_and_hold_pass(self):
        claims = [dict(CLAIM, claim_id="C002", epistemic_status="hypothesis", evidence_assessment="not_checked", evidentiary_confidence="unspecified", source_ids="", disposition="hold"),
                  dict(CLAIM, claim_id="C003", epistemic_status="hypothesis", evidence_assessment="undetermined", evidentiary_confidence="low", source_ids="", disposition="revise"),
                  dict(CLAIM, claim_id="C004", epistemic_status="inferred", evidence_assessment="not-checked", evidentiary_confidence="", source_ids="", disposition="proceed")]
        errs, _ = self.run_case(claims=claims)
        self.assertEqual(errs, [])

    def test_simulated_premise_allowed_but_never_high(self):
        sim = dict(CLAIM, epistemic_status="simulated", evidence_assessment="not_checked", evidentiary_confidence="unspecified", source_ids="", disposition="hold")
        errs, _ = self.run_case(claims=[sim])
        self.assertEqual(errs, [])
        errs, _ = self.run_case(claims=[dict(CLAIM, epistemic_status="simulated")])
        self.assertHas(errs, "simulated claim cannot carry high evidence confidence")

    def test_undated_source_is_a_warning_not_an_error(self):
        for value in ("", "unknown", "undated", "n.d."):
            errs, warns = self.run_case(sources=[dict(SOURCE, published_at=value, source_kind="archive")])
            self.assertEqual(errs, [], value)
            self.assertTrue(any("no known publication date" in w for w in warns), value)

    def test_historical_partial_dates_accepted(self):
        for value in ("1971", "1987-04", "2026-11-02T09:00:00Z"):
            errs, _ = self.run_case(sources=[dict(SOURCE, published_at=value)])
            self.assertEqual(errs, [], value)

    def test_bad_date_rejected(self):
        errs, _ = self.run_case(sources=[dict(SOURCE, published_at="last week")])
        self.assertHas(errs, "published_at must be a date")

    def test_inspected_source_needs_access_date(self):
        errs, _ = self.run_case(sources=[dict(SOURCE, accessed_at="")])
        self.assertHas(errs, "an inspected source needs accessed_at")

    def test_uninspected_search_result_may_stay_unchecked(self):
        src = dict(SOURCE, inspected="no", accessed_at="", published_at="")
        claim = dict(CLAIM, epistemic_status="inferred", evidence_assessment="not_checked", evidentiary_confidence="unspecified", disposition="hold")
        errs, _ = self.run_case(sources=[src], claims=[claim])
        self.assertEqual(errs, [])

    def test_gate_rules_unchanged(self):
        errs, _ = self.run_case(gates=[{"id": "G01", "execution": "unavailable", "disposition": "proceed", "reason": "provider down"}])
        self.assertHas(errs, "incomplete/unavailable gate cannot certify proceed")
        errs, _ = self.run_case(gates=[{"id": "G01", "execution": "unavailable", "disposition": "hold", "reason": "provider down"}])
        self.assertEqual(errs, [])

    def test_invalid_label_names_allowed_values(self):
        errs, _ = self.run_case(claims=[dict(CLAIM, epistemic_status="speculative", evidentiary_confidence="low")])
        self.assertHas(errs, "invalid epistemic_status 'speculative'; use one of")

    def test_audit_gate_simulated_premise_label_accepted(self):
        sim = dict(CLAIM, epistemic_status="simulated premise", evidence_assessment="not_checked", evidentiary_confidence="unspecified", source_ids="", disposition="hold")
        errs, _ = self.run_case(claims=[sim])
        self.assertEqual(errs, [])


if __name__ == "__main__":
    unittest.main(verbosity=1)
