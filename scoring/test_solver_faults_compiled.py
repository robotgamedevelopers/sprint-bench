"""Compiled drivers (rust2, go2, java2, csharp2): a solver that panics or throws is a named mismatch.

Each test builds the real trusted driver with a small planted slot, the way the recipe does, and
runs it through the real line bridge (or directly, for p03) and compare_cases. A planted good
solver stays ok; a driver that cannot be started, or that fails before it calls the solver,
still holds. No real time or network.
"""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from test_solver_faults import FAULT, SHAPE, ROOT, bridged, direct, outcome_of

P02 = {"v": 1, "slot": "p02-int-bits", "op": "decode",
       "params": {"schema": {"type": "Probe", "fields": [{"name": "a", "kind": "bits", "width": 3},
                                                           {"name": "b", "kind": "bits", "width": 5}]}},
       "input": {"bytes": "8d"}}
P02_OK = {"ok": True, "value": {"a": "5", "b": "17"}}
P01 = {"v": 1, "slot": "p01-const-enum-flags", "op": "decode", "params": {"layout": "Sample"},
       "input": {"bytes": "45"}}
P01_OK = {"ok": True, "value": {"bits": 8, "state": "5", "mask": "1"}}
P03 = {"v": 1, "slot": "p03-ranged-int", "op": "decode", "params": {"min": "0", "max": "7"},
       "input": {"bytes": "05"}}
P03_OK = {"ok": True, "value": {"integer": "5", "bits": 3}}
T04 = {"v": 1, "slot": "t04-table-strings-bytes", "op": "decode",
       "params": {"unit": "t04pilot", "root": "Note"}, "input": {"bytes": "00"}}
T04_OK = {"ok": True, "value": {"title": "", "payload": "", "seq": 0}}


class Scratch:
    tool = ""

    def setUp(self):
        if not shutil.which(self.tool):
            self.skipTest(self.tool + " is required")
        self.dir = Path(tempfile.mkdtemp(prefix="solver-faults-"))
        self.addCleanup(shutil.rmtree, self.dir, True)


