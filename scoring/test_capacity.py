"""Boundary cases for the five 100-card difficulty tiers and qualified overflow."""
from collections import Counter
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import catalog
import identity
import route


class CapacityTest(unittest.TestCase):
    def test_route_preserves_solver_brief_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "extra/go2/newlines.md"
            path.parent.mkdir(parents=True)
            body = b"first\r\nnotice: extra/recorded\r\nlast"
            path.write_bytes(b"---\nnotice: extra/go2/newlines.md\n---\n" + body)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "add", "-f", str(path)], check=True)
            pin = route.brief_sha256(path)
            dest = route.move(path, "heavy", root)
            self.assertEqual(route.brief_sha256(dest), pin)
            self.assertEqual(dest.read_bytes(), b"---\nnotice: heavy/go2/newlines.md\n---\n" + body)

    def test_full_and_partial_panels(self):
        self.assertEqual((len(catalog.LANGUAGES), catalog.TARGET), (18, 100))
        combined = Counter()
        for tier in catalog.TIERS:
            limits = catalog.TIER_LIMITS[tier]
            self.assertEqual(Counter(limits.values()), {6: 10, 5: 8})
            full = [lang for lang, limit in limits.items() for _ in range(limit)]
            catalog.check_capacity(full, tier)
            with self.assertRaisesRegex(ValueError, "more than 100"):
                catalog.check_capacity(full + ["go"], tier)
            for lang, limit in limits.items():
                with self.assertRaisesRegex(ValueError, f"maximum {limit}"):
                    catalog.check_capacity([lang] * (limit + 1), tier)
            combined.update(full)
        self.assertEqual(Counter(combined.values()), {27: 4, 28: 14})
        with self.assertRaisesRegex(ValueError, "unknown flash language"):
            catalog.check_capacity(["other"])

    def test_qualified_overflow_proofs_and_failures(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            rows = []
            for i in range(8):
                folder = "flash" if i < 5 else "incoming"
                p = root / folder / "go2" / f"p{i}.md"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(f"---\nlanguage: go2\nslot: p{i}\n---\nBody {i}\n")
                identity.sidecar(p).write_text(json.dumps(identity.derive(p, root)))
                rows.append(dict(card="go2/" + p.stem, language="go", directory="cards",
                                 brief_sha256=route.brief_sha256(p), proof=f"packet-{i}"))
            with self.assertRaisesRegex(ValueError, "maximum 6"):
                route.plan(rows, root)
            ordered = rows[5:] + rows[:5]
            balanced = route.balance_qualified(ordered, root)
            self.assertEqual([r["directory"] for r in balanced], ["flash", "extra", "extra"] + ["flash"] * 5)
            self.assertEqual([r["proof"] for r in balanced], [r["proof"] for r in ordered])
            self.assertEqual({(p.stem, w) for p, w in route.plan(balanced, root)},
                             {("p5", catalog.READY), ("p6", catalog.EXTRA), ("p7", catalog.EXTRA)})
            with self.assertRaisesRegex(ValueError, "omits installed"):
                route.balance_qualified(ordered[:-1], root)
            with self.assertRaisesRegex(ValueError, "demote"):
                route.balance_qualified([dict(rows[0], directory="extra")] + rows[1:], root)
            with self.assertRaisesRegex(ValueError, "repeated"):
                route.balance_qualified(ordered + [ordered[0]], root)
            pro = [dict(r, directory="pro") if r["card"] == "go2/p7" else r for r in ordered]
            routed = route.balance_qualified(pro, root)
            self.assertEqual(routed[2]["directory"], "pro")
            self.assertIn(("p7", "pro"), {(p.stem, target) for p, target in route.plan(routed, root)})
            for field, value, error in [("brief_sha256", "wrong", "brief"), ("language", "cpp", "differs")]:
                stale = [dict(ordered[0], **{field:value})] + ordered[1:]
                with self.assertRaisesRegex(ValueError, error):
                    route.plan(route.balance_qualified(stale, root), root)


if __name__ == "__main__":
    unittest.main()
