"""c2 and cpp2 drivers: a solver that throws (C++) or returns a shape its contract never allows is a
named mismatch; a crash inside the solver (a signal) stays a hold.

Each test builds the real driver with a planted slot using the recipe's compiler flags and runs it
through the real line bridge (or directly, for p03) and compare_cases. No real time or network.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import sys
import unittest

from test_solver_faults import FAULT, SHAPE, ROOT, bridged, direct, outcome_of

sys.path.insert(0, str(ROOT / "tools"))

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
P02_ENC = "int p02_encode(const int *w, size_t c, const uint64_t *v, unsigned char *o, size_t cap, size_t *n, int *b) { return 9; }\n"
P02_DEC = "int p02_decode(const int *w, size_t c, const unsigned char *in, size_t n, uint64_t *v, int *b) {"
MODE = 'const char *m = getenv("SOLVER_MODE"); '
P02_BODY = (MODE + 'if (!strcmp(m, "crash")) raise(SIGSEGV); if (!strcmp(m, "shape")) return 42;'
            ' v[0] = 5; v[1] = 17; *b = 8; return 0; }\n')
HEADERS = "#include <stddef.h>\n#include <stdint.h>\n#include <stdlib.h>\n#include <string.h>\n#include <signal.h>\n"


class Native(unittest.TestCase):
    tool = ""

    def setUp(self):
        if not shutil.which(self.tool):
            self.skipTest(self.tool + " is required")
        self.dir = Path(tempfile.mkdtemp(prefix="solver-faults-"))
        self.addCleanup(shutil.rmtree, self.dir, True)

    def modes(self, slot, request, expected, argv, wants, direct_launch=False):
        for mode, want in wants:
            env = dict(os.environ, SOLVER_MODE=mode)
            got = (direct(argv, request, expected, env=env) if direct_launch
                   else bridged(slot, request, argv, expected, env=env))[0]
            if want == "hold":
                self.assertEqual(got[0], "hold", mode)
            else:
                self.assertEqual(got, want, mode)


class C2(Native):
    tool = "cc"

    def compile(self, files, flags=()):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        for name, text in files.items():
            (work / name).write_text(text)
        srcs = [n for n in files if n.endswith(".c")]
        subprocess.run(["cc", "-std=c11", "-O1", "-Wall", "-Werror", *flags, "-o", "driver", *srcs],
                       check=True, capture_output=True, cwd=work)
        return [str(work / "driver")]

    def test_p02_wrong_status_is_a_named_mismatch_and_a_crash_holds(self):
        argv = self.compile({"driver.c": (ROOT / "c2/driver_p02.c").read_text(),
                             "slot_p02-int-bits.h": "",
                             "slot.c": HEADERS + P02_ENC + P02_DEC + P02_BODY})
        self.modes("p02-int-bits", P02, P02_OK, argv, (("shape", SHAPE), ("good", ("ok", "")), ("crash", "hold")))

    def test_token_driver_empty_or_unprintable_reply(self):
        slot = (HEADERS + "const char *my_run(int n, const char **t, size_t *len) {" + MODE +
                'if (!strcmp(m, "shape")) { *len = 2; return "a\\n"; } if (!strcmp(m, "none")) return 0;'
                ' *len = 8; return "ok 8 5 1"; }\n')
        argv = self.compile({"driver.c": (ROOT / "c2/driver_tokens.c").read_text(), "slot.h":
                             "#include <stddef.h>\nconst char *my_run(int n, const char **t, size_t *len);\n",
                             "slot.c": slot}, ["-DSLOT_HEADER=\"slot.h\"", "-DSLOT_RUN=my_run"])
        self.modes("p01-const-enum-flags", P01, P01_OK, argv,
                   (("shape", SHAPE), ("none", SHAPE), ("good", ("ok", ""))))

    def test_a_driver_that_cannot_start_still_holds(self):
        self.assertEqual(bridged("p02-int-bits", P02, [str(self.dir / "absent")], P02_OK)[0][0], "hold")


class Cpp2(Native):
    tool = "c++"

    def compile(self, files, flags=()):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        for name, text in files.items():
            (work / name).write_text(text)
        srcs = [n for n in files if n.endswith(".cpp")]
        subprocess.run(["c++", "-std=c++20", "-O1", "-Wall", "-Werror", *flags, "-o", "driver", *srcs],
                       check=True, capture_output=True, cwd=work)
        return [str(work / "driver")]

    THROW = 'if (!strcmp(m, "raise")) throw std::runtime_error("put_bits: not implemented"); '

    def test_p02_throw_wrong_status_and_good(self):
        body = P02_BODY.replace(MODE, MODE + self.THROW)
        argv = self.compile({"driver.cpp": (ROOT / "cpp2/driver_p02.cpp").read_text(),
                             "slot.hpp": "#include <cstddef>\n#include <cstdint>\n",
                             "slot.cpp": HEADERS + "#include <stdexcept>\nextern \"C\" " + P02_ENC +
                             "extern \"C\" " + P02_DEC + body},
                            ["-include", "slot.hpp"])
        self.modes("p02-int-bits", P02, P02_OK, argv,
                   (("raise", FAULT), ("shape", SHAPE), ("good", ("ok", "")), ("crash", "hold")))

    def test_token_driver_throw(self):
        slot = (HEADERS + "#include <stdexcept>\nconst char *my_run(int n, const char **t, size_t *len) {" + MODE +
                self.THROW + ' *len = 8; return "ok 8 5 1"; }\n')
        argv = self.compile({"driver.cpp": (ROOT / "c2/driver_tokens.c").read_text(), "slot.hpp":
                             "#include <cstddef>\nconst char *my_run(int n, const char **t, size_t *len);\n",
                             "slot.cpp": slot}, ["-DSLOT_HEADER=\"slot.hpp\"", "-DSLOT_RUN=my_run"])
        self.modes("p01-const-enum-flags", P01, P01_OK, argv, (("raise", FAULT), ("good", ("ok", ""))))

    def test_p03_direct_driver_throw(self):
        hpp = ("#include <cstddef>\n#include <cstdint>\nextern \"C\" {\n"
               "int p03_decode(int64_t lo, int64_t hi, const unsigned char *in, size_t n, int64_t *value, int *bits);\n"
               "int p03_encode(int64_t lo, int64_t hi, int64_t value, unsigned char *out, size_t cap, size_t *nout, int *bits);\n}\n")
        slot = (HEADERS + "#include <stdexcept>\n#include \"slot.hpp\"\n"
                "int p03_encode(int64_t lo, int64_t hi, int64_t v, unsigned char *o, size_t c, size_t *n, int *b) { return 1; }\n"
                "int p03_decode(int64_t lo, int64_t hi, const unsigned char *in, size_t n, int64_t *v, int *b) {" + MODE +
                self.THROW + " *v = 5; *b = 3; return 0; }\n")
        argv = self.compile({"driver.cpp": (ROOT / "c2/driver.c").read_text(), "slot.hpp": hpp, "slot.cpp": slot},
                            ["-DP03_HEADER_INCLUDED", "-include", "slot.hpp"])
        self.modes("p03-ranged-int", P03, P03_OK, argv, (("raise", FAULT), ("good", ("ok", ""))), direct_launch=True)


ZIG_C = 'extern "c" fn getenv([*:0]const u8) ?[*:0]const u8;\nextern "c" fn puts([*:0]const u8) c_int;\n'
ZIG_MODE = 'fn mode() u8 { const m = getenv("SOLVER_MODE") orelse return 0; return m[0]; }\n'


class Zig(Native):
    tool = "zig"

    def build(self, main_source, slot_name, slot_text):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        (work / "main.zig").write_text(main_source)
        (work / slot_name).write_text(slot_text)
        subprocess.run(["zig", "build-exe", "main.zig", "-lc", "-O", "ReleaseSafe", "--cache-dir", str(work / "cache"),
                        "--global-cache-dir", str(self.dir / "zig-global"), "-femit-bin=" + str(work / "driver")],
                       check=True, capture_output=True, cwd=work)
        return [str(work / "driver")]

    def test_generated_main_names_an_error_the_slot_returns(self):
        import trial_native
        build, _ = trial_native.recipe("zig", "t01-table-scalars", ROOT)
        slot = (ZIG_C + ZIG_MODE + "pub fn run() !void {\n    if (mode() == 'r') return error.Unimplemented;\n"
                "    _ = puts(\"{\\\"ok\\\":true,\\\"value\\\":{}}\");\n}\n")
        argv = self.build(build[5], "slot_t01-table-scalars.zig", slot)
        request = {"v": 1, "slot": "t01-table-scalars", "op": "decode", "params": {}, "input": {}}
        self.modes("t01-table-scalars", request, {"ok": True, "value": {}}, argv,
                   (("r", FAULT), ("g", ("ok", ""))), direct_launch=True)

    def test_p03_encode_length_past_the_buffer_is_a_named_mismatch(self):
        slot = (ZIG_C + ZIG_MODE +
                "pub fn decode(min: i128, max: i128, raw: []const u8) !struct { integer: i128, bits: u32 } {\n"
                "    _ = min; _ = max; _ = raw; return .{ .integer = 5, .bits = 3 };\n}\n"
                "pub fn encode(min: i128, max: i128, val: i128, out: []u8) !struct { len: usize, bits: u32 } {\n"
                "    _ = min; _ = max; _ = val; out[0] = 5;\n"
                "    return .{ .len = if (mode() == 's') 99 else 1, .bits = 3 };\n}\n")
        argv = self.build((ROOT / "zig/driver.zig").read_text(), "slot_p03-ranged-int.zig", slot)
        request = dict(P03, op="encode", input={"integer": "5"})
        self.modes("p03-ranged-int", request, {"ok": True, "value": {"bytes": "05", "bits": 3}}, argv,
                   (("s", SHAPE), ("g", ("ok", ""))), direct_launch=True)


ODIN_RT = """package trial_runtime
Refusal :: enum { None, Wire, Range }
Read_Stream :: struct { data: []u8, num_bytes: int, failed: bool, bits_read: int }
Write_Stream :: struct { data: []u8, scratch: u64, scratch_bits: int, bits_written: int, word_index: int }
read_ranged :: proc(r: ^Read_Stream, lo, hi: i128) -> (i128, Refusal) { return 0, .Wire }
stream_end :: proc(r: ^Read_Stream) -> Refusal { return .None }
write_stream_init :: proc(b: []u8) -> Write_Stream { return Write_Stream{data = b} }
write_ranged :: proc(w: ^Write_Stream, lo, hi, v: i128) -> Refusal {
    if MODE == "scratch" do w.scratch = ~w.scratch
    return .Range
}
flush_writer :: proc(w: ^Write_Stream) {}
bytes_written :: proc(w: ^Write_Stream) -> int { return 0 }
decode_p03 :: proc(lo, hi: i128, raw: []u8) -> (i128, int, Refusal) {
    return 5, 3, (Refusal.Range if MODE == "status" else Refusal.None)
}
encode_p03 :: proc(lo, hi, v: i128, out: []u8) -> (int, int, Refusal) {
    out[0] = 5
    if MODE == "tail" do for i in 1..<len(out) do out[i] = 0
    return (99 if len(out) > 0 && MODE == "overlong" else 1), 3, .None
}
"""
P03_ENCODE = dict(P03, op="encode", input={"integer": "5"})
P03_ENCODE_OK = {"ok": True, "value": {"bytes": "05", "bits": 3}}
# the two-field form at the cursor: the stub refuses the lead write, as the request expects
P03_CURSOR = {"v": 1, "slot": "p03-ranged-int", "op": "encode",
              "params": {"min": "0", "max": "7", "lead_min": "0", "lead_max": "3"},
              "input": {"lead": "9", "integer": "5"}}
P03_REFUSED = {"ok": False, "reason": "range"}
WRONG = ("wrong", "mismatch")


def staged(argv, request, expected):
    """Run the p03 driver on one request as the scorer stages it (compact JSON, compare_cases.suite)."""
    done = subprocess.run(argv, input=json.dumps(request, separators=(",", ":")).encode() + b"\n",
                          capture_output=True)
    return outcome_of(done.returncode, done.stdout, done.stderr, False, expected), done


class Odin(Native):
    tool = "odin"

    def build(self, mode):
        work = Path(tempfile.mkdtemp(dir=self.dir))
        (work / "main").mkdir()
        (work / "runtime").mkdir()
        shutil.copyfile(ROOT / "odin/driver.odin", work / "main/main.odin")
        (work / "runtime/rt.odin").write_text(ODIN_RT + f'MODE :: "{mode}"\n')
        env = dict(os.environ, ODIN_CLANG_PATH="/usr/bin/clang", HOME=str(self.dir))
        subprocess.run(["odin", "build", "main", "-out:" + str(work / "driver"), "-extra-linker-flags:--ld-path=/usr/bin/ld"],
                       check=True, capture_output=True, cwd=work, env=env)
        return [str(work / "driver")]

    def test_p03_encode_length_past_the_buffer_is_a_named_mismatch(self):
        self.assertEqual(direct(self.build("overlong"), P03_ENCODE, P03_ENCODE_OK)[0], SHAPE)
        self.assertEqual(direct(self.build("good"), P03_ENCODE, P03_ENCODE_OK)[0], ("ok", ""))

    # The three solvers below passed every case through the earlier driver: each now replies with
    # a completed reply that differs from the expected one, a named mismatch, never a hold.

    def test_p03_decode_refusing_with_a_status_the_driver_did_not_print(self):
        self.assertEqual(staged(self.build("status"), P03, P03_OK)[0], WRONG)
        self.assertEqual(staged(self.build("good"), P03, P03_OK)[0], ("ok", ""))

    def test_p03_encode_changing_caller_bytes_past_its_length(self):
        outcome, done = staged(self.build("tail"), P03_ENCODE, P03_ENCODE_OK)
        self.assertEqual(outcome, WRONG)
        self.assertIn(b"changed bytes after output", done.stdout)
        capped = dict(P03_ENCODE, params=dict(P03["params"], cap="1"))
        self.assertEqual(staged(self.build("tail"), capped, P03_ENCODE_OK)[0], ("ok", ""))

    def test_p03_refused_write_changing_the_pending_scratch_word(self):
        outcome, done = staged(self.build("scratch"), P03_CURSOR, P03_REFUSED)
        self.assertEqual(outcome, WRONG)
        self.assertIn(b"a refused write wrote bits", done.stdout)
        self.assertEqual(staged(self.build("good"), P03_CURSOR, P03_REFUSED)[0], ("ok", ""))


del Native

if __name__ == "__main__":
    unittest.main()