class Rust2(Scratch, unittest.TestCase):
    tool = "rustc"
    T04_SURFACE = ("pub enum Reason { Wire, KindMismatch, OutOfRange, LengthOverBound, InvalidValue }\n"
                   "pub fn encode(_t: &[u8], _p: &[u8], _s: i64) -> Result<(Vec<u8>, u64), Reason> { Err(Reason::Wire) }\n")

    def build(self, driver, slot_name, slot_text):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        shutil.copyfile(ROOT / "rust2" / driver, work / "driver.rs")
        (work / slot_name).write_text("#![allow(dead_code, unused)]\n" + slot_text)
        subprocess.run(["rustc", "--edition", "2021", "-C", "debuginfo=0", "-o", str(work / "driver"),
                        str(work / "driver.rs")], check=True, capture_output=True, cwd=work)
        return str(work / "driver")

    def t04(self, decode_body):
        exe = self.build("driver_t04.rs", "slot_t04-table-strings-bytes.rs", self.T04_SURFACE +
                         "pub fn decode(raw: &[u8]) -> Result<(Vec<u8>, Vec<u8>, i64, u64), Reason> {"
                         + decode_body + "}\n")
        return bridged("t04-table-strings-bytes", T04, [exe], T04_OK)[0]

    def test_t04_panicking_solver_is_a_named_mismatch(self):
        # the rust2 t04 case: a legitimate invocation panics inside the solver (exit 101, no reply)
        self.assertEqual(self.t04("let _ = raw[7]; unreachable!()"), FAULT)
        self.assertEqual(self.t04("todo!()"), FAULT)
        self.assertEqual(self.t04("Ok((vec![], vec![], 0, 8))"), ("ok", ""))

    def test_t04_driver_failure_before_the_call_still_holds(self):
        exe = self.build("driver_t04.rs", "slot_t04-table-strings-bytes.rs", self.T04_SURFACE +
                         "pub fn decode(raw: &[u8]) -> Result<(Vec<u8>, Vec<u8>, i64, u64), Reason> { todo!() }\n")
        # odd hex: the driver refuses its own token before the call (the solver would panic)
        done = subprocess.run([exe, "decode", "Note", "0"], input=b"decode Note 0\n", capture_output=True)
        self.assertEqual((done.returncode, done.stdout), (1, b""))
        self.assertEqual(outcome_of(94, b"", b"\nline_bridge: driver exited 1 with no record\n", True),
                         ("hold", "missing-output (exited 1)"))
        self.assertEqual(bridged("t04-table-strings-bytes", T04, [str(self.dir / "absent")], T04_OK)[0][0], "hold")

    def test_p02_panic_and_wrong_shape(self):
        surface = ("pub enum Refusal { PastEnd, NonzeroPadding, TrailingData }\n"
                   "pub fn encode(_w: &[u32], _v: &[u64]) -> Result<(Vec<u8>, u64), ()> { Err(()) }\n")
        for body, want in (("panic!(\"put_bits: not implemented\")", FAULT),
                           ("Ok((vec![5], 8))", SHAPE),
                           ("Ok((vec![5, 17], 8))", ("ok", ""))):
            exe = self.build("driver_p02.rs", "slot_p02-int-bits.rs", surface +
                             "pub fn decode(_w: &[u32], _r: &[u8]) -> Result<(Vec<u64>, u64), Refusal> {" + body + "}\n")
            self.assertEqual(bridged("p02-int-bits", P02, [exe], P02_OK)[0], want, body)

    def test_p01_token_driver_panic_and_disallowed_refusal(self):
        surface = ("pub enum Reason { Wire, InvalidValue }\n"
                   "pub fn encode(_s: u64, _m: u64) -> Result<(Vec<u8>, u64), Reason> { Err(Reason::Wire) }\n")
        for body, want in (("unimplemented!()", FAULT), ("Err(Reason::InvalidValue)", SHAPE),
                           ("Ok((5, 1, 8))", ("ok", ""))):
            exe = self.build("driver_p01.rs", "slot_p01-const-enum-flags.rs", surface +
                             "pub fn decode(_r: &[u8]) -> Result<(u64, u64, u64), Reason> {" + body + "}\n")
            self.assertEqual(bridged("p01-const-enum-flags", P01, [exe], P01_OK)[0], want, body)

    def test_p03_direct_driver_panic(self):
        surface = "pub fn encode(_l: i64, _h: i64, _v: i64) -> Result<(Vec<u8>, u32), ()> { Err(()) }\n"
        for body, want in (("panic!()", FAULT), ("Ok((5, 3))", ("ok", ""))):
            exe = self.build("driver.rs", "slot_p03-ranged-int.rs", surface +
                             "pub fn decode(_l: i64, _h: i64, _b: &[u8]) -> Result<(i64, u32), ()> {" + body + "}\n")
            self.assertEqual(direct([exe], P03, P03_OK)[0], want, body)


class Go2(Scratch, unittest.TestCase):
    tool = "go"
    P06 = {"v": 1, "slot": "p06-strings-bytes", "op": "decode", "params": {"layout": "bytes", "max": "4"},
           "input": {"bytes": "00"}}
    P06_OK = {"ok": True, "value": {"bytes": "", "bits": 8}}

    def build(self, driver, slot_text):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        shutil.copyfile(ROOT / "go2" / driver, work / "driver.go")
        (work / "slot.go").write_text("package main\n\n" + slot_text)
        (work / "go.mod").write_text("module trial\n\ngo 1.21\n")
        env = dict(os.environ, CGO_ENABLED="0", GOTOOLCHAIN="local", GOPROXY="off", GOFLAGS="-mod=mod",
                   GOCACHE=str(self.dir / "gocache"), GOPATH=str(self.dir / "gopath"))
        subprocess.run(["go", "build", "-o", "driver", "driver.go", "slot.go"], check=True, capture_output=True,
                       cwd=work, env=env)
        return str(work / "driver")

    def test_p06_panic_wrong_shape_and_good(self):
        for body, want in (('panic("put_bytes: not implemented")', FAULT),
                           ('return nil, 8, "kind_mismatch"', SHAPE),
                           ('return []byte{}, 8, ""', ("ok", ""))):
            exe = self.build("driver_p06.go", "func p06Encode(s bool, m int, in []byte) ([]byte, int, string) { return nil, 0, \"\" }\n"
                             "func p06Decode(s bool, m int, in []byte) ([]byte, int, string) { " + body + " }\n")
            self.assertEqual(bridged("p06-strings-bytes", self.P06, [exe], self.P06_OK)[0], want, body)

    def test_p06_driver_failure_before_the_call_still_holds(self):
        exe = self.build("driver_p06.go", "func p06Encode(s bool, m int, in []byte) ([]byte, int, string) { panic(1) }\n"
                         "func p06Decode(s bool, m int, in []byte) ([]byte, int, string) { panic(1) }\n")
        done = subprocess.run([exe, "decode", "nope", "4", "00"], capture_output=True)
        self.assertEqual((done.returncode, done.stdout), (1, b""))
        self.assertEqual(bridged("p06-strings-bytes", self.P06, [str(self.dir / "absent")], self.P06_OK)[0][0], "hold")

    def test_token_driver_panic_wrong_shape_and_good(self):
        for body, want in (('panic("todo")', FAULT), ('return "ok 8 5 1\\n"', SHAPE), ('return "ok 8 5 1"', ("ok", ""))):
            exe = self.build("driver_tokens.go", "func run(tokens []string) string { " + body + " }\n")
            self.assertEqual(bridged("p01-const-enum-flags", P01, [exe], P01_OK)[0], want, body)

    def test_p03_direct_driver_panic(self):
        enc = "func p03Encode(lo, hi, v int64) ([]byte, int, bool) { return nil, 0, true }\n"
        for body, want in (("panic(\"todo\")", FAULT), ("return 5, 3, false", ("ok", ""))):
            exe = self.build("driver.go", enc + "func p03Decode(lo, hi int64, raw []byte) (int64, int, bool) { " + body + " }\n")
            self.assertEqual(direct([exe], P03, P03_OK)[0], want, body)


