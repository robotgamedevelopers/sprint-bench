"""go2 p07: the rendered template helpers are called by their own driver, and only that card's
template requests reach it.

The driver (go2/driver_p07_template.go) is built against a small stand-in of the shared runtime
written here, with the same BitWriter/BitReader semantics (LSB-first, a 64-bit scratch word
flushed to the caller's buffer), so the refusal checks are exercised without a schema checkout.
No network, no clock: the Go build runs with module downloads off.
"""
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
import line_bridge  # noqa: E402
import trial_other  # noqa: E402

SLOT = "p07-packet-arrays"
TEMPLATE = (ROOT / "go2" / "driver_p07_template.go").read_text(encoding="utf-8")


def assets(build):
    return dict(zip(build[4::2], build[5::2]))


class Routing(unittest.TestCase):
    def test_the_card_builds_the_template_driver_beside_the_token_driver(self):
        build, launch = trial_other.recipe("go2", SLOT, ROOT)
        files = assets(build)
        self.assertEqual(files["trial_template.go"], TEMPLATE)
        self.assertEqual(files["driver.go"], (ROOT / "go2" / "driver_tokens.go").read_text(encoding="utf-8"))
        self.assertIn("go build -o driver_template ./template", build[2])
        self.assertIn("go build -o driver driver.go", build[2])

    def test_no_other_card_carries_the_template_driver(self):
        for lang in sorted(set(trial_other._RECIPES) | {"gdscript"}):
            for slot in sorted(trial_other.BRIDGED | {trial_other.P03}):
                if (lang, slot) == ("go2", SLOT):
                    continue
                try:
                    build, launch = trial_other.recipe(lang, slot, ROOT)
                except ValueError:
                    continue
                self.assertNotIn(TEMPLATE, build, (lang, slot))
                # Only a go2 slot with its own template driver builds a driver_template (the generic route).
                own = lang == "go2" and trial_other.go2_template_driver(ROOT, slot) is not None
                if not own:
                    self.assertNotIn("driver_template", build[2], (lang, slot))
                    self.assertNotIn("driver_template", " ".join(launch), (lang, slot))

    def test_rows_without_the_template_surface_keep_five_tokens(self):
        # Every public ledger row of the slot is translated as before: five tokens, no "template".
        for path in sorted((ROOT / "cases").rglob(SLOT + ".jsonl")):
            for line in path.read_text(encoding="utf-8").splitlines():
                row = json.loads(line)
                tokens = line_bridge.p07_tokens(row["request"])
                self.assertEqual(len(tokens), 5, (path, row["case"]))
        row = {"op": "encode", "params": {"element": {"kind": "uint16"}, "count": "3", "surface": "template"},
               "input": {"values": ["1", "2", "3"]}}
        self.assertEqual(line_bridge.p07_tokens(row), ["encode", "fixed", "3", "3", "1,2,3", "template"])

    def test_the_runner_sends_only_six_token_requests_to_the_template_driver(self):
        build, launch = trial_other.recipe("go2", SLOT, ROOT)
        runner = launch[-1]
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("driver", "driver_template"):
                path = Path(tmp) / name
                path.write_text(f"#!/bin/sh\necho {name} $#\n", encoding="utf-8")
                path.chmod(0o755)
            for args, want in ((["decode", "fixed", "1", "1", "ffff"], "driver 5"),
                               (["decode", "fixed", "1", "1", "ffff", "template"], "driver_template 6")):
                done = subprocess.run(["/bin/sh", "-c", runner + ' "$@"', "p07", *args], cwd=tmp,
                                      capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
                self.assertEqual(done.stdout.strip(), want)


# A stand-in for the rendered shared runtime: the names and semantics the driver relies on.
RUNTIME = r'''package main

import "encoding/binary"

type Refused struct{ Reason string }

func (e *Refused) Error() string { return "refused: " + e.Reason }

type InvalidValue struct{ Reason string }

func (e *InvalidValue) Error() string { return "invalid value: " + e.Reason }

type BitWriter struct {
	data        []byte
	scratch     uint64
	scratchBits int
	bitsWritten int64
	wordIndex   int64
}

func NewBitWriter(buf []byte) *BitWriter    { return &BitWriter{data: buf} }
func (w *BitWriter) BitsWritten() int64     { return w.bitsWritten }
func (w *BitWriter) PutValue(v uint64, n int) {
	if n <= 32 {
		w.PutBits(v, n)
		return
	}
	w.PutBits(v, 32)
	w.PutBits(v>>32, n-32)
}
func (w *BitWriter) PutBits(value uint64, n int) {
	if n < 1 || n > 32 {
		panic("width")
	}
	v := value & ((uint64(1) << n) - 1)
	w.scratch |= v << w.scratchBits
	if nb := w.scratchBits + n; nb >= 64 {
		binary.LittleEndian.PutUint64(w.data[8*w.wordIndex:], w.scratch)
		w.wordIndex++
		w.scratch = v >> (64 - w.scratchBits)
		w.scratchBits = nb - 64
	} else {
		w.scratchBits = nb
	}
	w.bitsWritten += int64(n)
}
func (w *BitWriter) Finish() []byte {
	if w.scratchBits != 0 {
		binary.LittleEndian.PutUint64(w.data[8*w.wordIndex:], w.scratch)
		w.wordIndex++
		w.scratch, w.scratchBits = 0, 0
	}
	return w.data[:(w.bitsWritten+7)/8]
}

type BitReader struct {
	data     []byte
	bitsRead int64
	failed   bool
}

func NewBitReader(buf []byte) *BitReader { return &BitReader{data: buf} }
func (r *BitReader) BitsRead() int64     { return r.bitsRead }
func (r *BitReader) GetBits(n int) (uint32, bool) {
	v, ok := r.GetValue(n)
	return uint32(v), ok
}
func (r *BitReader) GetValue(n int) (uint64, bool) {
	if r.failed || r.bitsRead+int64(n) > 8*int64(len(r.data)) {
		r.failed = true
		return 0, false
	}
	var v uint64
	for i := 0; i < n; i++ {
		p := r.bitsRead + int64(i)
		v |= uint64(r.data[p/8]>>(p%8)&1) << i
	}
	r.bitsRead += int64(n)
	return v, true
}
func (r *BitReader) Finish() bool {
	rem := 8*int64(len(r.data)) - r.bitsRead
	if r.failed || rem >= 8 {
		return false
	}
	return rem == 0 || r.data[r.bitsRead/8]>>(r.bitsRead%8) == 0
}
'''

READS = r'''
func p07ReadFixedU16(r *BitReader, n int) ([]uint64, error) {
	out := []uint64{}
	for i := 0; i < n; i++ {
		v, ok := r.GetValue(16)
		if !ok {
			return nil, &Refused{Reason: "past_end"}
		}
		out = append(out, v)
	}
	return out, nil
}

func p07ReadCountedU16(r *BitReader, min, max int) ([]uint64, error) { return nil, &Refused{Reason: "past_end"} }
'''

COUNTED_STUB = r'''
func p07WriteCountedU16(w *BitWriter, min, max int, values []uint64) error { return &InvalidValue{} }
'''

# Three fixed-array write helpers: the first checks before writing; the second writes as it
# validates; the third writes as it validates and then restores the writer's fields, which
# leaves the cursor and Finish() clean but the flushed words in the caller's buffer.
WRITES = {
    "checks-first": r'''
func p07WriteFixedU16(w *BitWriter, n int, values []uint64) error {
	if len(values) != n {
		return &InvalidValue{Reason: "invalid_value"}
	}
	for _, v := range values {
		if v > 0xffff {
			return &InvalidValue{Reason: "invalid_value"}
		}
	}
	for _, v := range values {
		w.PutValue(v, 16)
	}
	return nil
}
''',
    "writes-then-refuses": r'''
func p07WriteFixedU16(w *BitWriter, n int, values []uint64) error {
	if len(values) != n {
		return &InvalidValue{Reason: "invalid_value"}
	}
	for _, v := range values {
		if v > 0xffff {
			return &InvalidValue{Reason: "invalid_value"}
		}
		w.PutValue(v, 16)
	}
	return nil
}
''',
    "writes-then-rewinds": r'''
func p07WriteFixedU16(w *BitWriter, n int, values []uint64) error {
	if len(values) != n {
		return &InvalidValue{Reason: "invalid_value"}
	}
	saved := *w
	for _, v := range values {
		if v > 0xffff {
			*w = saved
			return &InvalidValue{Reason: "invalid_value"}
		}
		w.PutValue(v, 16)
	}
	return nil
}
''',
}
for _name in list(WRITES):
    WRITES[_name] += COUNTED_STUB

# Helpers that panic: the driver replies solver_exception once a helper has been called.
WRITES["panics"] = r'''
func p07WriteFixedU16(w *BitWriter, n int, values []uint64) error { panic("helper") }

func p07WriteCountedU16(w *BitWriter, min, max int, values []uint64) error { panic("helper") }
'''
PANIC_READS = r'''
func p07ReadFixedU16(r *BitReader, n int) ([]uint64, error) { panic("helper") }

func p07ReadCountedU16(r *BitReader, min, max int) ([]uint64, error) { panic("helper") }
'''

# A counted-array write helper that validates each element as it writes it and restores the
# writer's fields on refusal (the fixed helper checks first). Its count code and the valid
# elements ahead of the bad one reach the caller's buffer once they fill a 64-bit word.
WRITES["counted-rewinds"] = WRITES["checks-first"].replace(COUNTED_STUB, "") + r'''
func p07WriteCountedU16(w *BitWriter, min, max int, values []uint64) error {
	if len(values) < min || len(values) > max {
		return &InvalidValue{Reason: "invalid_value"}
	}
	saved := *w
	if n := bits.Len64(uint64(max - min)); n > 0 {
		w.PutValue(uint64(len(values)-min), n)
	}
	for _, v := range values {
		if v > 0xffff {
			*w = saved
			return &InvalidValue{Reason: "invalid_value"}
		}
		w.PutValue(v, 16)
	}
	return nil
}
'''


@unittest.skipUnless(shutil.which("go"), "go is not installed")
class RefusedWrites(unittest.TestCase):
    built = {}

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        env = {**os.environ, "CGO_ENABLED": "0", "GOPROXY": "off", "GOFLAGS": "-mod=mod", "GOTOOLCHAIN": "local",
               "GOCACHE": os.environ.get("GOCACHE") or str(Path(cls.tmp.name) / "cache")}
        for name, writes in WRITES.items():
            pkg = Path(cls.tmp.name) / name
            pkg.mkdir()
            (pkg / "go.mod").write_text("module trial\n\ngo 1.22\n", encoding="utf-8")
            (pkg / "foundation.go").write_text(RUNTIME, encoding="utf-8")
            (pkg / "slot_template.go").write_text("package main\n\nimport \"math/bits\"\n\nvar _ = bits.Len64\n"
                                                 + (PANIC_READS if name == "panics" else READS) + writes,
                                                 encoding="utf-8")
            (pkg / "driver.go").write_text(TEMPLATE, encoding="utf-8")
            subprocess.run(["go", "build", "-o", "driver_template", "."], cwd=pkg, env=env, check=True,
                           capture_output=True)
            cls.built[name] = pkg / "driver_template"

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def reply(self, helper, *tokens):
        done = subprocess.run([str(self.built[helper]), *tokens, "template"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def test_a_helper_that_checks_first_is_answered_as_given(self):
        self.assertEqual(self.reply("checks-first", "encode", "fixed", "3", "3", "1,2,65536"), "refuse invalid_value")
        self.assertEqual(self.reply("checks-first", "encode", "fixed", "2", "2", "1,65535"), "ok 32 0100ffff")

    def test_a_helper_that_writes_before_refusing_is_red(self):
        self.assertEqual(self.reply("writes-then-refuses", "encode", "fixed", "3", "3", "1,2,65536"),
                         "refuse writer_modified_on_refusal")

    def test_a_helper_that_rewinds_after_writing_is_red(self):
        # Four elements (64 bits) reach the caller's buffer before the fifth is refused.
        self.assertEqual(self.reply("writes-then-rewinds", "encode", "fixed", "5", "5", "1,2,3,4,65536"),
                         "refuse writer_modified_on_refusal")
        # With nothing flushed, restoring every field is indistinguishable from not writing.
        self.assertEqual(self.reply("writes-then-rewinds", "encode", "fixed", "3", "3", "1,2,65536"),
                         "refuse invalid_value")

    def test_a_counted_helper_that_rewinds_after_a_stored_word_is_red(self):
        # [0..8]: a 4-bit count code and four elements (68 bits) store a word before the fifth is refused.
        self.assertEqual(self.reply("counted-rewinds", "encode", "counted", "0", "8", "1,2,3,4,65536"),
                         "refuse writer_modified_on_refusal")
        # [5..5]: no count bits; four elements fill the word exactly.
        self.assertEqual(self.reply("counted-rewinds", "encode", "counted", "5", "5", "1,2,3,4,65536"),
                         "refuse writer_modified_on_refusal")
        # Two elements stay in the scratch word: restoring every field is indistinguishable.
        self.assertEqual(self.reply("counted-rewinds", "encode", "counted", "0", "8", "1,2,65536"),
                         "refuse invalid_value")
        self.assertEqual(self.reply("counted-rewinds", "encode", "counted", "0", "8", "1,2,3,4,65535"),
                         "ok 84 1500200030004000f0ff0f")

    def test_a_helper_that_panics_is_a_solver_exception(self):
        self.assertEqual(self.reply("panics", "encode", "fixed", "2", "2", "1,2"), "refuse solver_exception")
        self.assertEqual(self.reply("panics", "decode", "counted", "0", "3", "00"), "refuse solver_exception")


class TemplateNames(unittest.TestCase):
    def test_a_template_that_does_not_build_is_a_named_refusal(self):
        for op, data in (("encode", {"values": ["1"]}), ("decode", {"bytes": "0100"})):
            req = {"v": 1, "slot": SLOT, "op": op, "input": data,
                   "params": {"element": {"kind": "uint16"}, "count": "1", "surface": "template"}}
            self.assertEqual(line_bridge.answer(SLOT, req, "refuse template_build_failed"),
                             {"ok": False, "reason": "template_build_failed"})


if __name__ == "__main__":
    unittest.main()
