"""Live admission, immutable panel composition and qualified routing."""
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

    def test_browse_alias_and_routed_notice_follow_package(self):
        from browse_cards import sync
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            card = root / "extra/flash/corpus/go2/example.md"
            card.parent.mkdir(parents=True)
            body = b"Task with original line endings.\r\n"
            card.write_bytes(b"---\nnotice: extra/flash/corpus/go2/example.base/NOTICE.md\n---\n" + body)
            base = card.with_suffix(".base")
            base.mkdir()
            (base / "NOTICE.md").write_text("fixture")
            identity.sidecar(card).write_text("{}")
            sync(root, write=True)
            view = root / "flash/example.md"
            for name in ("flash/example.md", "flash/corpus/go2/example", "corpus/go2/example",
                         "cards/corpus/go2/example", "extra/flash/corpus/go2/example.md"):
                self.assertEqual(catalog.find(name, root), card)
            self.assertEqual(catalog.of(view, root), ("flash", root / "extra/flash"))
            self.assertEqual(catalog.card_name(view, root), "corpus/go2/example")
            self.assertEqual(catalog.card_files("flash", root), [card])
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "add", "."], check=True)
            dest = route.move(card, "pro", root)
            self.assertFalse(view.exists())
            self.assertEqual(catalog.find("pro/example.md", root), dest)
            self.assertEqual(dest.read_bytes(), b"---\nnotice: extra/pro/corpus/go2/example.base/NOTICE.md\n---\n" + body)
            self.assertTrue(identity.sidecar(dest).is_file())
            self.assertTrue((dest.with_suffix(".base") / "NOTICE.md").is_file())
            sync(root)
            reserve = route.move(dest, "extra", root)
            self.assertFalse((root / "pro/example.md").exists())
            self.assertEqual(catalog.roots(root)["extra"], root / "extra/reserve")
            self.assertEqual(catalog.find("extra/corpus/go2/example", root), reserve)
            self.assertEqual(catalog.card_files("extra", root), [reserve])

    def test_full_and_partial_panels(self):
        # Language-neutral cards use "any" alongside the 18 runtime languages.
        self.assertEqual((len(catalog.LANGUAGES - {"any"}), catalog.TARGET), (18, 1000))
        self.assertIn("any", catalog.LANGUAGES)
        self.assertEqual(Counter(catalog.READY_LIMITS.values()), {56: 10, 55: 8})
        self.assertEqual(Counter(catalog.RELEASE_100_LIMITS.values()), {6: 10, 5: 8})
        for tier in catalog.TIERS:
            limits = catalog.TIER_LIMITS[tier]
            if tier in ("flash", "heavy", "frontier", "beyond"):
                catalog.check_capacity(["go"] * 2000, tier)
                continue
            full = [lang for lang, limit in limits.items() for _ in range(limit)]
            # Pro also admits 55 language-neutral cards beyond the runtime quotas.
            capacity = 1055 if tier == "pro" else 0
            self.assertEqual(len(full), capacity)
            catalog.check_capacity(full, tier)
            with self.assertRaisesRegex(ValueError, f"more than {capacity}"):
                catalog.check_capacity(full + ["go"], tier)
            if tier == "pro":
                for lang, limit in limits.items():
                    with self.assertRaisesRegex(ValueError, f"maximum {limit}"):
                        catalog.check_capacity([lang] * (limit + 1), tier)
        with self.assertRaisesRegex(ValueError, "unknown flash language"):
            catalog.check_capacity(["other"])

    def test_published_schedules_resolve_to_exact_revisions(self):
        self.assertEqual(len(catalog.legacy_cards(catalog.ROOT)), 100)
        historical = catalog.legacy_cards(catalog.ROOT, 500)
        self.assertEqual(len(historical), 500)
        manifest = json.loads((catalog.ROOT / "panels/five-tier-500.json").read_bytes())
        expected = [r for r in manifest["cards"] if r["catalog"] in catalog.TIERS]
        self.assertEqual([(catalog.card_name(p), route.brief_sha256(p)) for p in historical],
                         [(r["card"], r["brief_sha256"]) for r in expected])

    def test_qualified_overflow_proofs_and_failures(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            rows = []
            for i in range(58):
                folder = "flash" if i < 55 else "incoming"
                p = root / folder / "go2" / f"p{i}.md"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(f"---\nlanguage: go2\nslot: p{i}\n---\nBody {i}\n")
                identity.sidecar(p).write_text(json.dumps(identity.derive(p, root)))
                rows.append(dict(card="go2/" + p.stem, language="go", directory="cards",
                                 brief_sha256=route.brief_sha256(p), proof=f"packet-{i}"))
            self.assertEqual(len(route.plan(rows, root)), 3)
            ordered = rows[55:] + rows[:55]
            balanced = route.balance_qualified(ordered, root)
            self.assertEqual([r["directory"] for r in balanced], ["flash"] * 58)
            self.assertEqual([r["proof"] for r in balanced], [r["proof"] for r in ordered])
            self.assertEqual({(p.stem, w) for p, w in route.plan(balanced, root)},
                             {("p55", catalog.READY), ("p56", catalog.READY), ("p57", catalog.READY)})
            with self.assertRaisesRegex(ValueError, "omits installed"):
                route.balance_qualified(ordered[:-1], root)
            with self.assertRaisesRegex(ValueError, "demote"):
                route.balance_qualified([dict(rows[0], directory="extra")] + rows[1:], root)
            with self.assertRaisesRegex(ValueError, "repeated"):
                route.balance_qualified(ordered + [ordered[0]], root)
            curated = [dict(r, directory="extra") if r["card"] == "go2/p57" else r for r in ordered]
            self.assertEqual(route.balance_qualified(curated, root)[2]["directory"], "extra")
            pro = [dict(r, directory="pro") if r["card"] == "go2/p57" else r for r in ordered]
            routed = route.balance_qualified(pro, root)
            self.assertEqual(routed[2]["directory"], "pro")
            self.assertIn(("p57", "pro"), {(p.stem, target) for p, target in route.plan(routed, root)})
            for field, value, error in [("brief_sha256", "wrong", "brief"), ("language", "cpp", "differs")]:
                stale = [dict(ordered[0], **{field:value})] + ordered[1:]
                with self.assertRaisesRegex(ValueError, error):
                    route.plan(route.balance_qualified(stale, root), root)


if __name__ == "__main__":
    unittest.main()
