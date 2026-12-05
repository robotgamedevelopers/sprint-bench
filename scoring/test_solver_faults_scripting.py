"""js2, python2, lua2 and moo2 drivers: a solver that raises or returns a wrong shape is a named mismatch.

Each test runs the real trusted driver over a small planted slot, through the real line bridge
(or directly, for p03) and compare_cases. A planted good solver stays ok, and a driver whose slot
cannot be loaded (a failure before the solver is called) still holds. No real time or network.
"""
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest

from test_solver_faults import FAULT, SHAPE, ROOT, bridged, direct

P02 = {"v": 1, "slot": "p02-int-bits", "op": "decode",
       "params": {"schema": {"type": "Probe", "fields": [{"name": "a", "kind": "bits", "width": 3},
                                                           {"name": "b", "kind": "bits", "width": 5}]}},
       "input": {"bytes": "8d"}}
P02_OK = {"ok": True, "value": {"a": "5", "b": "17"}}
P02_ENCODE = dict(P02, op="encode", input={"a": 5, "b": 17})
P02_ENCODED = {"ok": True, "value": {"bytes": "8d", "bits": 8}}
P01 = {"v": 1, "slot": "p01-const-enum-flags", "op": "decode", "params": {"layout": "Sample"},
       "input": {"bytes": "45"}}
P01_OK = {"ok": True, "value": {"bits": 8, "state": "5", "mask": "1"}}
P03 = {"v": 1, "slot": "p03-ranged-int", "op": "decode", "params": {"min": "0", "max": "7"},
       "input": {"bytes": "05"}}
P03_OK = {"ok": True, "value": {"integer": "5", "bits": 3}}
MISSING = ("hold", "missing-output (exited 1)")


class Lang:
    """One language: how to lay out a slot and launch each driver kind in a scratch directory."""
    tool = ""

    def setUp(self):
        if not shutil.which(self.tool):
            self.skipTest(self.tool + " is required")
        self.dir = Path(tempfile.mkdtemp(prefix="solver-faults-"))
        self.addCleanup(shutil.rmtree, self.dir, True)

    def p02(self, body, request=P02, expected=P02_OK):
        return bridged("p02-int-bits", request, self.p02_runner(body), expected, cwd=self.dir)[0]

    def p01(self, body):
        return bridged("p01-const-enum-flags", P01, self.p01_runner(body), P01_OK, cwd=self.dir)[0]

    def p03(self, body):
        return direct(self.p03_argv(body), P03, P03_OK, cwd=self.dir)[0]

    def test_p02_raise_is_a_named_mismatch(self):
        self.assertEqual(self.p02(self.P02_RAISE), FAULT)

    def test_p02_encode_raise_is_a_named_mismatch(self):
        self.assertEqual(self.p02(self.P02_RAISE, P02_ENCODE, P02_ENCODED), FAULT)

    def test_p02_wrong_shape_is_a_named_mismatch(self):
        self.assertEqual(self.p02(self.P02_SHAPE), SHAPE)

    def test_p02_good_solver_passes(self):
        self.assertEqual(self.p02(self.P02_GOOD), ("ok", ""))

    def test_p02_slot_that_cannot_load_still_holds(self):
        self.assertEqual(self.p02(None), MISSING)

    def test_token_driver_raise_wrong_shape_and_good(self):
        self.assertEqual(self.p01(self.P01_RAISE), FAULT)
        self.assertEqual(self.p01(self.P01_SHAPE), SHAPE)
        self.assertEqual(self.p01(self.P01_GOOD), ("ok", ""))

    def test_p03_raise_wrong_shape_and_good(self):
        self.assertEqual(self.p03(self.P03_RAISE), FAULT)
        self.assertEqual(self.p03(self.P03_SHAPE), SHAPE)
        self.assertEqual(self.p03(self.P03_GOOD), ("ok", ""))

    def test_p03_slot_that_cannot_load_still_holds(self):
        self.assertEqual(self.p03(None), MISSING)

    def put(self, name, text):
        if text is not None:
            (self.dir / name).write_text(text)
        return str(self.dir / name)


