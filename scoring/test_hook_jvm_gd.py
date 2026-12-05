"""JVM second declarations and the GDScript t07 carrier observations (no real time, sockets or network)."""
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
import case_ledger
import compare_cases
import hook_jvm_gd
import trial_gd
import trial_jvm

T07 = "t07-table-fixed-counted-arrays"
# Languages whose own ledger is held by the private referee: the card pins its digest, the bytes are not public.
PRIVATE_LEDGERS = {("kotlin", "t04-table-strings-bytes"), ("kotlin", "t01-table-scalars"),
                   ("scala", "t01-table-scalars"), ("kotlin", "t06-table-by-value-pointers"),
                   ("scala", "t08-table-unbounded-lists"), ("scala", "t09-table-pointer-lists")}


class SecondDeclarations(unittest.TestCase):
    def test_each_card_builds_two_units_and_scores_both(self):
        for (lang, slot), (alias, published, path, filename) in trial_jvm._SECOND_UNITS.items():
            with self.subTest(lang=lang, slot=slot):
                build, launch = trial_jvm.recipe(lang, slot, ROOT)
                units = json.loads(build[-3])
                self.assertEqual(list(units), [published, alias])
                self.assertEqual(units[alias], {filename: (ROOT / path).read_text(encoding="utf-8")})
                self.assertEqual((build[-1], launch[-1]), (alias, alias))
                # The language's own ledger is pinned by its card, extends the
                # slot's ledger and observes the alternate declaration.
                problem = case_ledger.pin_problem(ROOT.parent / "cards", ROOT, lang, slot)
                ledger = case_ledger.ledger_path(ROOT, lang, slot)
                if (lang, slot) in PRIVATE_LEDGERS:
                    # Held by the private referee: only its digest is public.
                    self.assertTrue(problem.startswith("missing case ledger"), problem)
                    continue
                if (lang, slot) != ("scala", "t01-table-scalars"):  # its pin is revised with the card elsewhere
                    self.assertEqual(problem, "")
                rows = compare_cases.cases(slot, ledger)
                shared = compare_cases.cases(slot, ROOT / "cases" / (slot + ".jsonl"))
                self.assertEqual(rows[:len(shared)], shared)
                extra = [json.loads(request)["params"] for request, _ in rows[len(shared):]]
                self.assertTrue(extra)
                self.assertTrue(all(p["unit"] == alias for p in extra))

    def test_alternate_shares_package_root_and_field_names(self):
        def shape(text):
            text = re.sub(r"//[^\n]*", "", text)
            package = re.search(r"^package (\w+)", text, re.M).group(1)
            tables = {}
            for name, body in re.findall(r"table (\w+)\s*\{([^}]*)\}", text):
                tables[name] = sorted(line.split()[0] for line in body.strip().splitlines() if line.strip())
            return package, tables
        primary = {"t01-table-scalars": "jvm/t01/Pilot.schema", "t04-table-strings-bytes": "jvm/t04/Note.schema",
                   "t06-table-by-value-pointers": "jvm/t06/Graph.schema", "t08-table-unbounded-lists": "jvm/t08/Wides.schema",
                   "t09-table-pointer-lists": "jvm/t09/Shared.schema"}
        for (_, slot), (_, _, path, _) in trial_jvm._SECOND_UNITS.items():
            with self.subTest(slot=slot):
                a = (ROOT / primary[slot]).read_text(encoding="utf-8")
                b = (ROOT / path).read_text(encoding="utf-8")
                self.assertEqual(shape(a), shape(b))
                self.assertNotEqual(re.sub(r"//[^\n]*", "", a), re.sub(r"//[^\n]*", "", b))

    def test_launch_selects_artifact_and_names_the_published_unit(self):
        for (lang, slot), (alias, published, _, _) in trial_jvm._SECOND_UNITS.items():
            with self.subTest(lang=lang, slot=slot):
                _, launch = trial_jvm.recipe(lang, slot, ROOT)
                program = launch[3].removesuffix("sys.exit(main())\n")
                with tempfile.TemporaryDirectory() as tmp, patch.object(sys, "argv", ["runner", *launch[4:]]):
                    request = Path(tmp) / "in"
                    seen = []
                    ns = {}
                    exec(program, ns)
                    ns["launch"] = lambda jar, body: seen.append((jar.name, json.loads(body))) or 0
                    with patch.dict(ns["os"].environ, SPRINT_BENCH_REQUEST=str(request)):
                        for unit in (published, alias):
                            request.write_text(json.dumps(dict(v=1, slot=slot, op="decode", params=dict(unit=unit, root="R"),
                                                               input=dict(bytes=""))))
                            self.assertEqual(ns["main"](), 0)
                self.assertEqual([jar for jar, _ in seen], ["0.jar", "1.jar"])
                self.assertEqual([body["params"]["unit"] for _, body in seen], [published, published])

    def test_unit_file_names_stay_inside_the_unit(self):
        build, _ = trial_jvm.recipe("scala", "t01-table-scalars", ROOT)
        program = build[3].removesuffix("sys.exit(main())\n")
        units = json.loads(build[4 + 3])
        units["t01alternate"] = {"../escape.schema": "x"}
        argv = [*build[4:7], json.dumps(units), *build[8:]]
        with tempfile.TemporaryDirectory() as tmp, patch.object(sys, "argv", ["runner", *argv]):
            ns = {}
            exec(program, ns)
            root = Path(tmp)
            pilot = root / "tables/t01pilot/Pilot.schema"
            pilot.parent.mkdir(parents=True)
            pilot.write_text("x")
            ns.update(repo=root, assets=root / "assets", tool=lambda _: Path("/bin/true"), run=lambda *a, **k: None,
                      compile_unit=lambda *a: None, scala_libraries=lambda _: "")
            with self.assertRaises(ValueError):
                ns["main"]()
            self.assertFalse((root / "escape.schema").exists())


