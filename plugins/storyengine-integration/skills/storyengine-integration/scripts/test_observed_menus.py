"""Regression coverage using menu fragments captured in the Sandbox."""
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_response import check, match_label, read_menu, registry_view

FIXTURES = json.loads((HERE / "fixtures/assistant-menus.json").read_text())
REGISTRY = json.loads((HERE.parent / "references/assistant-menus.json").read_text())


class ObservedMenus(unittest.TestCase):
    def test_all_nine_assistants_have_provenance_and_observed_labels(self):
        self.assertEqual(len(FIXTURES), 9)
        self.assertEqual(set(FIXTURES), set(REGISTRY["assistants"]))
        for name, fixture in FIXTURES.items():
            with self.subTest(assistant=name):
                parsed = read_menu(fixture["text"])
                labels = [o["label"] for o in parsed]
                entry = REGISTRY["assistants"][name]
                self.assertTrue(entry["menu_recorded"])
                self.assertEqual(entry["observed_at"], "2026-10-23")
                self.assertEqual(entry["source_url"], fixture["source_url"])
                self.assertNotIn("/chat/", entry["source_url"])
                recorded = [o["label"] for o in entry["stages"][0]["options"]]
                self.assertEqual(recorded, fixture["expected_main_labels"])
                for label in recorded:
                    self.assertIn(label, labels)
                    # Main and navigation can have the same label. Scope first.
                    current = [o for o in parsed if o["group"] == parsed[0]["group"]]
                    self.assertEqual(match_label(current, label), label)

    def test_plain_primer_menu_with_trailing_instruction(self):
        self.assertEqual(len(read_menu(FIXTURES["Primer"]["text"])), 3)

    def test_fenced_futures_menu(self):
        text = chr(96) * 3 + "\n" + FIXTURES["Speculative Futures"]["text"] + "\n" + chr(96) * 3
        self.assertEqual(check(text, "Speculative Futures", "Scan-to-Horizons")["choice"], "Scan-to-Horizons")

    def test_inline_regional_actions(self):
        labels = [o["label"] for o in read_menu(FIXTURES["Regional Codes"]["text"])]
        self.assertIn("Return to Main Menu", labels)
        self.assertIn("Regenerate current state", labels)

    def test_alternate_packaging_menus_remain_grouped(self):
        parsed = read_menu(FIXTURES["Packaging Analysis"]["text"])
        self.assertIn("Menu 1: Next step", {o["group"] for o in parsed})
        self.assertIn("Menu 2", {o["group"] for o in parsed})
        self.assertIsNone(match_label(parsed, "Start over"))
        self.assertEqual(check(FIXTURES["Packaging Analysis"]["text"], "Packaging Analysis",
                               "Start over", "Menu 1: Next step")["choice"], "Start over")

    def test_placeholders_are_not_submittable(self):
        self.assertIsNone(match_label([{"label": "Render: {Platform 1 name}"}], "Render: {Platform 1 name}"))

    def test_partial_label_is_not_a_match(self):
        self.assertIsNone(match_label([{"label": "Culture Mapping"}, {"label": "Culture Mapping Analysis"}], "Culture"))
        self.assertIsNone(match_label([{"label": "Build a hypothesis index"}], "hypothesis index"))

    def test_numbers_and_letters_are_not_choices(self):
        for label in ["1", "0", "A", "b"]:
            self.assertIsNone(match_label([{"label": label}], label))

    def test_missing_menu_is_not_reported_as_match(self):
        out = check("A completed interpretation.", "Diagnostic", "Diagnostic Techniques")
        self.assertIsNone(out["choice"])
        self.assertIn("no menu", out["registry"]["status"])

    def test_unknown_label_reports_registry_drift(self):
        out = check("Menu:\nAn unrecorded new procedure\nReply with a choice.", "Diagnostic")
        self.assertIn("differs", out["registry"]["status"])

    def test_case_and_punctuation_normalization(self):
        self.assertEqual(match_label([{"label": "Scan-to-Horizons"}], "scan to horizons"), "Scan-to-Horizons")

    def test_body_list_without_selection_cue_is_not_a_menu(self):
        self.assertEqual(read_menu("Findings:\n1. Prices rose\n2. Demand fell"), [])

    def test_numbered_menu_with_trailing_cue(self):
        self.assertEqual([x["label"] for x in read_menu("1. First procedure\n2. Second procedure\nChoose one.")],
                         ["First procedure", "Second procedure"])



class CultureMappingStateRules(unittest.TestCase):
    def test_states_run_in_order(self):
        cm = REGISTRY["assistants"]["Culture Mapping"]
        self.assertTrue(cm["one_state_per_response"])
        self.assertEqual(cm["startup_inputs"]["required"], ["Topic or Brand", "Theme", "Location"])
        main = {o["label"]: o["requires_state"] for s in cm["stages"] if s["id"] == "main" for o in s["options"]}
        self.assertIsNone(main["Run Contextual Signal Scan"])
        self.assertEqual(main["Build Culture Map"], "Run Contextual Signal Scan")
        self.assertEqual(main["Generate Speculative Design Futures"], "Run Archetype Analysis")

    def test_checker_reports_required_state(self):
        out = check(FIXTURES["Culture Mapping"]["text"], "Culture Mapping", "Build Culture Map")
        self.assertEqual(out["choice"], "Build Culture Map")
        self.assertEqual(out["requires_state"], "Run Contextual Signal Scan")
        self.assertIn("live_rules", out["registry"])
        self.assertEqual(out["registry"]["live_rules"]["checked_at"], "2026-10-30")

    def test_warnings_use_static_progressive_and_the_sandbox_test(self):
        text = " ".join(REGISTRY["assistants"]["Culture Mapping"]["warnings"])
        self.assertIn("top Static, bottom Progressive", text)
        self.assertIn("signifier and norm", text)
        for old in ("Mainstream", "Subculture", "norm affirmation", "norm resistance", "action, response"):
            self.assertNotIn(old, text)


class LiveCodeCheck(unittest.TestCase):
    def test_all_nine_checked_against_live_code(self):
        for name, entry in REGISTRY["assistants"].items():
            with self.subTest(assistant=name):
                self.assertEqual(entry["live_code_checked_at"], "2026-10-30")
                self.assertTrue(entry["live_code_menu_match"])

    def test_framework_rules_follow_global_1_1_3(self):
        fr = REGISTRY["framework_rules"]
        text = " ".join(fr["rules"])
        self.assertIn("1.1.3", fr["source"])
        self.assertIn("Residual Caregiver, Ruler, Everyman", text)
        self.assertIn("Dominant Hero, Lover, Innocent", text)
        self.assertIn("Emergent Explorer, Creator, Jester", text)
        self.assertIn("Disruptive Rebel, Sage, Magician", text)
        self.assertIn("counterclockwise", text)
        self.assertIn("Everyman-Rebel, Ruler-Sage, Caregiver-Magician, Hero-Jester, Lover-Creator, Innocent-Explorer", text)
        self.assertIn("top row Everyman, Ruler, Caregiver | Innocent, Lover, Hero", text)
        self.assertIn("Mainstream", text)
        out = check("text", assistant="Brand Decoder")
        self.assertTrue(out["registry"]["framework_rules"])


if __name__ == "__main__":
    unittest.main()