class Js2(Lang, unittest.TestCase):
    tool = "node"
    P02_RAISE = ("export function p02Decode() { throw new Error('putBits: not implemented'); }\n"
                 "export function p02Encode() { throw new Error('putBits: not implemented'); }\n")
    # a decoder that carries a 64-bit field through Number loses precision above 2^53
    P02_SHAPE = "export function p02Decode(w, b) { return ['ok', [2 ** 60, 17], 8]; }\n"
    P02_GOOD = "export function p02Decode(w, b) { return ['ok', [5, 17], 8]; }\n"
    P01_RAISE = "export function p01Run(t) { throw new Error('todo'); }\n"
    P01_SHAPE = "export function p01Run(t) { return ['ok', 8, 5, 1]; }\n"
    P01_GOOD = "export function p01Run(t) { return 'ok 8 5 1'; }\n"
    P03_RAISE = "export function encode() { throw new Error('todo'); }\nexport function decode() { throw new Error('todo'); }\n"
    P03_SHAPE = "export function encode() {}\nexport function decode() { return ['ok', 5, 3]; }\n"
    P03_GOOD = "export function encode() {}\nexport function decode() { return ['ok', 5n, 3]; }\n"

    def p02_runner(self, body):
        return ["node", str(ROOT / "js2/driver_p02.mjs"), self.put("slot.mjs", body)]

    def p01_runner(self, body):
        return ["node", str(ROOT / "js2/driver_p01.mjs"), self.put("slot.mjs", body)]

    def p03_argv(self, body):
        return ["node", str(ROOT / "js2/driver.mjs"), self.put("slot.mjs", body)]


class Python2(Lang, unittest.TestCase):
    tool = "python3"
    P02_RAISE = ("def decode(widths, raw):\n    raise NotImplementedError('put_bits')\n"
                 "def encode(widths, values):\n    raise NotImplementedError('put_bits')\n")
    P02_SHAPE = "def decode(widths, raw):\n    return ('ok', [5, 17.0], 8)\n"
    P02_GOOD = "def decode(widths, raw):\n    return ('ok', [5, 17], 8)\n"
    P01_RAISE = "def run(tokens):\n    raise NotImplementedError\n"
    P01_SHAPE = "def run(tokens):\n    return b'ok 8 5 1'\n"
    P01_GOOD = "def run(tokens):\n    return 'ok 8 5 1'\n"
    P03_RAISE = "def encode(lo, hi, v):\n    raise NotImplementedError\ndef decode(lo, hi, b):\n    raise NotImplementedError\n"
    P03_SHAPE = "def encode(lo, hi, v):\n    pass\ndef decode(lo, hi, b):\n    return ['ok', 5, 3]\n"
    P03_GOOD = "def encode(lo, hi, v):\n    pass\ndef decode(lo, hi, b):\n    return ('ok', 5, 3)\n"

    def p02_runner(self, body):
        return ["python3", "-B", str(ROOT / "python2/driver_p02.py"), self.put("slot.py", body)]

    def p01_runner(self, body):
        return ["python3", "-B", str(ROOT / "python2/driver_tokens.py"), self.put("slot.py", body)]

    def p03_argv(self, body):
        return ["python3", "-B", str(ROOT / "python2/driver.py"), self.put("slot.py", body)]

    def test_a_solver_exit_is_not_caught(self):
        # SystemExit is the solver ending its own process (and the perfection controls' exit):
        # still no record, a hold
        self.assertEqual(self.p02("import sys\ndef decode(widths, raw):\n    sys.exit(3)\n"),
                         ("hold", "missing-output (exited 3)"))


class Lua2(Lang, unittest.TestCase):
    tool = "lua"
    P02_RAISE = ("function p02_decode() error('put_bits: not implemented') end\n"
                 "function p02_encode() error('put_bits: not implemented') end\n")
    P02_SHAPE = "function p02_decode() return 'ok', {5, 17.5} end\nfunction p02_encode() end\n"
    P02_GOOD = "function p02_decode() return 'ok', {5, 17} end\nfunction p02_encode() end\n"
    P01_RAISE = "function run(tokens) error('todo') end\n"
    P01_SHAPE = "function run(tokens) return 8 end\n"
    P01_GOOD = "function run(tokens) return 'ok 8 5 1' end\n"
    P03_RAISE = "function encode() error('todo') end\nfunction decode() error('todo') end\n"
    P03_SHAPE = "function encode() end\nfunction decode() return 'ok', '5', 3 end\n"
    P03_GOOD = "function encode() end\nfunction decode() return 'ok', 5, 3 end\n"

    def p02_runner(self, body):
        return ["lua", str(ROOT / "lua2/driver_p02.lua"), self.put("slot.lua", body)]

    def p01_runner(self, body):
        return ["lua", str(ROOT / "lua2/driver_tokens.lua"), self.put("slot.lua", body)]

    def p03_argv(self, body):
        return ["lua", str(ROOT / "lua2/driver.lua"), self.put("slot.lua", body)]

    def test_t01_driver_raise_and_wrong_shape(self):
        request = {"v": 1, "slot": "t01-table-scalars", "op": "decode",
                   "params": {"unit": "t01pilot", "root": "Pilot"}, "input": {"bytes": "00"}}
        for body, want in (("function run(t) error('todo') end\n", FAULT),
                           ("function run(t) return nil end\n", SHAPE)):
            runner = ["lua", str(ROOT / "lua2/driver_t01.lua"), self.put("slot.lua", body)]
            self.assertEqual(bridged("t01-table-scalars", request, runner, {"ok": False, "reason": "wire"},
                                     cwd=self.dir)[0], want)


