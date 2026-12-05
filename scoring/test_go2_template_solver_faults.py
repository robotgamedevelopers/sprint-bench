"""go2 template drivers: a template helper that panics is a named mismatch, not a hold.

Each test builds the real trusted scoring/go2/driver_<tag>_template.go the way the template
recipe does (package main, one directory), beside a small stand-in for the shared runtime and a
planted slot whose helpers read SOLVER_MODE per run: "panic" panics inside the helper, "good"
answers. The reply goes through the real line bridge (or straight to the driver, for p03) and
compare_cases. A driver that fails before it calls a helper still holds. No real time, sockets
or network.
"""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from test_solver_faults import FAULT, ROOT, bridged, direct
import line_bridge as lb  # noqa: E402  (test_solver_faults puts tools/ on the path)

# A stand-in for the BASE shared runtime (internal/codegen/go2/runtime.go.tmpl): the same
# names and signatures the template drivers use, with plain bit cursors.
RUNTIME = """package main

type Refused struct{ Reason string }

func (e *Refused) Error() string { return "refused: " + e.Reason }

type InvalidValue struct{ Reason string }

func (e *InvalidValue) Error() string { return "invalid value: " + e.Reason }

type BitWriter struct {
	data        []byte
	bitsWritten int64
}

func NewBitWriter(buf []byte) *BitWriter { return &BitWriter{data: buf} }

func (w *BitWriter) BitsWritten() int64 { return w.bitsWritten }

func (w *BitWriter) PutBits(value uint64, n int) {
	for i := 0; i < n; i++ {
		if value>>uint(i)&1 == 1 {
			w.data[w.bitsWritten/8] |= 1 << uint(w.bitsWritten%8)
		}
		w.bitsWritten++
	}
}

func (w *BitWriter) PutValue(value uint64, n int) { w.PutBits(value, n) }

func (w *BitWriter) Finish() []byte { return w.data[:(w.bitsWritten+7)/8] }

type BitReader struct {
	data     []byte
	bitsRead int64
}

func NewBitReader(buf []byte) *BitReader { return &BitReader{data: buf} }

func (r *BitReader) BitsRead() int64 { return r.bitsRead }

func (r *BitReader) GetValue(n int) (uint64, bool) {
	var v uint64
	for i := 0; i < n; i++ {
		if r.bitsRead >= int64(len(r.data))*8 {
			return 0, false
		}
		v |= uint64(r.data[r.bitsRead/8]>>uint(r.bitsRead%8)&1) << uint(i)
		r.bitsRead++
	}
	return v, true
}

func (r *BitReader) GetBits(n int) (uint32, bool) {
	v, ok := r.GetValue(n)
	return uint32(v), ok
}

func (r *BitReader) Finish() bool { return (r.bitsRead+7)/8 == int64(len(r.data)) }

func IsFiniteFloat32(bits uint32) bool { return bits&0x7f800000 != 0x7f800000 }
"""

MODE = 'mode := os.Getenv("SOLVER_MODE"); if mode == "panic" { panic("planted template helper") }; _ = mode\n'


class TemplateDriver:
    """Builds one trusted template driver with the stand-in runtime and a planted slot."""

    def setUp(self):
        if not shutil.which("go"):
            self.skipTest("go is required")
        self.dir = Path(tempfile.mkdtemp(prefix="go2-template-faults-"))
        self.addCleanup(shutil.rmtree, self.dir, True)

    def build(self, tag, slot_text, imports=("os",)):
        work = self.dir / "template"
        work.mkdir()
        shutil.copyfile(ROOT / "go2" / f"driver_{tag}_template.go", work / "driver.go")
        (work / "foundation.go").write_text(RUNTIME)
        head = "package main\n\nimport (\n" + "".join(f'\t"{name}"\n' for name in imports) + ")\n\n"
        (work / "slot_template.go").write_text(head + slot_text)
        (self.dir / "go.mod").write_text("module trial\n\ngo 1.21\n")
        env = dict(os.environ, CGO_ENABLED="0", GOTOOLCHAIN="local", GOPROXY="off", GOFLAGS="-mod=mod",
                   GOCACHE=str(self.dir / "gocache"), GOPATH=str(self.dir / "gopath"))
        done = subprocess.run(["go", "build", "-o", "driver_template", "./template"], capture_output=True,
                              cwd=self.dir, env=env)
        self.assertEqual(done.returncode, 0, done.stderr.decode(errors="replace"))
        return str(self.dir / "driver_template")

    def outcome(self, slot, exe, request, expected, mode):
        env = dict(os.environ, SOLVER_MODE=mode)
        if slot == "p03-ranged-int":
            return direct([exe], request, expected, env=env)[0]
        return bridged(slot, request, [exe], expected, env=env)[0]

    def modes(self, slot, exe, cases):
        """cases: (request, expected answer when good). Panic is FAULT; good is ok."""
        for request, expected in cases:
            self.assertEqual(self.outcome(slot, exe, request, expected, "panic"), FAULT, request)
            self.assertEqual(self.outcome(slot, exe, request, expected, "good"), ("ok", ""), request)

    def holds_before_the_call(self, exe, argv, stdin=b""):
        # the driver refuses its own malformed input before any helper runs: no record, a hold
        done = subprocess.run([exe, *argv], input=stdin, capture_output=True,
                              env=dict(os.environ, SOLVER_MODE="panic"))
        self.assertEqual((done.returncode, done.stdout), (1, b""))


