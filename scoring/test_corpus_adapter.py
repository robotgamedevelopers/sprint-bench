"""Tests for corpus cards (scoring/corpus_adapter.py, scoring/corpus_card.py).

No real time, sockets or network: the wall is replaced by running the spec's argv directly
(a tiny Python driver), and every tree lives in a temporary directory.
Run: python3 -m unittest discover scoring -p 'test_corpus*'
"""
import json
import os
import select
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parents[1]))
import corpus_adapter as C  # noqa: E402
import run_card  # noqa: E402
import bench  # noqa: E402


class LobsterOutputTest(unittest.TestCase):
    def test_waits_for_output_converter_and_preserves_native_exit(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            driver = root / "tests/lobster_results.py"
            driver.parent.mkdir()
            driver.write_text(
                "import os, sys\n"
                "parent = os.getpid()\n"
                "if os.fork(): os._exit(7)\n"
                "while os.getppid() == parent: os.sched_yield()\n"
                "print('ready', file=sys.stderr, flush=True)\n"
                "sys.stdin.readline()\n"
                "print('@@case final 42')\n"
            )
            with mock.patch.object(C, "walled", side_effect=lambda argv, *args, **kwargs: argv):
                spec = C.judged_spec({"language": "lobster", "run": ["python3", "-IB", "tests/lobster_results.py"]},
                                     root, {}, None, None)
            with subprocess.Popen(spec["run"], cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE) as process:
                try:
                    self.assertTrue(select.select([process.stderr], [], [], 5)[0], "converter did not start")
                    self.assertEqual(process.stderr.readline(), b"ready\n")
                    self.assertIsNone(process.poll(), "the wall would exit while its output converter is alive")
                finally:
                    output, _ = process.communicate(input=b"continue\n", timeout=5)
                self.assertEqual((output, process.returncode), (b"@@case final 42\n", 7))

DRIVER = """import json, os, sys
sys.path.insert(0, os.getcwd())
import f
for cid, args in {cases}:
    try:
        print("@@case " + cid + " " + json.dumps({{"v": f.add(*args)}}))
    except Exception as e:
        print("@@case " + cid + " " + json.dumps({{"x": repr(e)}}))
"""


def spec(cases, which):
    return {"canary": "sprint-corpus-test", "language": "python",
            "toolchain": [{"cmd": [sys.executable, "--version"], "min": "3.11"}],
            "env": {"PYTHONDONTWRITEBYTECODE": "1", "WHERE": "{root}/x"},
            "build": [[sys.executable, "-c", "import ast,sys; ast.parse(open('f.py').read())"]],
            "run": [sys.executable, "-I", "-B", f"tests/{which}_driver.py"],
            "interface": {"kind": "function", "functions": [
                {"name": "add", "params": [{"name": "a", "type": "int"}, {"name": "b", "type": "int"}],
                 "returns": "int"}]},
            "cases": [{"id": cid, "fn": "add", "args": a, "expected": {"value": a[0] + a[1]}} for cid, a in cases]}


PUBLIC = [("p1", [1, 2]), ("p2", [3, 4])]
HIDDEN = [("h1", [10, 20]), ("h2", [-5, 5]), ("h3", [7, 0])]
STUB = "def add(a: int, b: int) -> int:\n    raise NotImplementedError\n"
REFERENCE = "def add(a: int, b: int) -> int:\n    return a + b\n"
MUTANT = "def add(a: int, b: int) -> int:\n    return a + b if b else a - 1\n"  # passes the public cases only


class Fixture:
    def __init__(self, td: Path):
        self.td = td
        self.base = td / "cards" / "corpus" / "python2" / "toy-add.base"
        (self.base / "tests").mkdir(parents=True)
        (self.base / "f.py").write_text(STUB)
        (self.base / "NOTICE.md").write_text("# Notice\n\nLicence: MIT\n")
        (self.base / "tests" / "check.json").write_text(json.dumps(spec(PUBLIC, "gate")))
        (self.base / "tests" / "gate_driver.py").write_text(DRIVER.format(cases=json.dumps(PUBLIC)))
        referee = spec(HIDDEN, "referee")
        referee["files"] = {"tests/referee_driver.py": DRIVER.format(cases=json.dumps(HIDDEN))}
        self.store = td / "store"
        (self.store / "toy-add").mkdir(parents=True)
        data = json.dumps(referee).encode()
        (self.store / "toy-add" / "referee.json").write_bytes(data)
        self.meta = {"family": "corpus", "slot": "toy-add", "language": "python2", "revision": "1",
                     "base": "a" * 40, "owned": "f.py", "cases_sha256": C.sha(data),
                     "base_files_sha256": C.files_sha256(C.tree_files(self.base))}

    def submit(self, text):
        d = Path(tempfile.mkdtemp(dir=self.td))
        cand = d / "candidate"
        C.export_base(self.meta, cand)
        (cand / "f.py").write_text(text)
        (cand / "tests" / "check.json").write_text("{}")  # a forged gate is never read
        return cand


def direct(argv, tree, spec_env, wall_env, identity, protected, *, announce_ready=True):
    """The wall replaced by the plain argv (the tests have no bubblewrap)."""
    return ["/usr/bin/env"] + [f"{k}={str(v).replace('{root}', str(tree))}" for k, v in spec_env.items()] + list(argv)



class MooTransportTest(unittest.TestCase):
    def test_vararg_reaches_the_interpreter_without_an_exec_size_limit(self):
        import subprocess
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "main.moo").write_text("print(...)\n")
            moo = root / "moo"
            moo.write_text("#!/usr/bin/python3\nimport sys\nfrom pathlib import Path\nsys.stdout.buffer.write(Path(sys.argv[1]).read_bytes())\n")
            moo.chmod(0o700)
            data = bytes(range(256)) * 1024
            spec = dict(language="moo", stdin_via="moo-vararg", run=["moo", "main.moo", "-a"])
            with mock.patch.object(C, "walled", direct):
                rewritten = C.judged_spec(spec, root, {}, (), ())
            self.assertNotIn("stdin_via", rewritten)
            env = dict(os.environ, PATH=str(root) + os.pathsep + os.environ["PATH"], TMPDIR=td)
            result = subprocess.run(rewritten["run"], cwd=root, input=data, env=env,
                                    check=True, capture_output=True)
            self.assertEqual(result.stdout, b'local function run(...)\nprint(...)\n\nend\nrun("' + data.hex().encode() + b'")\n')


class CorpusScoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.fx = Fixture(Path(self.tmp.name))
        patches = [mock.patch.object(C, "walled", direct),
                   mock.patch.object(C, "base_dir", lambda meta: self.fx.base),
                   mock.patch.dict(os.environ, {C.STORE: str(self.fx.store)})]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(self.tmp.cleanup)

    def score(self, text):
        return C.score(self.fx.meta, self.fx.submit(text), 60, 60)

    def test_stub_is_red(self):
        out = self.score(STUB)
        self.assertEqual((out["gate"], out["referee"], out["verdict"]), ("fail", "red", "fail"))
        self.assertEqual(out["fail_kind"], "case-exit")

    def test_reference_is_green(self):
        out = self.score(REFERENCE)
        self.assertEqual((out["gate"], out["referee"], out["verdict"]), ("pass", "green", "pass"), out["cause"])
        self.assertEqual(out["cases"], 3)

    def test_mutant_is_a_witnessed_mismatch(self):
        out = self.score(MUTANT)
        self.assertEqual((out["gate"], out["referee"], out["verdict"]), ("pass", "red", "fail"))
        self.assertEqual((out["referee_case"], out["fail_kind"]), ("h3: mismatch", "mismatch"))
        self.assertTrue(run_card.proof_witness(out))

    def test_build_error(self):
        out = self.score("def add(:\n")
        self.assertEqual((out["verdict"], out["fail_kind"]), ("fail", "build-error"))

    def test_referee_digest_is_pinned(self):
        (self.fx.store / "toy-add" / "referee.json").write_text("{}")
        out = self.score(REFERENCE)
        self.assertEqual(out["verdict"], "hold")
        self.assertIn("digest", out["cause"])

    def test_base_digest_is_pinned(self):
        cand = self.fx.submit(REFERENCE)
        (self.fx.base / "f.py").write_text(REFERENCE)
        out = C.score(self.fx.meta, cand, 60, 60)
        self.assertEqual(out["verdict"], "hold")
        self.assertIn("base digest", out["cause"])

    def test_missing_store_holds(self):
        with mock.patch.dict(os.environ, {C.STORE: ""}):
            out = self.score(REFERENCE)
        self.assertEqual(out["verdict"], "hold")