class Moo2(Lang, unittest.TestCase):
    tool = "moo"
    P02_RAISE = ("return { decode = function() error('put_bits: not implemented') end,\n"
                 "  encode = function() error('put_bits: not implemented') end }\n")
    P02_SHAPE = "return { decode = function() return { 5, 17 } end, encode = function() end }\n"
    P02_GOOD = "return { decode = function() return { '5', '17' } end, encode = function() end }\n"
    P01_RAISE = "return { run = function(t) error('todo') end }\n"
    P01_SHAPE = "return { run = function(t) return 'ok', 8 end }\n"
    P01_GOOD = "return { run = function(t) return 'ok 8 5 1' end }\n"
    P03_RAISE = "return { decode = function() error('todo') end, encode = function() error('todo') end }\n"
    P03_SHAPE = "return { decode = function() return 5, 3 end, encode = function() end }\n"
    P03_GOOD = "return { decode = function() return '5', 3 end, encode = function() end }\n"

    def driver(self, name):
        shutil.copyfile(ROOT / "moo2" / name, self.dir / "driver.moo")
        return ["moo", "driver.moo", "-a"]

    def p02_runner(self, body):
        self.put("slot_p02-int-bits.moo", body)
        return self.driver("driver_p02.moo")

    def p01_runner(self, body):
        self.put("candidate_slot.moo", body)
        return self.driver("driver_tokens.moo")

    def p03_argv(self, body):
        self.put("slot_p03-ranged-int.moo", body)
        return [*self.driver("driver.moo"), (json.dumps(P03) + "\n").encode().hex()]

    def test_p03_slot_that_cannot_load_still_holds(self):
        got = self.p03(None)
        self.assertEqual(got[0], "hold")

    def test_p02_slot_that_cannot_load_still_holds(self):
        got = self.p02(None)
        self.assertEqual(got[0], "hold")
        self.assertTrue(got[1].startswith("missing-output (exited "), got)

    def test_the_stop_halt_still_holds(self):
        # the p03 driver's documented silent halt (perfection control exit0) is unchanged
        self.assertEqual(self.p03("return { decode = function() error('stop', 0) end, encode = function() end }\n"),
                         ("hold", "missing-output"))


class ScriptingHookObservers(unittest.TestCase):
    """tools/hook_scripting.py: the Lua and Moo native-runtime observers call the runtime under pcall."""

    def observe(self, lang, slot, runtime, args):
        import sys
        sys.path.insert(0, str(ROOT / "tools"))
        import hook_scripting
        tool = "lua" if lang == "lua2" else "moo"
        if not shutil.which(tool):
            self.skipTest(tool + " is required")
        work = Path(tempfile.mkdtemp(prefix="solver-faults-"))
        self.addCleanup(shutil.rmtree, work, True)
        _, assets, _ = hook_scripting._native_recipe(lang, slot)
        (name, body), = assets
        if lang == "lua2":
            (work / "assembled-runtime.lua").write_text(runtime)
            (work / name).write_text(body)
            argv = ["lua", name, *args]
        else:
            (work / "scripting-native.moo").write_text(runtime + body)
            argv = ["moo", "scripting-native.moo", "-a", *args]
        return direct(argv, {}, {"ok": True, "value": {"reply": "ok 13 4519"}}, cwd=work)[0]

    def test_lua_token_runtime_that_raises(self):
        runtime = "return { slot_p01_const_enum_flags = function(t) error('todo') end }\n"
        self.assertEqual(self.observe("lua2", "p01-const-enum-flags", runtime, ["encode", "Sample", "2", "25"]), FAULT)
        runtime = "return { slot_p01_const_enum_flags = function(t) return 'ok 13 4519' end }\n"
        self.assertEqual(self.observe("lua2", "p01-const-enum-flags", runtime, ["encode", "Sample", "2", "25"]),
                         ("ok", ""))

    def test_moo_token_runtime_that_raises(self):
        runtime = "local Moo2 = { slot_p01_const_enum_flags = function(t) error('todo') end }\n"
        self.assertEqual(self.observe("moo2", "p01-const-enum-flags", runtime, ["encode", "Sample", "2", "25"]), FAULT)
        runtime = "local Moo2 = { slot_p01_const_enum_flags = function(t) return 'ok 13 4519' end }\n"
        self.assertEqual(self.observe("moo2", "p01-const-enum-flags", runtime, ["encode", "Sample", "2", "25"]),
                         ("ok", ""))


if __name__ == "__main__":
    unittest.main()
