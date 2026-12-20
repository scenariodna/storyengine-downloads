"""Tests for check_response.py."""
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_response import archetype_slips, check, match_label, read_menu, tension_slips, tripwires  # noqa: E402

DIAGNOSTIC = """Diagnosis setup
- Key facts: the market doubled both its hours and its discount.

Before I proceed, please choose how you'd like to continue:
1. Run a full PESTELE scan
2. Build a hypothesis index
3. Map stakeholders
4. Something else
"""

PRIMER = ("No sales increase has been reported, so the night hours merely redistribute "
          "existing demand. The autonomy reading is disproven. Confidence: High.")


class Tripwires(unittest.TestCase):
    def test_primer_faults(self):
        flags = tripwires(PRIMER)
        self.assertTrue(any("absence" in f for f in flags))
        self.assertTrue(any("verdict" in f for f in flags))
        self.assertTrue(any("confidence" in f for f in flags))

    def test_axis(self):
        self.assertTrue(any("axis" in f for f in tripwires("Y axis: Mainstream (top) to Subculture")))
        self.assertTrue(any("axis" in f for f in tripwires("Top: norm affirmation")))
        self.assertFalse(any("axis" in f for f in tripwires("Y axis: Static (top) to Progressive")))
        self.assertFalse(any("axis" in f for f in tripwires("Run Subculture Identification next")))

    def test_halves_are_valid(self):
        # Global 1.1.3: above the X axis (Static) = Mainstream, below (Progressive) = Subculture.
        text = "Above the X axis is Mainstream (Static); below it is Subculture (Progressive)."
        self.assertEqual(tripwires(text), [])

    def test_framework_layers(self):
        def has(text, word):
            return any(word in f for f in tripwires(text))
        self.assertTrue(has("This is the Progressive archetype.", "pole named"))
        self.assertTrue(has("An Expressive code is forming.", "pole named"))
        self.assertTrue(has("The Rebel code of repair.", "named with an archetype"))
        self.assertTrue(has("These are archetypal signals.", "named with an archetype"))
        self.assertTrue(has("| Code: Residual |", "quadrant name in a Code field"))
        self.assertTrue(has("Meaning moved clockwise from Emergent.", "clockwise"))
        self.assertFalse(has("Time runs counterclockwise.", "clockwise"))
        self.assertFalse(has("Code: rebuilding trust through visible repair", "Code field"))

    def test_archetype_fixed_to_quadrant(self):
        self.assertEqual(archetype_slips("| Residual | rebuilding trust | Rebel |"),
                         ["Residual line names Rebel (fixed to Disruptive)"])
        for ok in ("Dominant (top right): Hero, Lover, Innocent.",
                   "Residual: Caregiver; tension partner Magician",
                   "Disruptive (Rebel, Sage) challenges Dominant (Hero)",
                   "Everyman vs Rebel"):
            self.assertEqual(archetype_slips(ok), [], ok)
        out = check("| Emergent | play with rules | Ruler |")
        self.assertIn("archetype outside its quadrant: archetypes are fixed to their quadrant", out["flags"])

    def test_tension_partners(self):
        for ok in ("Everyman vs Rebel, Ruler vs Sage, Caregiver vs Magician",
                   "Hero vs Jester, Lover vs Creator, Innocent vs Explorer",
                   "Tension partners: Everyman-Rebel, Ruler-Sage, Caregiver-Magician",
                   "Disruptive (Rebel, Sage) challenges Dominant (Hero)"):
            self.assertEqual(tension_slips(ok), [], ok)
        self.assertEqual(tension_slips("Caregiver vs Rebel"),
                         ["Caregiver and Rebel are not tension partners "
                          "(Caregiver's partner is Magician; Rebel's is Everyman)"])
        self.assertTrue(tension_slips("Hero vs Explorer"))
        out = check("The tension here is Innocent vs Jester.")
        self.assertIn("tension pair mismatch: partners mirror straight across the X axis", out["flags"])
        self.assertIn("tension_slips", out)

    def test_clean(self):
        self.assertEqual(tripwires("Sales data is missing, so redistribution is untested."), [])


class Menus(unittest.TestCase):
    def test_reads_menu(self):
        menu = read_menu(DIAGNOSTIC)
        self.assertEqual([m["key"] for m in menu], ["1", "2", "3", "4"])
        self.assertEqual(menu[1]["label"], "Build a hypothesis index")

    def test_no_menu(self):
        self.assertEqual(read_menu("A finished analysis with no question at the end."), [])

    def test_match_by_label_not_number(self):
        menu = read_menu(DIAGNOSTIC)
        reordered = [menu[3], menu[1], menu[0], menu[2]]
        self.assertEqual(match_label(reordered, "Build a hypothesis index"), "Build a hypothesis index")
        self.assertEqual(match_label(reordered, "hypothesis index", ["Build a hypothesis index"]), "Build a hypothesis index")
        self.assertIsNone(match_label(menu, "Run a Hofstede comparison"))

    def test_check_reports_menu_and_registry(self):
        out = check(DIAGNOSTIC, assistant="Diagnostic", choose="Build a hypothesis index")
        self.assertIn("export ends at a menu: answer it in the next prompt", out["flags"])
        self.assertEqual(out["choice"], "Build a hypothesis index")
        self.assertTrue(out["registry"]["warnings"])

    def test_unknown_assistant(self):
        out = check("text", assistant="Trend Oracle")
        self.assertIn("not one of the nine", out["registry"]["status"])


if __name__ == "__main__":
    unittest.main()
