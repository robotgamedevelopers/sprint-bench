"""GDScript t05 table blobs: the generated-Carrier adapter route (no real time, sockets or network)."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
import gd_t05
import trial_gd

T05 = "t05-table-blobs"


class GeneratedCarrierRoute(unittest.TestCase):
    def test_recipe_routes_t05_through_the_adapter(self):
        build, launch = trial_gd.recipe(T05, ROOT)
        self.assertEqual(build[3:], ["gd-build", trial_gd._SURFACE.replace("SLOT", T05), gd_t05.UNIT, gd_t05.GENERATED])
        self.assertIn("go build -tags schema_leg_gdscript -o .trial-gd/generator ./cmd/schema", build[2])
        self.assertIn("/usr/bin/python3 -I unit.py", launch[-1])
        self.assertIn("./generator generate --lang gdscript --out emitted unit", launch[-1])

    def test_unit_script_checks_the_declaration_before_writing_it(self):
        # the request's table and field names reach a schema file only after these checks
        for check in ('raise ValueError("invalid type name")', 'raise ValueError("invalid field count")',
                      'raise ValueError("invalid field")'):
            self.assertIn(check, gd_t05.UNIT)
        self.assertIn('kind not in ("*bytes","*string","uint32")', gd_t05.UNIT)

    def test_generated_surface_answers_donor_observe_and_round_trip(self):
        for marker in ('req.input.has("donor")', 'req.input.has("observe")', '"stage":"fresh-save"',
                       '"stage":"load"', '"stage":"save"'):
            self.assertIn(marker, gd_t05.GENERATED)

    def test_other_slots_keep_their_own_recipe(self):
        with self.assertRaises(ValueError):
            trial_gd.recipe("t99-not-a-slot", ROOT)


if __name__ == "__main__":
    unittest.main()