P06 = {"v": 1, "slot": "p06-strings-bytes", "op": "decode", "params": {"layout": "bytes", "max": "4"},
       "input": {"bytes": "00"}}
P06_OK = {"ok": True, "value": {"bytes": "", "bits": 8}}


class Modes:
    """One build per driver: the planted slot reads SOLVER_MODE (raise, shape or good) per run."""

    def run_modes(self, slot, request, expected, argv, wants, direct_launch=False):
        for mode, want in wants:
            env = dict(os.environ, SOLVER_MODE=mode)
            if direct_launch:
                got = direct(argv, request, expected, env=env)[0]
            else:
                got = bridged(slot, request, argv, expected, env=env)[0]
            self.assertEqual(got, want, (argv, mode))


class Java2(Scratch, Modes, unittest.TestCase):
    tool = "javac"
    MODE = 'String m = System.getenv("SOLVER_MODE");'

    def build(self, driver, slot_class, slot_body):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        shutil.copyfile(ROOT / "java2" / driver, work / "Driver.java")
        (work / "Slot.java").write_text("package schema;\n\nfinal class " + slot_class + " {\n" + slot_body + "\n}\n")
        (work / "classes").mkdir()
        subprocess.run(["javac", "--release", "21", "-encoding", "UTF-8", "-d", "classes", "Driver.java", "Slot.java"],
                       check=True, capture_output=True, cwd=work)
        return ["java", "-cp", str(work / "classes"), "schema.Driver"]

    def test_p06_throw_wrong_shape_and_good(self):
        argv = self.build("driver_p06.java", "P06",
                          "static int encode(boolean s, int m, byte[] d, byte[] o, int[] n, int[] b) { return 1; }\n"
                          "static int decode(boolean s, int max, byte[] d, byte[][] p, int[] b) { " + self.MODE +
                          " if (m.equals(\"raise\")) throw new UnsupportedOperationException(\"todo\");"
                          " if (m.equals(\"shape\")) return 99; p[0] = new byte[0]; b[0] = 8; return 0; }")
        self.run_modes("p06-strings-bytes", P06, P06_OK, argv, (("raise", FAULT), ("shape", SHAPE), ("good", ("ok", ""))))

    def test_token_driver_throw_wrong_shape_and_good(self):
        argv = self.build("driver_p01.java", "P01", "static String run(String[] a) { " + self.MODE +
                          " if (m.equals(\"raise\")) throw new IllegalStateException(); if (m.equals(\"shape\")) return null;"
                          " return \"ok 8 5 1\"; }")
        self.run_modes("p01-const-enum-flags", P01, P01_OK, argv, (("raise", FAULT), ("shape", SHAPE), ("good", ("ok", ""))))

    def test_p03_direct_driver_throw(self):
        argv = self.build("Driver.java", "P03",
                          "static int encode(long l, long h, long v, byte[] o, int[] n, int[] b) { return 1; }\n"
                          "static int decode(long l, long h, byte[] d, long[] v, int[] b) { " + self.MODE +
                          " if (m.equals(\"raise\")) throw new ArithmeticException(); v[0] = 5; b[0] = 3; return 0; }")
        self.run_modes("p03-ranged-int", P03, P03_OK, argv, (("raise", FAULT), ("good", ("ok", ""))), direct_launch=True)

    def test_a_driver_that_cannot_start_still_holds(self):
        got = bridged("p06-strings-bytes", P06, ["java", "-cp", str(self.dir / "absent"), "schema.Driver"], P06_OK)[0]
        self.assertEqual(got[0], "hold")


