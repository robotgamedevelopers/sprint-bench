"""A nonzero exit with empty stderr quotes the program's stdout tail (Lobster's VM errors go to
stdout); the outcome is unchanged. No network, no toolchain beyond Python."""
import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("corpus_check", Path(__file__).parent / "corpus" / "check.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def run(program):
    with tempfile.TemporaryDirectory() as root:
        (Path(root) / "main.py").write_text(program)
        card = {"interface": {"kind": "stdio", "compare": "tokens", "limits": {"time_ms": 2000}},
                "run": [sys.executable, "main.py"], "time_factor": 1.0,
                "cases": [{"id": "h001", "stdin": "0\n", "expected": {"stdout": "999\n"}}]}
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check.run_stdio(card, root, None, 1.0)
        return code, out.getvalue()


class CrashDetail(unittest.TestCase):
    def test_stdout_tail_quoted_when_stderr_is_empty(self):
        code, out = run('import sys\nprint("999")\n'
                        'print("VM error (main.lobster): index 1500 out of range 1000")\nsys.exit(1)\n')
        line = next(l for l in out.splitlines() if l.startswith("FAIL h001"))
        self.assertTrue(line.startswith("FAIL h001: exited with status 1: ''; stdout tail "), line)
        self.assertIn("index 1500 out of range 1000", line)
        self.assertIn("RESULT fail 0/1", out)
        self.assertEqual(code, 1)

    def test_stdout_tail_is_bounded(self):
        _, out = run('import sys\nprint("x" * 5000 + "TAIL")\nsys.exit(3)\n')
        line = next(l for l in out.splitlines() if l.startswith("FAIL h001"))
        self.assertIn("TAIL", line)
        self.assertLess(len(line), 600)

    def test_stderr_detail_unchanged_when_present(self):
        _, out = run('import sys\nprint("stdout text")\nsys.stderr.write("boom")\nsys.exit(2)\n')
        line = next(l for l in out.splitlines() if l.startswith("FAIL h001"))
        self.assertEqual(line, "FAIL h001: exited with status 2: 'boom'")


if __name__ == "__main__":
    unittest.main()
