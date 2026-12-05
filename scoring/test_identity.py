"""Tests for card identity (scoring/identity.py) and its guard in scoring/route.py.

Temporary trees only: no real time, sockets or network.
Run: python3 -m unittest discover scoring -p 'test_identity*'
"""
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
import corpus_card  # noqa: E402
import identity  # noqa: E402
import route  # noqa: E402


def corpus(root, folder, lang, card, source, revision=1):
    path = root / folder / "corpus" / lang / f"{card}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\nfamily: corpus\nslot: {card}\nlanguage: {lang}\nrevision: {revision}\n---\n"
                    f"PATHS: x\nTAGS: lang={lang} source={source} kind=spec-impl\n", encoding="utf-8")
    return path


def install(path, root, **change):
    ident = dict(identity.derive(path, root), **change)
    identity.sidecar(path).write_text(json.dumps(ident), encoding="utf-8")
    return ident


class IdentityTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def check(self):
        return [message for _, _, message in identity.problems(self.root)]

    def test_derived_keys(self):
        cc = corpus(self.root, "cards", "cpp2", "codecontests-1131-a-sea-battle-cpp", "codecontests/1131-a-sea-battle")
        ident = identity.derive(cc, self.root)
        self.assertEqual((ident["problem_key"], ident["aliases"], ident["language"]),
                         ("codeforces:1131A", ["codecontests:1131-a-sea-battle"], "cpp"))
        port = self.root / "cards" / "port" / "fixed" / "zig" / "atan2.md"
        port.parent.mkdir(parents=True)
        port.write_text("---\nlibrary: fixed\nunit: atan2\nslot: port-fixed-atan2\nrevision: 3\n---\nbody\n")
        self.assertEqual(identity.derive(port, self.root)["problem_key"], "fixed:atan2")
        schema = self.root / "incoming" / "go2" / "ranged-integers.md"
        schema.parent.mkdir(parents=True)
        schema.write_text("---\nlanguage: go2\nslot: p03-ranged-int\nbase: abc\n---\nbody\n")
        self.assertEqual((identity.derive(schema, self.root)["problem_key"], identity.derive(schema, self.root)["language"]),
                         ("schema:p03-ranged-int", "go"))

    def test_clean_tree_and_ports_across_languages(self):
        for lang in ("java2", "cpp2", "rust2"):
            install(corpus(self.root, "cards", lang, f"humaneval-159-{lang}", "humaneval/159"), self.root)
        self.assertEqual(self.check(), [])

    def test_duplicate_across_folders(self):
        install(corpus(self.root, "cards", "java2", "humaneval-159-java", "humaneval/159"), self.root)
        install(corpus(self.root, "incoming", "java2", "he-159-java-again", "humaneval/159"), self.root)
        found = self.check()
        self.assertTrue(any(line.startswith("duplicate:") and "humaneval:159" in line for line in found), found)

    def test_same_name_and_pair_in_two_folders(self):
        install(corpus(self.root, "cards", "java2", "humaneval-159-java", "humaneval/159"), self.root)
        install(corpus(self.root, "incoming", "java2", "humaneval-159-java", "humaneval/159"), self.root)
        found = identity.problems(self.root)
        self.assertTrue(any(kind == "duplicate" and len({str(p) for p in paths}) == 2 for kind, paths, _ in found), found)

    def test_alias_collision(self):
        install(corpus(self.root, "cards", "cpp2", "codecontests-1131-a-sea-battle-cpp",
                       "codecontests/1131-a-sea-battle"), self.root)
        other = corpus(self.root, "extra", "cpp2", "sea-battle-cpp", "codeforces/1131A")
        install(other, self.root)  # codeforces:1131A by its own upstream id
        found = self.check()
        self.assertTrue(any(line.startswith("duplicate:") and "codeforces:1131A" in line for line in found), found)

    def test_conflicting_upstream_id(self):
        card = corpus(self.root, "cards", "java2", "humaneval-159-java", "humaneval/159")
        install(card, self.root, problem_key="humaneval:160")
        self.assertTrue(any("conflict with its upstream id humaneval:159" in line for line in self.check()))

    def test_crosswalk_conflict(self):
        install(corpus(self.root, "cards", "cpp2", "codecontests-1131-a-sea-battle-cpp",
                       "codecontests/1131-a-sea-battle"), self.root)
        walk = self.root / identity.CROSSWALK
        walk.parent.mkdir(parents=True, exist_ok=True)
        walk.write_text("codecontests:1131-a-sea-battle\tcodeforces:9999Z\n")
        self.assertTrue(any("in the crosswalk" in line for line in self.check()))

    def test_revision_swap(self):
        card = corpus(self.root, "cards", "java2", "humaneval-159-java", "humaneval/159", revision=1)
        install(card, self.root)
        self.assertEqual(self.check(), [])
        # the new revision replaces the old in place, with its sidecar: one installed revision
        corpus(self.root, "cards", "java2", "humaneval-159-java", "humaneval/159", revision=2)
        self.assertTrue(any("r1" in line and "r2" in line for line in self.check()))  # stale sidecar
        install(card, self.root)
        self.assertEqual(self.check(), [])
        # both revisions installed at once is a duplicate
        install(corpus(self.root, "incoming", "java2", "humaneval-159-java-r1", "humaneval/159", revision=1), self.root)
        self.assertTrue(any(line.startswith("duplicate:") for line in self.check()))

    def test_missing_sidecar(self):
        corpus(self.root, "cards", "java2", "humaneval-159-java", "humaneval/159")
        self.assertTrue(any("no readable identity sidecar" in line for line in self.check()))

    def test_route_refuses_before_any_move(self):
        moved = []
        with mock.patch.object(route.identity, "problems", lambda root: [("duplicate", (), "duplicate: a and b are both x in go")]), \
                mock.patch.object(route, "move", lambda *a, **k: moved.append(a)), \
                redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
            code = route.main(["--move", "go2/ranged-integers", "cards"])
        self.assertEqual((code, moved), (2, []))


