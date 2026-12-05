"""A solver failure the trusted driver catches is a completed observation: a named mismatch.

tools/compare_cases.py SOLVER_FAULTS: a driver that called the solver and caught it throwing,
raising or panicking (where the language lets the driver recover), or returning a value of a
shape its contract never allows, replies {"ok": false, "reason": "solver_exception"} (or
"solver_wrong_shape"); behind tools/line_bridge.py it says "refuse solver_exception". That is
red "mismatch (solver_exception)". A driver or harness failure before the solver is called is
still an exit with no record: a hold.

The helpers here are shared by the per-language tests (test_solver_faults_*.py). No real time,
sockets or network: stand-in drivers are small shell scripts.
"""
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
import compare_cases as cc  # noqa: E402
sys.path.insert(0, str(ROOT))
import run_card  # noqa: E402

BRIDGE = ROOT / "tools" / "line_bridge.py"
FAULT = ("wrong", "mismatch (solver_exception)")
SHAPE = ("wrong", "mismatch (solver_wrong_shape)")

P02_DECODE = {"v": 1, "slot": "p02-int-bits", "op": "decode",
              "params": {"schema": {"type": "Probe", "fields": [{"name": "a", "kind": "bits", "width": 3},
                                                                  {"name": "b", "kind": "bits", "width": 5}]}},
              "input": {"bytes": "8d"}}
P02_EXPECTED = {"ok": True, "value": {"a": "5", "b": "17"}}


def outcome_of(status, out, err=b"", via_bridge=False, expected=None):
    """compare_cases.case_outcome over one result directory written from these values."""
    with tempfile.TemporaryDirectory() as td:
        result = Path(td)
        (result / "exit").write_text(f"{status}\n")
        (result / "truncated").write_text("false\n")
        (result / "stdout").write_bytes(out)
        (result / "stderr").write_bytes(err)
        return cc.case_outcome(result, expected if expected is not None else P02_EXPECTED, via_bridge)


def bridged(slot, request, runner, expected, cwd=None, env=None):
    """Run RUNNER (an argv) under the real line bridge for one request; the scorer's outcome."""
    done = subprocess.run([sys.executable, "-I", str(BRIDGE), slot, *runner],
                          input=json.dumps(request).encode(), capture_output=True, cwd=cwd,
                          env=env if env is not None else dict(os.environ))
    return outcome_of(done.returncode, done.stdout, done.stderr, True, expected), done


def direct(argv, request, expected, cwd=None, env=None):
    """Run a direct (p03) driver argv with the JSON request on stdin; the scorer's outcome."""
    done = subprocess.run(argv, input=(json.dumps(request) + "\n").encode(), capture_output=True,
                          cwd=cwd, env=env if env is not None else dict(os.environ))
    return outcome_of(done.returncode, done.stdout, done.stderr, False, expected), done


def script(directory, body, name="driver"):
    path = Path(directory) / name
    path.write_text("#!/bin/sh\n" + body + "\n")
    path.chmod(stat.S_IRWXU)
    return str(path)


class ScorerTest(unittest.TestCase):
    def test_a_caught_solver_fault_is_a_named_mismatch(self):
        for reason, want in (("solver_exception", FAULT), ("solver_wrong_shape", SHAPE)):
            out = json.dumps({"ok": False, "reason": reason}).encode() + b"\n"
            self.assertEqual(outcome_of(0, out), want)
            self.assertEqual(outcome_of(0, out, expected={"ok": False, "reason": "wire"}), want)

    def test_a_plain_mismatch_keeps_its_name(self):
        self.assertEqual(outcome_of(0, b'{"ok":false,"reason":"wire"}\n'), ("wrong", "mismatch"))
        self.assertEqual(outcome_of(0, b'{"ok":false,"reason":"solver_exception","x":1}\n'), ("wrong", "mismatch"))

    def test_no_ledger_may_expect_a_solver_fault(self):
        with tempfile.TemporaryDirectory() as td:
            ledger = Path(td) / "ledger.jsonl"
            rows = [{"score_ready": True, "request": dict(P02_DECODE), "expected": P02_EXPECTED},
                    {"score_ready": True, "request": dict(P02_DECODE),
                     "expected": {"ok": False, "reason": "solver_exception"}}]
            ledger.write_text("".join(json.dumps(r) + "\n" for r in rows))
            with self.assertRaises(cc.InfrastructureError):
                cc.cases("p02-int-bits", ledger)

    def test_the_direct_referee_names_the_fault(self):
        with tempfile.TemporaryDirectory() as td:
            ledger = Path(td) / "ledger.jsonl"
            rows = [{"score_ready": True, "request": dict(P02_DECODE), "expected": P02_EXPECTED},
                    {"score_ready": True, "request": dict(P02_DECODE),
                     "expected": {"ok": False, "reason": "wire"}}]
            ledger.write_text("".join(json.dumps(r) + "\n" for r in rows))
            driver = script(td, "cat >/dev/null; echo '{\"ok\":false,\"reason\":\"solver_exception\"}'")
            done = subprocess.run([sys.executable, "-I", str(ROOT / "tools/compare_cases.py"), "p02-int-bits",
                                   str(ledger), "--", driver], capture_output=True, text=True)
            self.assertEqual(done.returncode, 1)
            self.assertIn("candidate failed (mismatch (solver_exception))", done.stdout)


