"""go2 rendered slot templates: the stage guard and the template route.

A go2 card whose PATHS name a .go.tmpl asks for code that only a trusted
go2/driver_<tag>_template.go compiles and calls (tools/trial_other.py). The guard
refuses to stage such a card without that driver or without a ledger row on the
template surface; the route sends exactly the template rows to driver_template.
Stand-in shell drivers and a stand-in go: no real time, sockets or network.
"""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
import hook_go_jvm_cs  # noqa: E402
import line_bridge as lb  # noqa: E402
import trial_other  # noqa: E402

P01 = "p01-const-enum-flags"
P02 = "p02-int-bits"
P03 = "p03-ranged-int"
P07 = "p07-packet-arrays"
CARD = """---
language: go2
feature: test
slot: {slot}
base: 62c698bc9e6abc31ea0cc1cc9caa978d88577beb
---
tier: pro
PATHS: internal/codegen/go2/slot_{slot}.go, {template}internal/codegen/go2/runtime/slot_{slot}.go
TAGS: lang=go2 slot={slot}

# body
"""
TEMPLATE_ROW = {"request": {"v": 1, "slot": P01, "op": "decode", "params": {"layout": "Sample", "surface": "template"},
                            "input": {"bytes": "00"}}, "expected": {"ok": False, "reason": "refused"},
                "score_ready": True}
PLAIN_ROW = {"request": {"v": 1, "slot": P01, "op": "encode", "params": {"layout": "Sample"},
                         "input": {"state": "1", "mask": "2"}},
             "expected": {"ok": True, "value": {"bits": 9, "bytes": "0102"}}, "score_ready": True}


def request(slot, op, params, data):
    return {"v": 1, "slot": slot, "op": op, "params": params, "input": data}


