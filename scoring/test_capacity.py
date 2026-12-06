"""Boundary cases for the 1,000-place READY catalog and qualified overflow."""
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
    def test_full_and_partial_panels(self):
        self.assertEqual((len(catalog.LANGUAGES), catalog.TARGET), (18, 1000))
        self.assertEqual(sum(n == 56 for n in catalog.READY_LIMITS.values()), 10)
        full = [lang for lang, limit in catalog.READY_LIMITS.items() for _ in range(limit)]
        catalog.check_capacity(full)
        with self.assertRaisesRegex(ValueError, "more than 1000"):
            catalog.check_capacity(full + ["go"])
        for lang, limit in catalog.READY_LIMITS.items():
            with self.subTest(lang=lang):
                catalog.check_capacity([lang] * limit)
                with self.assertRaisesRegex(ValueError, f"maximum {limit}"):
                    catalog.check_capacity([lang] * (limit + 1))
        with self.assertRaisesRegex(ValueError, "unknown READY"):
            catalog.check_capacity(["other"])

    def test_qualified_overflow_proofs_and_failures(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            rows = []
            for i in range(58):
                folder = "cards" if i < 55 else "incoming"
                p = root / folder / "go2" / f"p{i}.md"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(f"---\nlanguage: go2\nslot: p{i}\n---\nBody {i}\n")
                identity.sidecar(p).write_text(json.dumps(identity.derive(p, root)))
                rows.append(dict(card="go2/" + p.stem, language="go", directory="cards",
                                 brief_sha256=route.brief_sha256(p), proof=f"packet-{i}"))
            with self.assertRaisesRegex(ValueError, "maximum 56"):
                route.plan(rows, root)
            ordered = rows[55:] + rows[:55]
            balanced = route.balance_qualified(ordered, root)
            self.assertEqual([r["directory"] for r in balanced], ["cards", "extra", "extra"] + ["cards"] * 55)
            self.assertEqual([r["proof"] for r in balanced], [r["proof"] for r in ordered])
            self.assertEqual({(p.stem, w) for p, w in route.plan(balanced, root)},
                             {("p55", catalog.READY), ("p56", catalog.EXTRA), ("p57", catalog.EXTRA)})
            with self.assertRaisesRegex(ValueError, "omits installed"):
                route.balance_qualified(ordered[:-1], root)
            with self.assertRaisesRegex(ValueError, "demote"):
                route.balance_qualified([dict(rows[0], directory="extra")] + rows[1:], root)
            with self.assertRaisesRegex(ValueError, "repeated"):
                route.balance_qualified(ordered + [ordered[0]], root)
            for field, value, error in [("brief_sha256", "wrong", "brief"), ("language", "cpp", "differs")]:
                stale = [dict(ordered[0], **{field:value})] + ordered[1:]
                with self.assertRaisesRegex(ValueError, error):
                    route.plan(route.balance_qualified(stale, root), root)


if __name__ == "__main__":
    unittest.main()