def template(slot, op, params, data):
    return {"v": 1, "slot": slot, "op": op, "params": dict(params, surface="template"), "input": data}


class P01Template(TemplateDriver, unittest.TestCase):
    SLOT = "p01-const-enum-flags"
    HELPERS = ("func p01EncodeSample(w *BitWriter, state, mask int) error {\n" + MODE +
               "\tw.PutBits(uint64(state), 13); return nil\n}\n\n"
               "func p01DecodeSample(r *BitReader) (state, mask int, err error) {\n" + MODE +
               "\tr.GetValue(13); return 5, 1, nil\n}\n")

    def test_a_panicking_helper_is_a_named_mismatch(self):
        exe = self.build("p01", self.HELPERS)
        self.modes(self.SLOT, exe, (
            (template(self.SLOT, "encode", {"layout": "Sample"}, {"state": "1", "mask": "0"}),
             {"ok": True, "value": {"bits": 13, "bytes": "0100"}}),
            (template(self.SLOT, "decode", {"layout": "Sample"}, {"bytes": "0000"}),
             {"ok": True, "value": {"bits": 13, "state": "5", "mask": "1"}}),
        ))
        self.holds_before_the_call(exe, ["decode", "Sample", "0", "template"])


class P03Template(TemplateDriver, unittest.TestCase):
    SLOT = "p03-ranged-int"
    HELPERS = ("type p03BitWriter struct {\n\tbits int\n\tout  []byte\n}\n\n"
               "type p03BitReader struct {\n\tin   []byte\n\tbits int\n}\n\n"
               "func p03BitsRequired(lo, hi int64) int { return 3 }\n\n"
               "func p03NewWriter() *p03BitWriter { return &p03BitWriter{} }\n\n"
               "func p03PutRanged(w *p03BitWriter, lo, hi, value int64) error {\n" + MODE +
               "\tw.bits, w.out = 3, []byte{byte(value - lo)}; return nil\n}\n\n"
               "func p03BitsWritten(w *p03BitWriter) int { return w.bits }\n\n"
               "func p03WriterFinish(w *p03BitWriter) []byte { return w.out }\n\n"
               "func p03NewReader(in []byte) *p03BitReader { return &p03BitReader{in: in} }\n\n"
               "func p03GetRanged(r *p03BitReader, lo, hi int64) (int64, error) {\n" + MODE +
               "\tr.bits = 3; return lo + int64(r.in[0]), nil\n}\n\n"
               "func p03ReaderFinish(r *p03BitReader) error { return nil }\n\n"
               "func p03BitsRead(r *p03BitReader) int { return r.bits }\n")

    def test_a_panicking_helper_is_a_named_mismatch(self):
        exe = self.build("p03", self.HELPERS)
        self.modes(self.SLOT, exe, (
            (template(self.SLOT, "encode", {"min": "0", "max": "7"}, {"integer": "5"}),
             {"ok": True, "value": {"bytes": "05", "bits": 3}}),
            (template(self.SLOT, "decode", {"min": "0", "max": "7"}, {"bytes": "05"}),
             {"ok": True, "value": {"integer": "5", "bits": 3}}),
        ))
        self.holds_before_the_call(exe, [], b'{"v":1}\n')