class Csharp2(Scratch, Modes, unittest.TestCase):
    tool = "dotnet"
    MODE = 'string m = System.Environment.GetEnvironmentVariable("SOLVER_MODE");'

    def build(self, driver, slot_class, slot_body):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        shutil.copyfile(ROOT / "csharp2" / driver, work / "driver.cs")
        for name in ("NuGet.Config", "global.json", "driver.csproj"):
            shutil.copyfile(ROOT / "csharp2" / name, work / name)
        (work / "slot_p03-ranged-int.cs").write_text(
            "namespace Schema\n{\n    public static class " + slot_class + "\n    {\n" + slot_body + "\n    }\n}\n")
        home = self.dir / "home"
        env = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_SKIP_FIRST_TIME_EXPERIENCE="1", DOTNET_NOLOGO="1",
                   DOTNET_CLI_HOME=str(home), NUGET_PACKAGES=str(home / "packages"), HOME=str(home))
        subprocess.run(["dotnet", "build", "driver.csproj", "-c", "Release", "--nologo", "-o", "out",
                        "-p:ImportDirectoryBuildProps=false", "-p:ImportDirectoryBuildTargets=false"],
                       check=True, capture_output=True, cwd=work, env=env)
        return ["dotnet", str(work / "out/driver.dll")]

    def test_p06_throw_wrong_shape_and_good(self):
        argv = self.build("driver_p06.cs", "P06StringsBytes",
                          "public static int Encode(bool s, int m, byte[] d, byte[] o, int[] n, int[] b) { return 1; }\n"
                          "public static int Decode(bool s, int max, byte[] d, byte[][] p, int[] b) { " + self.MODE +
                          " if (m == \"raise\") throw new System.NotImplementedException();"
                          " if (m == \"shape\") return 99; p[0] = new byte[0]; b[0] = 8; return 0; }")
        self.run_modes("p06-strings-bytes", P06, P06_OK, argv, (("raise", FAULT), ("shape", SHAPE), ("good", ("ok", ""))))

    def test_token_driver_throw_wrong_shape_and_good(self):
        argv = self.build("driver_p01.cs", "P01ConstEnumFlags", "public static string Run(string[] a) { " + self.MODE +
                          " if (m == \"raise\") throw new System.NotImplementedException(); if (m == \"shape\") return null;"
                          " return \"ok 8 5 1\"; }")
        self.run_modes("p01-const-enum-flags", P01, P01_OK, argv, (("raise", FAULT), ("shape", SHAPE), ("good", ("ok", ""))))

    def test_p03_direct_driver_throw(self):
        argv = self.build("driver.cs", "P03RangedInt",
                          "public static int Encode(long l, long h, long v, byte[] o, int[] n, int[] b) { return 1; }\n"
                          "public static int Decode(long l, long h, byte[] d, long[] v, int[] b) { " + self.MODE +
                          " if (m == \"raise\") throw new System.NotImplementedException(); v[0] = 5; b[0] = 3; return 0; }")
        self.run_modes("p03-ranged-int", P03, P03_OK, argv, (("raise", FAULT), ("good", ("ok", ""))), direct_launch=True)

    def test_a_driver_that_cannot_start_still_holds(self):
        # (a missing dll is not used: the dotnet host prints its own error on stdout)
        got = bridged("p06-strings-bytes", P06, [str(self.dir / "absent")], P06_OK)[0]
        self.assertEqual(got[0], "hold")


if __name__ == "__main__":
    unittest.main()