class GdT07Carrier(unittest.TestCase):
    def test_hook_rows_are_fixed(self):
        self.assertTrue(hook_jvm_gd.applies("gdscript", T07))
        for lang, slot in (("kotlin", "t01-table-scalars"), ("scala", "t09-table-pointer-lists"), ("gdscript", "t08-table-unbounded-lists")):
            self.assertFalse(hook_jvm_gd.applies(lang, slot))
        rows = hook_jvm_gd.hook_rows("gdscript", T07)
        self.assertEqual(rows, hook_jvm_gd.hook_rows("gdscript", T07))
        self.assertEqual([r["request"]["op"] for r in rows], ["registered-slot", "carrier-default-values"])
        for r in rows:
            self.assertEqual(r["request"], {"v": 1, "slot": T07, "op": r["request"]["op"], "params": {}, "input": {}})
        self.assertEqual(set(rows[0]["expected"]["value"]), set(hook_jvm_gd.CARRIER_KEYS))
        self.assertTrue(all(rows[0]["expected"]["value"].values()))
        self.assertEqual(rows[1]["expected"]["value"]["items"], {"type": "integer-sequence", "elements": ["0", "0"]})
        self.assertEqual(rows[1]["expected"]["value"]["slots"], {"type": "integer-sequence", "elements": ["0", "0", "0"]})

    def test_born_counts_follow_the_basket_declaration(self):
        text = (ROOT / "jvm/t07/Basket.schema").read_text(encoding="utf-8")
        self.assertRegex(text, r"items\s+\[%d\.\.\d+\]int32" % hook_jvm_gd.BORN["items"])
        self.assertRegex(text, r"slots\s+\[%d\]int16" % hook_jvm_gd.BORN["slots"])

    def test_build_compiles_the_observer_into_the_candidate_package(self):
        build, launch = trial_gd.recipe(T07, ROOT)
        script = build[2]
        self.assertIn("-overlay .trial-gd/observe-src/overlay.json", script)
        self.assertIn("internal/codegen/gdscript/zz_trial_t07_observer.go", script)
        self.assertIn("exit 125", script)  # an occupied observer path is refused, never overwritten
        self.assertIn("func TrialSlotCarrier(", build[6])
        self.assertIn("func TrialBasketDefaultModule(", build[6])
        self.assertIn("func live(", build[8])
        self.assertEqual(build[9], (ROOT / "jvm/t07/Basket.schema").read_text(encoding="utf-8"))

    def test_launch_routes_each_op(self):
        _, launch = trial_gd.recipe(T07, ROOT)
        select = launch[-1]
        for op, want in (("carrier", ["./carrier"]), ("registered-slot", ["./observe", "Basket.schema"]),
                         ("decode", "godot-main"), ("carrier-default-values", "observe-emit")):
            with self.subTest(op=op), tempfile.TemporaryDirectory() as tmp:
                request = Path(tmp) / "req.json"
                request.write_text(json.dumps({"v": 1, "slot": T07, "op": op, "params": {}, "input": {}}))
                godot = Path(tmp) / "godot"
                godot.write_text("")
                godot.chmod(0o700)
                calls = []

                class Stop(Exception):
                    pass

                def execv(path, argv):
                    calls.append(argv)
                    raise Stop

                def run(argv, **kw):
                    calls.append(argv)
                    raise Stop
                import os
                import subprocess
                with patch.object(os, "execv", execv), patch.object(subprocess, "run", run), \
                        patch.dict(os.environ, SPRINT_BENCH_REQUEST=str(request), GODOT=str(godot)):
                    with self.assertRaises(Stop):
                        exec(select, {"__name__": "__main__"})
                if want == "godot-main":
                    self.assertEqual(calls[0][0], str(godot))
                    self.assertIn("res://main.gd", calls[0])
                elif want == "observe-emit":
                    self.assertEqual(calls[0][:2], ["./observe", "Basket.schema"])
                    self.assertEqual(len(calls[0]), 3)
                else:
                    self.assertEqual(calls[0], want)