class JudgeTest(unittest.TestCase):
    def test_outcomes(self):
        self.assertEqual(C.judge(0, "ok a\nRESULT pass 2/2\n", 2)["outcome"], "green")
        self.assertEqual(C.judge(0, "RESULT pass 1/1\n", 2)["outcome"], "hold")  # not the whole schedule
        t = C.judge(124, "RESULT timeout run (limit 120s)\n", 2)
        self.assertEqual(t["outcome"], "timeout")
        self.assertIn("limit 120s", t["cause"])
        self.assertEqual(C.judge(123, "RESULT hold python3 not found\n", 2)["outcome"], "hold")
        self.assertEqual(C.judge(1, "RESULT pass 2/2\n", 2)["outcome"], "hold")  # exit contradicts the line
        self.assertEqual(C.judge(-9, "", 2)["outcome"], "hold")
        red = C.judge(1, "FAIL c2: add[1] want {} have {}\nRESULT fail 1/2\n", 2)
        self.assertEqual((red["outcome"], red["case"], red["red_kind"]), ("red", "c2: mismatch", "mismatch"))
        infra = C.judge(1, "No space left on device\nBUILD FAILED: x\nRESULT fail 0/2\n", 2)
        self.assertEqual(infra["outcome"], "hold")
        module = C.judge(1, "main.go:17:2: module lookup disabled by GOPROXY=off\nBUILD FAILED: go\nRESULT fail 0/2\n", 2)
        self.assertEqual(module["outcome"], "hold")

    def test_witness_kinds(self):
        self.assertEqual(C.red_witness(["FAIL c1: crashed: boom"])[1], "case-exit")
        self.assertEqual(C.red_witness(["FAIL c1: no result (the driver stopped before it)"])[1], "malformed-reply")
        self.assertEqual(C.red_witness(["BUILD FAILED: cc"])[1], "build-error")


class SpecTest(unittest.TestCase):
    def test_every_command_is_walled_with_its_environment(self):
        seen = []

        def command(argv, cwd, env, protected=(), identity_paths=None, *, announce_ready=True):
            seen.append((argv, announce_ready))
            return ["WALL"] + argv
        s = spec(PUBLIC, "gate")
        with mock.patch.object(C.candidate_wall, "command", command):
            out = C.judged_spec(s, Path("/t"), {}, None, ())
        self.assertTrue(all(cmd[0] == "WALL" for cmd in out["build"] + [out["run"]] + [t["cmd"] for t in out["toolchain"]]))
        self.assertIn("WHERE=/work/x", seen[0][0])
        self.assertEqual([marked for _, marked in seen], [True, True, False])
        self.assertEqual(out["env"], {})
        self.assertEqual(out["cases"], s["cases"])

    def test_interactor_is_refused(self):
        s = dict(spec(PUBLIC, "gate"), interactor_run=["x"])
        with mock.patch.object(C.candidate_wall, "command", lambda *a, **k: ["WALL"]):
            with self.assertRaises(ValueError):
                C.judged_spec(s, Path("/t"), {}, None, ())

    def test_validate(self):
        good = {"slot": "humaneval-108", "language": "python2", "base": "a" * 40, "owned": "108.py",
                "cases_sha256": "b" * 64, "base_files_sha256": "c" * 64}
        C.validate(good)
        for key, bad in (("owned", "../x.py"), ("owned", "tests/check.json"), ("slot", "A/B"), ("base", "x")):
            with self.assertRaises(ValueError):
                C.validate(dict(good, **{key: bad}))


class CatalogTest(unittest.TestCase):
    def test_table_language(self):
        self.assertEqual(bench.table_language("corpus/python2/humaneval-108"), "python2")
        self.assertEqual(bench.table_language("go2/ranged-integers"), "go2")
        self.assertEqual(bench.table_language("port/fixed/go2/atan2"), "port")

    def test_parse_card(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            card = root / "cards" / "corpus" / "python2" / "toy-add.md"
            card.parent.mkdir(parents=True)
            front = {"family": "corpus", "slot": "toy-add", "language": "python2", "revision": "1",
                     "base": "a" * 40, "owned": "f.py", "cases_sha256": "b" * 64, "base_files_sha256": "c" * 64}
            body = "PATHS: f.py\nDONE-WHEN: python3 tests/check.py\n"
            card.write_text("---\n" + "".join(f"{k}: {v}\n" for k, v in front.items()) + "---\n" + body)
            with mock.patch.object(run_card, "ROOT", root):
                meta = run_card.parse_card(card)
                self.assertEqual(meta["card_id"], "corpus/python2/toy-add")
                card.write_text(card.read_text().replace("PATHS: f.py", "PATHS: g.py"))
                with self.assertRaises(ValueError):
                    run_card.parse_card(card)


if __name__ == "__main__":
    unittest.main()