class RedKindTest(unittest.TestCase):
    """The red witness of a caught solver fault keeps its structured kind in the result:
    referee_red_kind mismatch (the reason stays in the witness), so it is a named mismatch for
    the counting rule, the bench summary and the receipts, never "unknown"."""

    def witness(self, reason, ids):
        with tempfile.TemporaryDirectory() as td:
            results = Path(td)
            replies = (b'{"ok":true,"value":{"a":"5","b":"17"}}\n',
                       json.dumps({"ok": False, "reason": reason}).encode() + b"\n")
            for cid, out in zip(ids, replies):
                (results / cid).mkdir()
                (results / cid / "exit").write_text("0\n")
                (results / cid / "truncated").write_text("false\n")
                (results / cid / "stdout").write_bytes(out)
                (results / cid / "stderr").write_bytes(b"")
            verdict, cause, _ = cc.suite([(P02_DECODE, P02_EXPECTED)] * 2, results, False, ids)
        self.assertEqual(verdict, "red")
        return cause

    def test_a_caught_solver_fault_is_a_named_mismatch_kind(self):
        ids = ["case-0000", "case-0128"]
        for reason in cc.SOLVER_FAULTS:
            witness = self.witness(reason, ids)
            self.assertEqual(witness, f"case-0128: mismatch ({reason})")
            self.assertEqual(run_card.red_kind(witness, ids), "mismatch", witness)
            self.assertEqual(run_card.red_kind(witness), "mismatch", witness)
            result = {"verdict": "fail", "referee": "red", "referee_red_kind": run_card.red_kind(witness, ids)}
            self.assertEqual(run_card.fail_kind(result), "mismatch")
            self.assertTrue(run_card.proof_witness(result))
        # only the two caught-fault reasons; any other parenthesis is not a structured kind
        self.assertEqual(run_card.red_kind("case-0128: mismatch (past_end)", ids), "unknown")
        self.assertEqual(run_card.red_kind("case-0128: mismatch (solver_exception) x", ids), "unknown")
        # a case outside the schedule still names nothing
        self.assertEqual(run_card.red_kind("case-0999: mismatch (solver_exception)", ids), "unknown")


class BridgeTest(unittest.TestCase):
    """The line bridge passes a caught solver fault on as one record for every slot."""

    REQUESTS = {
        "p02-int-bits": P02_DECODE,
        "p07-packet-arrays": {"v": 1, "slot": "p07-packet-arrays", "op": "decode",
                              "params": {"element": {"kind": "uint16"}, "min": "0", "max": "4"},
                              "input": {"bytes": "00"}},
        "p04-floats-compressed": {"v": 1, "slot": "p04-floats-compressed", "op": "decode",
                                  "params": {"layout": "float32", "native_reason": True},
                                  "input": {"bytes": "00000000"}},
        "t01-table-scalars": {"v": 1, "slot": "t01-table-scalars", "op": "decode",
                              "params": {"unit": "t01pilot", "root": "Pilot"}, "input": {"bytes": "00"}},
    }

    def test_every_slot_reads_the_fault_line(self):
        with tempfile.TemporaryDirectory() as td:
            for token, want in (("solver_exception", FAULT), ("solver_wrong_shape", SHAPE)):
                driver = script(td, f"echo refuse {token}")
                for slot, request in self.REQUESTS.items():
                    got, done = bridged(slot, request, [driver], {"ok": False, "reason": "wire"})
                    self.assertEqual(done.stdout, json.dumps({"ok": False, "reason": token},
                                                             separators=(",", ":")).encode() + b"\n", slot)
                    self.assertEqual(got, want, slot)

    def test_a_driver_that_cannot_start_or_exits_first_still_holds(self):
        with tempfile.TemporaryDirectory() as td:
            got, _ = bridged("p02-int-bits", P02_DECODE, [str(Path(td) / "absent")], P02_EXPECTED)
            self.assertEqual(got[0], "hold")
            got, _ = bridged("p02-int-bits", P02_DECODE, [script(td, "exit 1")], P02_EXPECTED)
            self.assertEqual(got, ("hold", "missing-output (exited 1)"))

    def test_other_refusals_are_unchanged(self):
        with tempfile.TemporaryDirectory() as td:
            got, done = bridged("p02-int-bits", P02_DECODE, [script(td, "echo refuse past_end")],
                                {"ok": False, "reason": "wire"})
            self.assertEqual(done.stdout, b'{"ok":false,"reason":"wire"}\n')
            self.assertEqual(got, ("ok", ""))
            got, _ = bridged("p07-packet-arrays", self.REQUESTS["p07-packet-arrays"],
                             [script(td, "echo refuse solver_other")], {"ok": False, "reason": "wire"})
            self.assertEqual(got, ("wrong", "invalid response"))


if __name__ == "__main__":
    unittest.main()