P02 = "p02-int-bits"


class GdP02GeneratedCode(unittest.TestCase):
    """The p02 hook cases: the solver's generator on the scorer's two packet declarations."""

    def rows(self):
        return hook_jvm_gd.hook_rows("gdscript", P02)

    def test_applies_to_gdscript_p02_only(self):
        self.assertTrue(hook_jvm_gd.applies("gdscript", P02))
        for lang in ("c2", "kotlin", "scala", "odin", "zig"):
            self.assertFalse(hook_jvm_gd.applies(lang, P02))
        self.assertFalse(hook_jvm_gd.applies("gdscript", "p03-ranged-int"))

    def test_rows_are_fixed_and_valid_hook_cases(self):
        rows = self.rows()
        self.assertEqual(rows, self.rows())
        self.assertEqual(len(rows), 8)
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "p02.jsonl"
            ledger.write_text((ROOT / "cases" / (P02 + ".jsonl")).read_text(encoding="utf-8"))
            cases = case_ledger_hooks(ledger)
        hooks = [c for c in cases if c.source == "hook"]
        self.assertEqual([c.id for c in hooks], [f"case-hook-{i}" for i in range(8)])
        for row, case in zip(rows, hooks):
            self.assertEqual(json.loads(case.payload), row["request"])
            self.assertEqual(case.expected, row["expected"])
        ops = [r["request"]["op"] for r in rows]
        self.assertEqual(set(ops), {hook_jvm_gd.P02_ENCODE, hook_jvm_gd.P02_DECODE})
        self.assertEqual({r["request"]["params"]["type"] for r in rows}, set(hook_jvm_gd.P02_TYPES))

    def test_packets_follow_lsb_first_two_complement(self):
        # Independent of p02_pack: one hand-packed SignedMix and WideMix packet.
        rows = self.rows()
        self.assertEqual(rows[0]["expected"]["value"],
                         {"encoded": True, "bytes": "ffd1ffffff1f00f0ffffffff1f0000000000000010"})
        self.assertEqual(rows[1]["request"]["input"]["bytes"], rows[0]["expected"]["value"]["bytes"])
        self.assertEqual(rows[1]["expected"]["value"]["fields"], rows[0]["request"]["input"]["values"])
        self.assertEqual(rows[2]["request"]["input"]["bytes"], "80ffffffffefff1f00000000e0ffffffffffffff0f")
        self.assertEqual(rows[5]["expected"]["value"],
                         {"encoded": True, "bytes": "fffffffffffffffffffff7ffffffffffffffffffffff03"})
        self.assertEqual(rows[6]["request"]["input"]["bytes"], "0400000000000000692454555555555555550300000000")
        # 165 and 178 bits: 21 and 23 bytes; the truncated decode is one byte short.
        self.assertEqual(len(rows[7]["request"]["input"]["bytes"]), 2 * 22)
        self.assertEqual(rows[7]["expected"]["value"], {"decoded": False, "fields": {}})

    def test_out_of_field_values_are_refused(self):
        rows = self.rows()
        for index in (3, 4):
            self.assertEqual(rows[index]["expected"]["value"], {"encoded": False, "bytes": ""})
        pack = hook_jvm_gd.p02_pack
        base = dict(a=0, b=0, c=0, d=0, e=0, f=0)
        for name, bad in (("a", 128), ("a", -129), ("b", 32), ("b", -1), ("c", 1 << 31),
                          ("d", -(1 << 15) - 1), ("e", 1 << 40), ("f", 1 << 63)):
            self.assertIsNone(pack("SignedMix", {**base, name: bad}), (name, bad))
        self.assertIsNone(pack("WideMix", dict(flag=1, g=0, h=0, u=0, s=0, k=0)))
        self.assertEqual(pack("SignedMix", {**base, "a": -128}), bytes([0x80]) + bytes(20))

    def test_declaration_file_matches_the_model(self):
        text = (ROOT / hook_jvm_gd.P02_SCHEMA).read_text(encoding="utf-8")
        text = re.sub(r"//[^\n]*", "", text)
        self.assertRegex(text, r"^package p02hook\b")
        types = {name: body for name, body in re.findall(r"type (\w+)\s*\{([^}]*)\}", text)}
        self.assertEqual(set(types), set(hook_jvm_gd.P02_TYPES))
        spell = {"int": "int{}", "uint": "uint{}", "bits": "bits({})", "bool": "bool"}
        for name, fields in hook_jvm_gd.P02_TYPES.items():
            declared = [line.split() for line in types[name].strip().splitlines() if line.strip()]
            self.assertEqual(declared, [[member, spell[kind].format(width)] for member, kind, width in fields])

    def test_build_makes_the_generator_and_writes_the_declaration(self):
        build, launch = trial_gd.recipe(P02, ROOT)
        script = build[2]
        self.assertIn("go build -tags schema_leg_gdscript -o .trial-gd/generator ./cmd/schema", script)
        self.assertIn(".trial-gd/p02-unit/P02Hook.schema", script)
        # the bridge and the observer are written after the candidate runtime is copied
        self.assertLess(script.index("runtime/*.gd"), script.index("main.gd"))
        self.assertLess(script.index("runtime/*.gd"), script.index("p02_hook.gd"))
        self.assertIn('load("res://P02Hook.gd")', build[5])
        self.assertEqual(build[6], (ROOT / hook_jvm_gd.P02_SCHEMA).read_text(encoding="utf-8"))
        self.assertIn('Slot.surface("trial_observe", [request])', build[4])

    def run_select(self, op, generator_rc=0, emitted=True):
        _, launch = trial_gd.recipe(P02, ROOT)
        select = launch[-1]
        import os
        import subprocess
        calls = []

        class Stop(Exception):
            pass

        def execv(path, argv):
            calls.append(("execv", argv))
            raise Stop

        def run(argv, **kw):
            calls.append(("run", argv))
            if argv[0] == "./generator":
                folder = argv[argv.index("--out") + 1]
                if emitted:
                    Path(folder, "P02Hook.gd").write_text("")
                return subprocess.CompletedProcess(argv, generator_rc, b"", b"refused")
            kw["stdout"].write(b'{"ok":true,"value":{"encoded":true,"bytes":"00"}}\n')
            return subprocess.CompletedProcess(argv, 0)

        raw = io.BytesIO()
        out = io.TextIOWrapper(raw, encoding="utf-8", write_through=True)
        with tempfile.TemporaryDirectory() as tmp:
            request = Path(tmp) / "req.json"
            request.write_text(json.dumps({"v": 1, "slot": P02, "op": op, "params": {}, "input": {}}))
            godot = Path(tmp) / "godot"
            godot.write_text("")
            godot.chmod(0o700)
            Path(tmp, "p02_hook.gd").write_text("")
            cwd = os.getcwd()
            os.chdir(tmp)
            try:
                with patch.object(os, "execv", execv), patch.object(subprocess, "run", run), \
                        patch.dict(os.environ, SPRINT_BENCH_REQUEST=str(request), GODOT=str(godot)), \
                        patch.object(sys, "stdout", out), patch.object(sys, "stderr", io.TextIOWrapper(io.BytesIO(), encoding="utf-8")):
                    try:
                        exec(select, {"__name__": "__main__"})
                    except Stop:
                        pass
                    except SystemExit as stop:
                        calls.append(("exit", stop.code))
            finally:
                os.chdir(cwd)
        out.flush()
        return calls, raw.getvalue().decode()

    def test_ledger_ops_run_the_surface_bridge(self):
        for op in ("decode", "encode"):
            calls, _ = self.run_select(op)
            self.assertEqual(len(calls), 1)
            self.assertEqual(calls[0][0], "execv")
            self.assertIn("res://main.gd", calls[0][1])

    def test_hook_ops_generate_then_observe(self):
        for op in (hook_jvm_gd.P02_ENCODE, hook_jvm_gd.P02_DECODE):
            calls, _ = self.run_select(op)
            self.assertEqual(calls[0][1][:4], ["./generator", "generate", "--lang", "gdscript"])
            self.assertEqual(calls[0][1][-1], "p02-unit")
            self.assertIn("res://p02_hook.gd", calls[1][1])

    def test_a_refusing_generator_is_a_completed_mismatch(self):
        for rc, emitted in ((1, False), (0, False)):
            calls, out = self.run_select(hook_jvm_gd.P02_ENCODE, generator_rc=rc, emitted=emitted)
            self.assertEqual([c[0] for c in calls], ["run", "exit"])
            self.assertEqual(calls[-1][1], 0)
            self.assertEqual(json.loads(out), {"ok": True, "value": {"generated": False}})
            self.assertNotIn(json.loads(out), [r["expected"] for r in self.rows()])


def case_ledger_hooks(ledger):
    import hook_cases
    return hook_cases.case_list("gdscript", P02, ledger)


if __name__ == "__main__":
    unittest.main()