def load_trial_driver():
    spec = importlib.util.spec_from_file_location("trial_driver_under_test", ROOT / "trial-driver.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Tree:
    """A copy of this scorer with one go2 card and ledger written for the test."""

    def __init__(self, tmp, slot=P01, template_path=True, driver=False, rows=(PLAIN_ROW,)):
        self.top = Path(tmp)
        self.scoring = self.top / "scoring"
        shutil.copytree(ROOT, self.scoring, ignore=shutil.ignore_patterns("__pycache__", "cases"))
        (self.scoring / "cases" / "go2").mkdir(parents=True)
        (self.top / "cards" / "go2").mkdir(parents=True)
        tmpl = f"internal/codegen/go2/runtime/slot_{slot}.go.tmpl, " if template_path else ""
        (self.top / "cards" / "go2" / "card.md").write_text(CARD.format(slot=slot, template=tmpl), encoding="utf-8")
        self.ledger = self.scoring / "cases" / "go2" / f"{slot}.jsonl"
        self.ledger.write_text("".join(json.dumps(dict(row, slot=slot)) + "\n" for row in rows), encoding="utf-8")
        tag = slot.split("-", 1)[0]
        self.driver = self.scoring / "go2" / f"driver_{tag}_template.go"
        if driver:
            self.driver.write_text("package main\n\nfunc main() {}\n", encoding="utf-8")
        elif self.driver.exists():
            self.driver.unlink()


class StageGuardTest(unittest.TestCase):
    def problem(self, **kw):
        with tempfile.TemporaryDirectory() as tmp:
            tree = Tree(tmp, **kw)
            return trial_other.go2_template_problem(tree.scoring, "go2", kw.get("slot", P01), tree.ledger)

    def test_a_template_card_without_its_driver_is_an_unsupported_pair(self):
        why = self.problem(driver=False, rows=(PLAIN_ROW, TEMPLATE_ROW))
        self.assertTrue(why.startswith("unsupported trial pair: go2/p01-const-enum-flags"), why)
        self.assertIn("driver_p01_template.go is missing", why)

    def test_a_template_card_without_a_template_row_is_an_unsupported_pair(self):
        why = self.problem(driver=True, rows=(PLAIN_ROW,))
        self.assertTrue(why.startswith("unsupported trial pair: go2/p01-const-enum-flags"), why)
        self.assertIn('no row with "surface": "template"', why)

    def test_driver_and_template_row_together_are_supported(self):
        self.assertEqual(self.problem(driver=True, rows=(PLAIN_ROW, TEMPLATE_ROW)), "")

    def test_a_card_whose_paths_name_no_template_is_not_guarded(self):
        self.assertEqual(self.problem(template_path=False, driver=False, rows=(PLAIN_ROW,)), "")

    def test_other_languages_are_not_guarded(self):
        with tempfile.TemporaryDirectory() as tmp:
            tree = Tree(tmp, driver=False)
            self.assertEqual(trial_other.go2_template_problem(tree.scoring, "python2", P01, tree.ledger), "")

    def test_stage_refuses_the_pair_and_names_it(self):
        driver = load_trial_driver()
        for kw in ({"driver": False, "rows": (PLAIN_ROW, TEMPLATE_ROW)}, {"driver": True, "rows": (PLAIN_ROW,)}):
            with tempfile.TemporaryDirectory() as tmp:
                tree = Tree(tmp, **kw)
                staged = tree.top / "staged"
                staged.mkdir()
                driver.ROOT = tree.scoring
                with self.assertRaisesRegex(ValueError, r"^unsupported trial pair: go2/p01-const-enum-flags"):
                    driver.stage("go2", P01, staged)
                self.assertFalse((staged / "commands.json").exists())

    def test_stage_goes_on_when_the_template_is_scored(self):
        driver = load_trial_driver()
        with tempfile.TemporaryDirectory() as tmp:
            tree = Tree(tmp, driver=True, rows=(PLAIN_ROW, TEMPLATE_ROW))
            staged = tree.top / "staged"
            staged.mkdir()
            driver.ROOT = tree.scoring
            driver.stage("go2", P01, staged)
            commands = json.loads((staged / "commands.json").read_text())
            self.assertIn("go build -o driver_template ./template", commands["build"][2])


def run_shell(argv, cwd, env=None, stdin=b""):
    return subprocess.run(argv, cwd=cwd, input=stdin, capture_output=True, env=env)


def stand_in(path, name):
    """A stand-in driver that names itself and echoes its arguments as one refusal token."""
    path.write_text(f"#!/bin/sh\nIFS=_\nprintf 'refuse {name}_%s\\n' \"$*\" | /usr/bin/tr A-Z a-z\n", encoding="utf-8")
    path.chmod(0o755)


class TemplateRouteTest(unittest.TestCase):
    def test_recipe_builds_and_routes_the_template_only_when_the_slot_has_a_driver(self):
        with tempfile.TemporaryDirectory() as tmp:
            tree = Tree(tmp, driver=True, rows=(PLAIN_ROW, TEMPLATE_ROW))
            build, launch = trial_other.recipe("go2", P01, tree.scoring)
            assets = dict(zip(build[4::2], build[5::2]))
            self.assertEqual(assets["trial_template.go"], tree.driver.read_text())
            self.assertIn("trial_template_fallback.sh", assets)
            self.assertIn("go build -o driver_template ./template", build[2])
            self.assertIn(trial_other._GO2_TEMPLATE_RUNNER, launch)
            tree.driver.unlink()
            build, launch = trial_other.recipe("go2", P01, tree.scoring)
            self.assertNotIn("driver_template", build[2])
            self.assertNotIn("trial_template.go", build[4::2])
            self.assertNotIn(trial_other._GO2_TEMPLATE_RUNNER, launch)

    def test_the_runner_sends_a_line_ending_in_template_to_driver_template(self):
        with tempfile.TemporaryDirectory() as tmp:
            stand_in(Path(tmp) / "driver", "standalone")
            stand_in(Path(tmp) / "driver_template", "template")
            runner = ["/bin/sh", "-c", trial_other._GO2_TEMPLATE_RUNNER + ' "$@"', "p01"]
            cases = {("decode", "Sample", "00", "template"): b"refuse template_decode_sample_00_template\n",
                     ("decode", "Sample", "00"): b"refuse standalone_decode_sample_00\n",
                     ("encode", "template", "1"): b"refuse standalone_encode_template_1\n",
                     (): b"refuse standalone_\n"}
            for args, want in cases.items():
                self.assertEqual(run_shell(runner + list(args), tmp).stdout, want, args)

    def bridge(self, tmp, slot, req, runner):
        argv = [sys.executable, "-I", str(ROOT / "tools" / "line_bridge.py"), slot,
                "/bin/sh", "-c", runner + ' "$@"', slot.split("-", 1)[0]]
        return run_shell(argv, tmp, stdin=json.dumps(req).encode())

    def test_a_template_row_reaches_driver_template_through_the_bridge(self):
        with tempfile.TemporaryDirectory() as tmp:
            stand_in(Path(tmp) / "driver", "standalone")
            stand_in(Path(tmp) / "driver_template", "template")
            runner = trial_other._GO2_TEMPLATE_RUNNER
            plain = request(P01, "decode", {"layout": "Sample"}, {"bytes": "00"})
            templ = request(P01, "decode", {"layout": "Sample", "surface": "template"}, {"bytes": "00"})
            got = self.bridge(tmp, P01, templ, runner)
            self.assertEqual(json.loads(got.stdout), {"ok": False, "reason": "template_decode_sample_00_template"})
            got = self.bridge(tmp, P01, plain, runner)
            self.assertEqual(json.loads(got.stdout), {"ok": False, "reason": "standalone_decode_sample_00"})

    def test_p03_routes_on_the_request_surface(self):
        with tempfile.TemporaryDirectory() as tmp:
            tree = Tree(tmp, slot=P03, driver=True)
            _, launch = trial_other.recipe("go2", P03, tree.scoring)
            work = Path(tmp) / "repo"
            (work / ".trial-other").mkdir(parents=True)
            for name, reply in (("driver", "standalone"), ("driver_template", "template")):
                path = work / ".trial-other" / name
                path.write_text(f"#!/bin/sh\nprintf '%s\\n' '{reply}'\n", encoding="utf-8")
                path.chmod(0o755)
            for params, want in (({"lo": "0", "hi": "7", "surface": "template"}, b"template\n"),
                                 ({"lo": "0", "hi": "7"}, b"standalone\n")):
                req = work / "request.json"
                req.write_text(json.dumps(request(P03, "encode", params, {"value": "1"})))
                env = dict(os.environ, SPRINT_BENCH_REQUEST=str(req))
                self.assertEqual(run_shell(launch, work, env=env).stdout, want, params)
            # the registered-slot observation still goes to the hook probe first
            self.assertEqual(launch[:6], ["/usr/bin/python3", "-I", "-c", hook_go_jvm_cs.ROUTE, P03, "/bin/sh"])

    def template_build(self, tmp, go_status, slot=P01):
        """Run the template build step with a stand-in go that exits go_status."""
        work = Path(tmp)
        runtime = work / "runtime"
        runtime.mkdir()
        (work.joinpath("runtime.go.tmpl")).write_text("package {{.Package}}\n")
        (runtime / f"slot_{slot}.go.tmpl").write_text("package {{.Package}}\n")
        (work / "trial_template.go").write_text("package main\n")
        reply = "refuse template_build_failed"
        (work / "trial_template_fallback.sh").write_text(f"#!/bin/sh\nprintf '%s\\n' '{reply}'\n")
        fake = work / "bin"
        fake.mkdir()
        (fake / "go").write_text(f"#!/bin/sh\nexit {go_status}\n")
        (fake / "go").chmod(0o755)
        script = f'set -eu\nruntime="$PWD/runtime"\nslot=slot_{slot}\n' + trial_other._GO2_TEMPLATE_BUILD
        env = dict(os.environ, PATH=f"{fake}:/usr/bin:/bin")
        return run_shell(["/bin/sh", "-c", script], work, env=env), work

    def test_a_template_that_does_not_compile_refuses_every_template_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            done, work = self.template_build(tmp, 1)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual((work / "template" / "foundation.go").read_text(), "package main\n")
            self.assertEqual((work / "template" / "slot_template.go").read_text(), "package main\n")
            self.assertTrue((work / "template" / "driver.go").is_file())
            self.assertEqual(run_shell([str(work / "driver_template")], work).stdout, b"refuse template_build_failed\n")
            req = request(P01, "decode", {"layout": "Sample", "surface": "template"}, {"bytes": "00"})
            self.assertEqual(lb.answer(P01, req, "refuse template_build_failed"),
                             {"ok": False, "reason": "template_build_failed"})

    def test_a_go_build_that_did_not_finish_on_its_own_ends_the_build(self):
        for status in (2, 126, 127, 137):
            with tempfile.TemporaryDirectory() as tmp:
                done, work = self.template_build(tmp, status)
                self.assertEqual(done.returncode, status)
                self.assertFalse((work / "driver_template").exists())


class BridgeTemplateTokensTest(unittest.TestCase):
    CASES = (
        ("p01-const-enum-flags", "encode", {"layout": "Sample"}, {"state": "1", "mask": "2"}),
        ("p05-int128-fixed", "decode", {"layout": "uint128"}, {"bytes": "00"}),
        ("p08-packet-structs-unions", "decode", {"layout": "ArmsDisagree"}, {"bytes": "00"}),
        ("t01-table-scalars", "decode", {"unit": "t01pilot", "root": "Pilot"}, {"bytes": "00"}),
        ("t04-table-strings-bytes", "decode", {"unit": "t04pilot", "root": "Note"}, {"bytes": "00"}),
        ("p04-floats-compressed", "decode", {"layout": "float32"}, {"bytes": "00000000"}),
        ("p06-strings-bytes", "decode", {"layout": "string", "max": "4"}, {"bytes": "00"}),
    )

    def test_every_slot_appends_template_to_its_own_token_line(self):
        for slot, op, params, data in self.CASES:
            plain = request(slot, op, params, data)
            templ = request(slot, op, dict(params, surface="template"), data)
            self.assertEqual(lb.tokens(slot, templ), lb.tokens(slot, plain) + ["template"], slot)

    def test_a_template_refusal_is_graded_as_named_and_a_success_as_the_slot_reads_it(self):
        for slot, op, params, data in self.CASES:
            templ = request(slot, op, dict(params, surface="template"), data)
            self.assertEqual(lb.answer(slot, templ, "refuse refused"), {"ok": False, "reason": "refused"}, slot)
        dec = request(P01, "decode", {"layout": "Sample", "surface": "template"}, {"bytes": "00"})
        self.assertEqual(lb.answer(P01, dec, "ok 9 1 2"),
                         lb.answer(P01, request(P01, "decode", {"layout": "Sample"}, {"bytes": "00"}), "ok 9 1 2"))
        # the standalone row keeps the ledger mapping
        self.assertEqual(lb.answer(P01, request(P01, "decode", {"layout": "Sample"}, {"bytes": "00"}), "refuse past_end"),
                         {"ok": False, "reason": "wire"})

    def test_p02_template_rows_carry_the_field_kinds_before_template(self):
        schema = {"fields": [{"name": "a", "kind": "int", "width": 3}, {"name": "b", "kind": "bool", "width": 1}]}
        dec = request(P02, "decode", {"schema": schema, "surface": "template"}, {"bytes": "0f"})
        enc = request(P02, "encode", {"schema": schema, "surface": "template"}, {"a": "-1", "b": "true"})
        self.assertEqual(lb.tokens(P02, dec), ["decode", "3,1", "0f", "int,bool", "template"])
        self.assertEqual(lb.tokens(P02, enc), ["encode", "3,1", "-1,true", "int,bool", "template"])
        self.assertEqual(lb.answer(P02, dec, "ok 4 -1 true"),
                         {"ok": True, "value": {"bits": 4, "fields": {"a": "-1", "b": "true"}}})
        self.assertEqual(lb.answer(P02, dec, "refuse refused"), {"ok": False, "reason": "refused"})
        # the folded field: go_surface no longer selects the template
        old = request(P02, "decode", {"schema": schema, "go_surface": "template"}, {"bytes": "0f"})
        self.assertEqual(lb.tokens(P02, old), ["decode", "3,1", "0f"])

    def test_p07_keeps_its_own_template_line_and_names(self):
        params = {"element": {"kind": "uint16"}, "min": "0", "max": "2", "surface": "template"}
        dec = request(P07, "decode", params, {"bytes": "0100"})
        self.assertEqual(lb.tokens(P07, dec), ["decode", "counted", "0", "2", "0100", "template"])
        self.assertEqual(lb.answer(P07, dec, "refuse past_end"), {"ok": False, "reason": "wire"})


if __name__ == "__main__":
    unittest.main()