class P04Template(TemplateDriver, unittest.TestCase):
    SLOT = "p04-floats-compressed"
    HELPERS = ("func p04ReadFloat32(r *BitReader) (uint32, error) {\n" + MODE +
               "\tv, _ := r.GetValue(32); return uint32(v), nil\n}\n\n"
               "func p04ReadFloat64(r *BitReader) (uint64, error) {\n" + MODE +
               "\tv, _ := r.GetValue(64); return v, nil\n}\n\n"
               "func p04WriteFloat32(w *BitWriter, bits uint32) error {\n" + MODE +
               "\tw.PutBits(uint64(bits), 32); return nil\n}\n\n"
               "func p04WriteFloat64(w *BitWriter, bits uint64) error {\n" + MODE +
               "\tw.PutBits(bits, 64); return nil\n}\n\n"
               "func p04CompressedFold(min, max, res float32) (steps uint32, wireBits int) {\n" + MODE +
               "\treturn 3, 2\n}\n\n"
               "func p04ReadCompressed(r *BitReader, min, max, res float32) (float32, error) {\n" + MODE +
               "\tv, _ := r.GetValue(2); return min + float32(v)*res, nil\n}\n\n"
               "func p04WriteCompressed(w *BitWriter, min, max, res, value float32) error {\n" + MODE +
               "\tw.PutBits(uint64((value-min)/res), 2); return nil\n}\n")

    def test_a_panicking_helper_is_a_named_mismatch(self):
        exe = self.build("p04", self.HELPERS)
        dec = template(self.SLOT, "decode", {"layout": "float32"}, {"bytes": "0000803f"})
        enc = template(self.SLOT, "encode", {"layout": "float32"}, {"bits": "3f800000"})
        val = template(self.SLOT, "decode", {"layout": "compressed_value", "min": "0", "max": "1.5",
                                             "resolution": "0.5"}, {"integer": "2"})
        self.modes(self.SLOT, exe, ((dec, lb.answer(self.SLOT, dec, "ok 3f800000")),
                                    (enc, lb.answer(self.SLOT, enc, "ok 32 0000803f")),
                                    (val, lb.answer(self.SLOT, val, "ok 3f800000"))))
        self.holds_before_the_call(exe, ["decode", "float32", "0", "template"])


class P05Template(TemplateDriver, unittest.TestCase):
    SLOT = "p05-int128-fixed"
    HELPERS = ("func p05WriteUint128(w *BitWriter, v *big.Int) error {\n" + MODE +
               "\tw.PutBits(v.Uint64(), 8); return nil\n}\n\n"
               "func p05ReadUint128(r *BitReader) (*big.Int, error) {\n" + MODE +
               "\tv, _ := r.GetValue(8); return new(big.Int).SetUint64(v), nil\n}\n\n"
               "func p05WriteRanged(w *BitWriter, v, min, max *big.Int) error {\n" + MODE +
               "\tw.PutBits(new(big.Int).Sub(v, min).Uint64(), 8); return nil\n}\n\n"
               "func p05ReadRanged(r *BitReader, min, max *big.Int) (*big.Int, error) {\n" + MODE +
               "\tv, _ := r.GetValue(8); return new(big.Int).Add(min, new(big.Int).SetUint64(v)), nil\n}\n")

    def test_a_panicking_helper_is_a_named_mismatch(self):
        exe = self.build("p05", self.HELPERS, imports=("math/big", "os"))
        dec = template(self.SLOT, "decode", {"layout": "uint128"}, {"bytes": "05"})
        enc = template(self.SLOT, "encode", {"layout": "uint128"}, {"integer": "5"})
        rng = template(self.SLOT, "decode", {"layout": "int128", "min": "-2", "max": "9"}, {"bytes": "07"})
        self.modes(self.SLOT, exe, ((dec, lb.answer(self.SLOT, dec, "ok 8 5")),
                                    (enc, lb.answer(self.SLOT, enc, "ok 8 05")),
                                    (rng, lb.answer(self.SLOT, rng, "ok 8 5"))))
        self.holds_before_the_call(exe, ["decode", "uint128", "0", "template"])


