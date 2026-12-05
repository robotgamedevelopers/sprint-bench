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
        return identity.problems(self.root)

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
        with mock.patch.object(route.identity, "problems", lambda root: ["duplicate: a and b are both x in go"]), \
                mock.patch.object(route, "move", lambda *a, **k: moved.append(a)), \
                redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
            code = route.main(["--move", "go2/ranged-integers", "cards"])
        self.assertEqual((code, moved), (2, []))


if __name__ == "__main__":
    unittest.main()
