"""Tests for the render_map.py axis check."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


class RendererAxes(unittest.TestCase):
    def run_map(self, spec):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(spec, fh)
        return subprocess.run([sys.executable, str(HERE / "render_map.py"), fh.name, "--ascii"],
                              capture_output=True, text=True)

    def test_wrong_axes_refused(self):
        r = self.run_map({"map": "culture", "y_top": "High status", "y_bottom": "Low status",
                          "cells": {"residual": ["a"]}})
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("NONCANONICAL AXES", r.stderr)

    def test_canonical_and_absent_axes_render(self):
        ok = self.run_map({"map": "culture", "axes": {"y_top": "Static"},
                           "cells": {"emergent": ["b"]}})
        self.assertEqual(ok.returncode, 0)
        self.assertEqual(self.run_map({"map": "culture", "cells": {}}).returncode, 0)

    def test_override_for_critique(self):
        r = self.run_map({"map": "culture", "y_top": "High status", "noncanonical_ok": True,
                          "cells": {}})
        self.assertEqual(r.returncode, 0)


    def test_old_wording_read_as_static_progressive(self):
        r = self.run_map({"map": "culture", "y_top": "Mainstream / norm affirmation",
                          "y_bottom": "norm resistance", "cells": {}})
        self.assertEqual(r.returncode, 0)
        self.assertIn("old axis wording", r.stderr)
        self.assertIn("TOP: Static", r.stdout)

    def test_half_names_drawn_as_poles(self):
        r = self.run_map({"map": "culture", "y_top": "Mainstream", "y_bottom": "Subculture",
                          "cells": {}})
        self.assertEqual(r.returncode, 0)
        self.assertIn("names a half, not a pole", r.stderr)
        self.assertIn("TOP: Static", r.stdout)
        self.assertIn("BOTTOM: Progressive", r.stdout)

    def test_optional_halves_and_fixed_archetypes(self):
        r = self.run_map({"map": "culture", "show_halves": True, "show_archetypes": True,
                          "cells": {"residual": ["a"]}})
        self.assertEqual(r.returncode, 0)
        self.assertIn("Static (above the X axis: Mainstream)", r.stdout)
        self.assertIn("Progressive (below the X axis: Subculture)", r.stdout)
        for line in ("Everyman, Ruler, Caregiver", "Innocent, Lover, Hero",
                     "Explorer, Creator, Jester", "Rebel, Sage, Magician"):
            self.assertIn(line, r.stdout)


class CultureMapAxisTests(unittest.TestCase):
    def test_culture_map_uses_static_progressive(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write('{"map": "culture"}')
        out = subprocess.run(
            [sys.executable, str(HERE / "render_map.py"), fh.name],
            capture_output=True, text=True, check=True,
        ).stdout
        Path(fh.name).unlink()
        self.assertIn("Static", out)
        self.assertIn("Progressive", out)
        for old in ("Mainstream", "Subculture", "norm affirmation", "norm resistance"):
            self.assertNotIn(old, out)


class RendererOverflow(unittest.TestCase):
    def test_overfull_svg_is_rejected_without_partial_output(self):
        with tempfile.TemporaryDirectory() as folder:
            spec = Path(folder) / "map.json"
            spec.write_text(json.dumps({"map": "culture", "cells": {"residual": ["A distinct research signal"] * 40}}))
            result = subprocess.run([sys.executable, str(HERE / "render_map.py"), str(spec)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MAP OVERFLOW", result.stderr)
            self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