class P08Template(TemplateDriver, unittest.TestCase):
    SLOT = "p08-packet-structs-unions"
    HELPERS = ("func p08ReadArmsDisagree(r *BitReader) (lead uint64, flag bool, a, b, tail uint64, err error) {\n" + MODE +
               "\tr.GetValue(8); return 1, true, 2, 3, 4, nil\n}\n\n"
               "func p08ReadHoldsUneven(r *BitReader) (lead, tag, arm, tail uint64, err error) {\n" + MODE +
               "\tr.GetValue(8); return 1, 0, 0, 4, nil\n}\n\n"
               "func p08WriteArmsDisagree(w *BitWriter, lead uint64, flag bool, a, b, tail uint64) error {\n" + MODE +
               "\tw.PutBits(lead, 8); return nil\n}\n\n"
               "func p08WriteHoldsUneven(w *BitWriter, lead, tag, arm, tail uint64) error {\n" + MODE +
               "\tw.PutBits(lead, 8); return nil\n}\n")

    def test_a_panicking_helper_is_a_named_mismatch(self):
        exe = self.build("p08", self.HELPERS)
        dec = template(self.SLOT, "decode", {"layout": "ArmsDisagree"}, {"bytes": "00"})
        enc = template(self.SLOT, "encode", {"layout": "HoldsUneven"},
                       {"lead": "1", "u": {"tag": "0"}, "tail": "4"})
        self.modes(self.SLOT, exe, ((dec, lb.answer(self.SLOT, dec, "ok 8 1 1 2 3 4")),
                                    (enc, lb.answer(self.SLOT, enc, "ok 8 01"))))
        self.holds_before_the_call(exe, ["decode", "ArmsDisagree", "0", "template"])


class T01Template(TemplateDriver, unittest.TestCase):
    SLOT = "t01-table-scalars"
    HELPERS = ("type t01Pilot struct {\n\tAlpha int16\n\tBeta  int32\n\tGamma int64\n\tDelta uint16\n}\n\n"
               "func t01EncodePilot(v t01Pilot) ([]byte, error) {\n" + MODE +
               "\treturn []byte{byte(v.Alpha)}, nil\n}\n\n"
               "func t01DecodePilot(packet []byte) (t01Pilot, error) {\n" + MODE +
               "\treturn t01Pilot{Alpha: 1, Beta: -2, Gamma: 3, Delta: 4}, nil\n}\n")

    def test_a_panicking_helper_is_a_named_mismatch(self):
        exe = self.build("t01", self.HELPERS)
        params = {"unit": "t01pilot", "root": "Pilot"}
        dec = template(self.SLOT, "decode", params, {"bytes": "00"})
        enc = template(self.SLOT, "encode", params, {"alpha": 1, "beta": -2, "gamma": "3", "delta": 4})
        self.modes(self.SLOT, exe, ((dec, lb.answer(self.SLOT, dec, "ok alpha=1 beta=-2 gamma=3 delta=4")),
                                    (enc, lb.answer(self.SLOT, enc, "ok 8 01"))))
        self.holds_before_the_call(exe, ["decode", "Pilot", "0", "template"])


class T04Template(TemplateDriver, unittest.TestCase):
    SLOT = "t04-table-strings-bytes"
    HELPERS = ("type t04Note struct {\n\tTitle   string\n\tPayload []byte\n\tSeq     int32\n}\n\n"
               "func t04EncodeNote(v t04Note) ([]byte, error) {\n" + MODE +
               "\treturn []byte{byte(v.Seq)}, nil\n}\n\n"
               "func t04DecodeNote(packet []byte) (t04Note, error) {\n" + MODE +
               "\treturn t04Note{Title: \"hi\", Payload: []byte{1}, Seq: -3}, nil\n}\n")

    def test_a_panicking_helper_is_a_named_mismatch(self):
        exe = self.build("t04", self.HELPERS)
        params = {"unit": "t04pilot", "root": "Note"}
        dec = template(self.SLOT, "decode", params, {"bytes": "00"})
        enc = template(self.SLOT, "encode", params, {"title": "hi", "payload": "AQ==", "seq": 3})
        self.modes(self.SLOT, exe, ((dec, lb.answer(self.SLOT, dec, "ok title=s:6869 payload=b:01 seq=-3")),
                                    (enc, lb.answer(self.SLOT, enc, "ok 8 03"))))
        self.holds_before_the_call(exe, ["decode", "Note", "0", "template"])
