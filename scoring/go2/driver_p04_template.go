// Trusted template driver for the Go2 P04 helpers. Built as package main with the
// rendered shared runtime and the rendered slot template, apart from the
// standalone file (tools/trial_other.py), it answers the token line that ends in
// "template" (tools/line_bridge.py):
//
//	decode float32|float64 HEX template                   -> ok IEEEBITSHEX | refuse refused
//	encode float32|float64 IEEEBITSHEX template           -> ok BITS HEX    | refuse invalid_value
//	decode compressed_float MIN MAX RES HEX template      -> ok BITS STEP   | refuse refused
//	decode compressed_value MIN MAX RES STEP template     -> ok VALUEBITSHEX | refuse refused
//	encode compressed_value MIN MAX RES VALUEBITSHEX template -> ok STEP    | refuse invalid_value
//
// Any other outcome (an error of another type, a helper that moved the cursor by
// a width other than the declaration's, a writer that advanced on refusal) is
// answered with a refusal name no ledger row expects.
package main

import (
	"encoding/hex"
	"fmt"
	"math"
	"os"
	"strconv"
)

func trialDie() { os.Exit(1) }

// trialInSolver is set just before the driver first calls a template helper. A panic after
// that is the candidate's (the driver's own checks before the call exit, never panic): one
// reply the scorer reads as a named mismatch (solver_exception, as the standalone go2 drivers
// reply), never a missing reply. A panic before it, or in another goroutine, is not
// recovered: no record, a hold.
var trialInSolver bool

func trialGuard() {
	if r := recover(); r != nil {
		if !trialInSolver {
			panic(r)
		}
		_, _ = os.Stdout.WriteString("refuse solver_exception\n")
		os.Exit(0)
	}
}

func trialSay(s string) {
	_, _ = os.Stdout.WriteString(s + "\n")
	os.Exit(0)
}

func trialUnhex(tok string) []byte {
	if tok == "-" {
		return []byte{}
	}
	b, err := hex.DecodeString(tok)
	if err != nil || len(b) == 0 {
		trialDie()
	}
	return b
}

func trialHexOut(b []byte) string {
	if len(b) == 0 {
		return "-"
	}
	return hex.EncodeToString(b)
}

func trialF32(s string) float32 {
	v, err := strconv.ParseFloat(s, 32)
	if err != nil {
		trialDie()
	}
	return float32(v)
}

// trialReadError answers a read helper's error: a *Refused is the refusal.
func trialReadError(err error) {
	if _, ok := err.(*Refused); ok {
		trialSay("refuse refused")
	}
	trialSay("refuse other_error")
}

// trialWriteError answers a write helper's error: an *InvalidValue that left the
// writer where it was is the refusal.
func trialWriteError(err error, w *BitWriter) {
	if _, ok := err.(*InvalidValue); !ok {
		trialSay("refuse other_error")
	}
	if w.BitsWritten() != 0 {
		trialSay("refuse writer_moved_on_refusal")
	}
	trialSay("refuse invalid_value")
}

// trialLowBits is the trusted LSB-first value of the first n bits of b.
func trialLowBits(b []byte, n int) uint64 {
	var v uint64
	for i := 0; i < n; i++ {
		if b[i/8]>>(i%8)&1 != 0 {
			v |= uint64(1) << i
		}
	}
	return v
}

// trialFold asks the template's fold for steps and wire bits and checks only that
// the width is one the stream can carry.
func trialFold(lo, hi, res float32) (uint32, int) {
	trialInSolver = true
	steps, wireBits := p04CompressedFold(lo, hi, res)
	if wireBits < 1 || wireBits > 32 {
		trialSay("refuse fold_width_out_of_range")
	}
	return steps, wireBits
}

func main() {
	defer trialGuard()
	args := os.Args[1:]
	if len(args) < 4 || args[len(args)-1] != "template" {
		trialDie()
	}
	args = args[:len(args)-1]
	op, layout := args[0], args[1]
	switch layout {
	case "float32", "float64":
		if len(args) != 3 {
			trialDie()
		}
		trialFloat(op, layout == "float64", args[2])
	case "compressed_float", "compressed_value":
		if len(args) != 6 {
			trialDie()
		}
		lo, hi, res := trialF32(args[2]), trialF32(args[3]), trialF32(args[4])
		if layout == "compressed_float" && op == "decode" {
			trialCompressedWire(lo, hi, res, trialUnhex(args[5]))
		}
		if layout == "compressed_value" && op == "decode" {
			trialCompressedRead(lo, hi, res, args[5])
		}
		if layout == "compressed_value" && op == "encode" {
			trialCompressedWrite(lo, hi, res, args[5])
		}
	}
	trialDie()
}