class ImportTest(unittest.TestCase):
    """corpus_card import against a populated catalog: checked whole before anything is written."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "bench"
        self.exports = Path(self.tmp.name) / "exports"
        self.private = Path(self.tmp.name) / "private"
        # a populated catalog: humaneval:159 in java (READY) and codeforces:1131A in cpp (incoming)
        install(corpus(self.root, "cards", "java2", "humaneval-159-java", "humaneval/159", revision=2), self.root)
        install(corpus(self.root, "incoming", "cpp2", "codecontests-1131-a-sea-battle-cpp",
                       "codecontests/1131-a-sea-battle"), self.root)
        self.before = self.snapshot()

    def snapshot(self):
        return {str(p.relative_to(self.root)): p.read_bytes() for p in sorted(self.root.rglob("*")) if p.is_file()}

    def export(self, card, lang, source, kind="spec-impl"):
        src = self.exports / card
        (src / "base" / "tests").mkdir(parents=True)
        spec = {"language": "x", "canary": "c-" + card, "cases": []}
        (src / "base" / "tests" / "check.json").write_text(json.dumps(spec))
        (src / "base" / "main.x").write_text("stub\n")
        (src / "base" / "NOTICE.md").write_text("Licence: MIT\n")
        brief = (f"PATHS: main.x\nDONE-WHEN: python3 tests/check.py\nTAGS: lang={lang} source={source} kind={kind}\n")
        (src / "BRIEF.md").write_text(brief)
        (self.private / card).mkdir(parents=True)
        (self.private / card / "referee.json").write_text(json.dumps(spec))
        base = sorted(corpus_card.base_commits(src / "base", card, "x"))[0]
        return {"card": card, "base": base, "brief_sha256": identity_sha(brief), "owned": ["main.x"]}

    def run_import(self, rows):
        with mock.patch.object(corpus_card.C, "validate", lambda meta: None):
            return corpus_card.import_all(rows, self.exports, self.private, root=self.root)

    def test_new_port_with_port_of_is_written(self):
        row = dict(self.export("humaneval-159-rust", "rust2", "humaneval/159", kind="port"),
                   port_of="humaneval:159@java#2")
        written, refused = self.run_import([row])
        self.assertEqual(refused, [])
        side = json.loads(identity.sidecar(self.root / "incoming/corpus/rust2/humaneval-159-rust.md").read_text())
        self.assertEqual(side["port_of"], "humaneval:159@java#2")

    def test_duplicate_import_leaves_no_residue(self):
        row = self.export("he-159-java-again", "java2", "humaneval/159")
        written, refused = self.run_import([row])
        self.assertEqual(written, [])
        self.assertTrue(any(line.startswith("duplicate") for line in refused), refused)
        self.assertEqual(self.snapshot(), self.before)

    def test_alias_conflict_import(self):
        row = dict(self.export("sea-battle-cpp", "cpp2", "codeforces/1131A"))
        written, refused = self.run_import([row])
        self.assertTrue(any(line.startswith("duplicate") and "codeforces:1131A" in line for line in refused), refused)
        self.assertEqual(self.snapshot(), self.before)

    def test_supplied_alias_conflict(self):
        row = self.export("humaneval-160-cpp", "cpp2", "humaneval/160")
        row["identity"] = {"identity": "card-identity/1", "problem_key": "humaneval:160", "language": "cpp",
                           "revision": 1, "aliases": ["codecontests:1131-a-sea-battle"], "port_of": None,
                           "source_ids": ["humaneval/160"]}
        written, refused = self.run_import([row])
        self.assertTrue(any(line.startswith("duplicate") for line in refused), refused)
        self.assertEqual(self.snapshot(), self.before)

    def test_invalid_supplied_identity_leaves_catalog_unchanged(self):
        row = self.export("humaneval-162-rust", "rust2", "humaneval/162")
        path = self.exports / row["card"] / "identity.json"
        for value in (None, [], "humaneval:162"):
            for placement in ("row", "file"):
                with self.subTest(value=value, placement=placement):
                    if placement == "file":
                        path.write_text(json.dumps(value))
                    candidate = dict(row, identity=value) if placement == "row" else row
                    written, refused = self.run_import([candidate])
                    self.assertFalse(written)
                    self.assertIn("malformed supplied identity", " ".join(refused))
                    self.assertEqual(self.snapshot(), self.before)
                    if path.exists():
                        path.unlink()

    def test_conflicting_supplied_identities_leave_catalog_unchanged(self):
        row = self.export("humaneval-162-rust", "rust2", "humaneval/162")
        ident = {"identity": "card-identity/1", "problem_key": "humaneval:162", "language": "rust",
                 "revision": 1, "aliases": [], "port_of": None, "source_ids": ["humaneval/162"]}
        path = self.exports / row["card"] / "identity.json"
        path.write_text(json.dumps(dict(ident, aliases=["archive:162"])))
        written, refused = self.run_import([dict(row, identity=ident)])
        self.assertFalse(written)
        self.assertIn("manifest and export identities disagree", " ".join(refused))
        self.assertEqual(self.snapshot(), self.before)

    def test_port_of_conflicts(self):
        for port_of in ("humaneval:159@java#1", "humaneval:159@go#2", "humaneval:160@java#2"):
            with self.subTest(port_of=port_of):
                row = dict(self.export(f"p-{port_of[-6:].replace('@', '').replace('#', '')}-rust".lower(),
                                       "rust2", "humaneval/159", kind="port"), port_of=port_of)
                written, refused = self.run_import([row])
                self.assertTrue(any(line.startswith("port") for line in refused), refused)
                self.assertEqual(self.snapshot(), self.before)

    def test_port_without_port_of_is_refused(self):
        row = self.export("humaneval-159-go", "go2", "humaneval/159", kind="port")
        written, refused = self.run_import([row])
        self.assertTrue(any("without port_of" in line for line in refused), refused)
        self.assertEqual(self.snapshot(), self.before)

    def test_one_bad_card_writes_none_of_the_batch(self):
        good = self.export("humaneval-1-cpp", "cpp2", "humaneval/1")
        bad = self.export("he-159-java-again", "java2", "humaneval/159")
        written, refused = self.run_import([good, bad])
        self.assertEqual(written, [])
        self.assertEqual(self.snapshot(), self.before)


def identity_sha(text):
    import hashlib
    return hashlib.sha256(text.encode()).hexdigest()


if __name__ == "__main__":
    unittest.main()
