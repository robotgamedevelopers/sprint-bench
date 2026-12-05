"""goose2 and lobster2 drivers: a solver result of a shape its contract never allows is a named mismatch.

Neither language lets the driver recover a runtime abort inside the solver (Goose: "Aborts
(message + exit; not catchable)"; Lobster: runtime errors end the program), so those stay
holds; what the trusted driver can observe after the call (an unknown status code, a value
count or length that disagrees, a reported failure) is a completed observation. Each test
runs the real driver over a planted slot through the real line bridge and compare_cases.
No real time or network.
"""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from test_solver_faults import FAULT, SHAPE, ROOT, bridged

P02 = {"v": 1, "slot": "p02-int-bits", "op": "decode",
       "params": {"schema": {"type": "Probe", "fields": [{"name": "a", "kind": "bits", "width": 3},
                                                           {"name": "b", "kind": "bits", "width": 5}]}},
       "input": {"bytes": "8d"}}
P02_OK = {"ok": True, "value": {"a": "5", "b": "17"}}
T01 = {"v": 1, "slot": "t01-table-scalars", "op": "decode", "params": {"unit": "t01pilot", "root": "Pilot"},
       "input": {"bytes": "00"}}
T01_OK = {"ok": True, "value": {"alpha": 1, "beta": 2, "gamma": "3", "delta": 4}}


def goose_env(home):
    goose = Path(shutil.which("goose")).resolve()
    return dict(os.environ, GOOSE_STDLIB=str(goose.parent / "stdlib"), HOME=str(home))


class Goose2(unittest.TestCase):
    P02_ENCODE = "fn p02_encode(widths: i64[:], values: u64[:], bytes: u8[>..]&) -> i64, i64 { return 9, 0; }\n"

    def setUp(self):
        if not shutil.which("goose"):
            self.skipTest("goose is required")
        self.dir = Path(tempfile.mkdtemp(prefix="solver-faults-"))
        self.addCleanup(shutil.rmtree, self.dir, True)

    def build(self, driver, module, slot_text, extra=()):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        shutil.copyfile(ROOT / "goose2" / driver, work / "driver.goose")
        for name in extra:
            shutil.copyfile(ROOT / "goose2" / name, work / name)
        (work / (module + ".goose")).write_text(slot_text)
        env = goose_env(self.dir)
        subprocess.run(["goose", "check", "driver.goose"], check=True, capture_output=True, cwd=work, env=env)
        return work, env

    def p02(self, decode_body):
        work, env = self.build("driver_p02.goose", "p02", self.P02_ENCODE +
                               "fn p02_decode(widths: i64[:], raw: u8[:], values: u64[>..]&) -> i64 {\n"
                               + decode_body + "\n}\n")
        return bridged("p02-int-bits", P02, ["goose", "run", "driver.goose", "--"], P02_OK, cwd=work, env=env)[0]

    def test_p02_unknown_status_and_short_result_are_named_mismatches(self):
        self.assertEqual(self.p02("    return 9;"), SHAPE)
        self.assertEqual(self.p02("    values.push(5);\n    return 0;"), SHAPE)
        self.assertEqual(self.p02("    values.push(5);\n    values.push(17);\n    return 0;"), ("ok", ""))

    def test_p02_runtime_abort_in_the_solver_still_holds(self):
        got = self.p02("    let i = raw.len + 5;\n    values.push(raw[i] as u64);\n    return 0;")
        self.assertEqual(got[0], "hold")

    def test_t01_reported_failure_and_bad_reply(self):
        for body, want in (("    return false;", FAULT), ("    reply.append(\"ok\\n\");\n    return true;", SHAPE),
                           ("    reply.append(\"ok alpha=1 beta=2 gamma=3 delta=4\");\n    return true;", ("ok", ""))):
            work, env = self.build("driver_t01.goose", "t01",
                                   "fn t01_run(tokens: u8[:][:], reply: u8[>..]&) -> bool {\n" + body + "\n}\n",
                                   ("table_transport.goose",))
            got = bridged("t01-table-scalars", T01, ["goose", "run", "driver.goose", "--"], T01_OK, cwd=work, env=env)[0]
            self.assertEqual(got, want, body)

    def test_a_driver_that_cannot_start_still_holds(self):
        self.assertEqual(bridged("p02-int-bits", P02, [str(self.dir / "absent")], P02_OK)[0][0], "hold")


class Lobster2(unittest.TestCase):
    def setUp(self):
        if not shutil.which("lobster"):
            self.skipTest("lobster is required")
        self.dir = Path(tempfile.mkdtemp(prefix="solver-faults-"))
        self.addCleanup(shutil.rmtree, self.dir, True)

    def p02(self, decode_body):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        shutil.copyfile(ROOT / "lobster2/driver_p02.lobster", work / "driver.lobster")
        (work / "slot_p02-int-bits.lobster").write_text(
            "def p02_encode(widths: [int], vals: [int]) -> int, string, int:\n    return 9, \"\", 0\n\n"
            "def p02_decode(widths: [int], raw: string) -> int, [int], int:\n" + decode_body + "\n")
        env = dict(os.environ, HOME=str(self.dir))
        subprocess.run(["lobster", "--pak", "driver.lobster"], check=True, capture_output=True, cwd=work, env=env)
        return bridged("p02-int-bits", P02, ["lobster", "driver.lobster", "--"], P02_OK, cwd=work, env=env)[0]

    def test_p02_unknown_status_and_short_result_are_named_mismatches(self):
        self.assertEqual(self.p02("    return 9, [], 0"), SHAPE)
        self.assertEqual(self.p02("    return 0, [5], 8"), SHAPE)
        self.assertEqual(self.p02("    return 0, [5, 17], 8"), ("ok", ""))

    def test_a_driver_that_cannot_start_still_holds(self):
        self.assertEqual(bridged("p02-int-bits", P02, [str(self.dir / "absent")], P02_OK)[0][0], "hold")


if __name__ == "__main__":
    unittest.main()
