"""Read each Frontier Lobster card's sample inputs and maximum-size input using its starter."""

import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
# The eight Lobster cards revised together for Frontier; some now sit in Pro extras.
SLOTS = (
    "codecontests-1129-d-isolation-lobster",
    "codecontests-1216-f-wi-fi-lobster",
    "codecontests-13-e-holes-lobster",
    "codecontests-1370-e-binary-subsequence-rotation-lobster",
    "codecontests-1508-f-optimal-encoding-lobster",
    "codecontests-21-c-stripe-2-lobster",
    "codecontests-230-c-shifts-lobster",
    "codecontests-865-d-buy-low-sell-high-lobster",
)


def max_rows(slot):
    """Legal input at the published size limits, independent of the referee's fixtures."""
    problem = slot.split("-")[1]
    if problem == "1129":
        return ["100000 1", " ".join(["100000"] * 100000)]
    if problem == "1216":
        return ["200000 200000", "10" * 100000]
    if problem == "13":
        return ["100000 100000", " ".join(["100000"] * 100000)] + ["1 100000"] * 100000
    if problem == "1370":
        return ["1000000", "01" * 500000, "10" * 500000]
    if problem == "1508":
        return ["25000 100000", " ".join(map(str, range(1, 25001)))] + ["1 25000"] * 100000
    if problem == "21":
        return ["100000", " ".join(["-10000"] * 100000)]
    if problem == "230":
        return ["100 10000"] + ["01" * 5000] * 100
    if problem == "865":
        return ["300000", " ".join(["1000000"] * 300000)]
    raise ValueError(slot)


@unittest.skipUnless(shutil.which("lobster"), "requires the Lobster SDK")
class FrontierLobsterInputTest(unittest.TestCase):
    def check_input(self, program, data, rows):
        # The first line tells the test program how many logical rows to read. The
        # two extra reads exercise EOF for both terminated and unterminated input.
        framed = str(len(rows)).encode() + b"\n" + data
        run = subprocess.run(["lobster", program.name], cwd=program.parent, input=framed,
                             capture_output=True, timeout=30)
        self.assertEqual(run.returncode, 0, run.stderr[:1000])
        self.assertTrue(run.stdout == b"\n".join([*rows, b"", b"", b""]),
                        f"input was {len(data)} bytes, output was {len(run.stdout)} bytes")

    def test_all_starters(self):
        starters = sorted(p for slot in SLOTS
                          for p in ROOT.glob(f"extra/*/corpus/lobster2/{slot}.base/main.lobster"))
        self.assertEqual(len(starters), 8)
        with tempfile.TemporaryDirectory() as tmp:
            program = Path(tmp) / "main.lobster"
            for starter in starters:
                slot = starter.parent.stem
                program.write_text(starter.read_text() + """
let rows, consumed = string_to_int(read_input_line(), 10)
assert consumed
for(rows + 2):
    let line = read_input_line()
    set_print_length(line.length + 1)
    print(line)
""")
                with self.subTest(slot=slot, input="published examples"):
                    for case in json.loads((starter.parent / "tests/check.json").read_bytes())["cases"]:
                        data = case["stdin"].encode()
                        self.check_input(program, data, data.splitlines())
                with self.subTest(slot=slot, input="size limits"):
                    rows = [r.encode() for r in max_rows(slot)]
                    self.check_input(program, b"\n".join(rows), rows)
                with self.subTest(slot=slot, input="fragment boundaries"):
                    # Numeric tokens cross the read boundary in this 1000-byte row.
                    rows = [b"", b"3" * 998, b"5" * 999, b"", b"7 " * 498 + b"1234",
                            b"8" * 1998, b"last"]
                    for newline in (b"\n", b"\r\n"):
                        for end in (b"", newline):
                            self.check_input(program, newline.join(rows) + end, rows)
                    for width in (998, 999, 1000, 1998):
                        row = b"1" * width
                        self.check_input(program, row, [row])
                    self.check_input(program, b"", [])


if __name__ == "__main__":
    unittest.main()