func trialFloat(op string, wide bool, tok string) {
	width := 32
	if wide {
		width = 64
	}
	switch op {
	case "decode":
		r := NewBitReader(trialUnhex(tok))
		trialInSolver = true
		var reply string
		if wide {
			v, err := p04ReadFloat64(r)
			if err != nil {
				trialReadError(err)
			}
			reply = fmt.Sprintf("ok %016x", v)
		} else {
			v, err := p04ReadFloat32(r)
			if err != nil {
				trialReadError(err)
			}
			reply = fmt.Sprintf("ok %08x", v)
		}
		if r.BitsRead() != int64(width) {
			trialSay("refuse read_width_mismatch")
		}
		if !r.Finish() {
			trialSay("refuse refused")
		}
		trialSay(reply)
	case "encode":
		if len(tok) != width/4 {
			trialDie()
		}
		raw, err := strconv.ParseUint(tok, 16, width)
		if err != nil {
			trialDie()
		}
		w := NewBitWriter(make([]byte, 16))
		trialInSolver = true
		if wide {
			err = p04WriteFloat64(w, raw)
		} else {
			err = p04WriteFloat32(w, uint32(raw))
		}
		if err != nil {
			trialWriteError(err, w)
		}
		trialSay("ok " + strconv.FormatInt(w.BitsWritten(), 10) + " " + trialHexOut(w.Finish()))
	}
	trialDie()
}

// trialCompressedWire: the fold and the read helper on a packet; the step is the
// one the packet carries, read here by the driver over the width the helper used.
func trialCompressedWire(lo, hi, res float32, in []byte) {
	steps, wireBits := trialFold(lo, hi, res)
	r := NewBitReader(in)
	v, err := p04ReadCompressed(r, lo, hi, res)
	if err != nil {
		trialReadError(err)
	}
	if r.BitsRead() != int64(wireBits) {
		trialSay("refuse read_width_mismatch")
	}
	if !r.Finish() {
		trialSay("refuse refused")
	}
	if !IsFiniteFloat32(math.Float32bits(v)) {
		trialSay("refuse accepted_non_finite")
	}
	step := trialLowBits(in, wireBits)
	if step > uint64(steps) {
		trialSay("refuse accepted_above_steps")
	}
	trialSay("ok " + strconv.Itoa(wireBits) + " " + strconv.FormatUint(step, 10))
}

// trialCompressedRead: the step is packed by the shared writer at the fold's
// width, then decoded by the read helper; the reply is the value's bit pattern.
func trialCompressedRead(lo, hi, res float32, tok string) {
	step, err := strconv.ParseUint(tok, 10, 64)
	if err != nil {
		trialDie()
	}
	_, wireBits := trialFold(lo, hi, res)
	if step>>wireBits != 0 {
		trialSay("refuse step_wider_than_field")
	}
	w := NewBitWriter(make([]byte, 16))
	w.PutBits(step, wireBits)
	r := NewBitReader(w.Finish())
	v, rerr := p04ReadCompressed(r, lo, hi, res)
	if rerr != nil {
		trialReadError(rerr)
	}
	if r.BitsRead() != int64(wireBits) {
		trialSay("refuse read_width_mismatch")
	}
	if !r.Finish() {
		trialSay("refuse refused")
	}
	trialSay(fmt.Sprintf("ok %08x", math.Float32bits(v)))
}

// trialCompressedWrite: one call of the write helper on a fresh writer; the reply
// is the step it left on the wire, at exactly the fold's width.
func trialCompressedWrite(lo, hi, res float32, tok string) {
	if len(tok) != 8 {
		trialDie()
	}
	raw, err := strconv.ParseUint(tok, 16, 32)
	if err != nil {
		trialDie()
	}
	steps, wireBits := trialFold(lo, hi, res)
	w := NewBitWriter(make([]byte, 16))
	if werr := p04WriteCompressed(w, lo, hi, res, math.Float32frombits(uint32(raw))); werr != nil {
		trialWriteError(werr, w)
	}
	if w.BitsWritten() != int64(wireBits) {
		trialSay("refuse write_width_mismatch")
	}
	out := w.Finish()
	if len(out) != (wireBits+7)/8 {
		trialSay("refuse write_width_mismatch")
	}
	step := trialLowBits(out, wireBits)
	if trialLowBits(out, len(out)*8)>>wireBits != 0 {
		trialSay("refuse nonzero_padding_written")
	}
	if step > uint64(steps) {
		trialSay("refuse wrote_above_steps")
	}
	trialSay("ok " + strconv.FormatUint(step, 10))
}
