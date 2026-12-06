"""Boundary cases for the 256-place READY catalog."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import catalog
import identity
import route


class CapacityTest(unittest.TestCase):
    def test_full_panel_and_overflow(self):
        languages = sorted(catalog.LANGUAGES)
        self.assertEqual((len(languages), catalog.TARGET), (18, 256))
        ready = languages * 14 + languages[:4]
        catalog.check_capacity(ready)
        with self.assertRaisesRegex(ValueError, "more than 256"):
            catalog.check_capacity(ready + [languages[4]])

    def test_flexible_places_in_partial_panel(self):
        languages = sorted(catalog.LANGUAGES)
        catalog.check_capacity(languages[:4] * 15)
        with self.assertRaisesRegex(ValueError, "4 languages"):
            catalog.check_capacity(languages[:5] * 15)
        with self.assertRaisesRegex(ValueError, "maximum 15"):
            catalog.check_capacity(["go"] * 16)
        with self.assertRaisesRegex(ValueError, "unknown READY language"):
            catalog.check_capacity(["other"])

    def test_route_uses_installed_language_before_moving(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            paths = []
            for i in range(16):
                folder = "cards" if i < 15 else "extra"
                p = root / folder / "go2" / f"p{i}.md"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(f"---\nlanguage: go2\nslot: p{i}\n---\nBody {i}\n")
                identity.sidecar(p).write_text(json.dumps(identity.derive(p, root)))
                paths.append(p)
            rows = [dict(card="go2/" + p.stem, language="go", directory="cards",
                         brief_sha256=route.brief_sha256(p)) for p in paths]
            with self.assertRaisesRegex(ValueError, "maximum 15"):
                route.plan(rows, root)
            rows[-1]["directory"] = "extra"
            self.assertEqual(route.plan(rows, root), [])
            with self.assertRaisesRegex(ValueError, "repeated"):
                route.plan(rows + [rows[-1]], root)
            rows[-1].update(directory="cards", language="cpp")
            with self.assertRaisesRegex(ValueError, "differs from installed go"):
                route.plan(rows, root)
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(route.main(["--move", "go2/p15", "cards"], root), 2)
            self.assertTrue(paths[-1].is_file())
            self.assertFalse((root / "cards/go2/p15.md").exists())
