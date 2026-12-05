// Trusted template driver for the Go2 P01 helpers. Built as package main with the
// rendered shared runtime and the rendered slot template, apart from the
// standalone file (tools/trial_other.py), it answers the token line that ends in
// "template" (tools/line_bridge.py):
//
//	encode Sample STATE MASK template | decode Sample HEX template
//
// encode: one fresh *BitWriter, one p01EncodeSample call; on nil it answers
// BitsWritten() and the bytes of Finish(). An error must be an *InvalidValue.
// decode: NewBitReader over the packet, one p01DecodeSample call; on nil it runs
// the shared read-side END (Finish) and answers BitsRead() and both fields. An
// error must be a *Refused. Any other error is "refuse other_error", which no
// ledger row expects. A helper that panics is "refuse solver_exception": a named
// mismatch, as the standalone drivers reply (tools/compare_cases.py SOLVER_FAULTS).
package main

import (
	"encoding/hex"
	"os"
	"strconv"
)

func trialDie() { os.Exit(1) }

// trialInSolver is set just before the driver first calls a template helper. A panic after
// that is the candidate's (the driver's own checks before the call exit, never panic): one
// reply the scorer reads as a named mismatch, never a missing reply. A panic before it, or
// in another goroutine, is not recovered: no record, a hold.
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
	if err != nil || len(b) == 0 || hex.EncodeToString(b) != tok {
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

// trialInt reads a canonical signed decimal token (no leading zero, no '+').
func trialInt(tok string) int {
	v, err := strconv.ParseInt(tok, 10, 64)
	if err != nil || strconv.FormatInt(v, 10) != tok {
		trialDie()
	}
	return int(v)
}

func main() {
	defer trialGuard()
	args := os.Args[1:]
	switch {
	case len(args) == 5 && args[0] == "encode" && args[1] == "Sample" && args[4] == "template":
		trialEncode(trialInt(args[2]), trialInt(args[3]))
	case len(args) == 4 && args[0] == "decode" && args[1] == "Sample" && args[3] == "template":
		trialDecode(trialUnhex(args[2]))
	default:
		trialDie()
	}
}

func trialEncode(state, mask int) {
	w := NewBitWriter(make([]byte, 16))
	trialInSolver = true
	if err := p01EncodeSample(w, state, mask); err != nil {
		if _, ok := err.(*InvalidValue); ok {
			trialSay("refuse invalid_value")
		}
		trialSay("refuse other_error")
	}
	trialSay("ok " + strconv.FormatInt(w.BitsWritten(), 10) + " " + trialHexOut(w.Finish()))
}

func trialDecode(data []byte) {
	r := NewBitReader(data)
	trialInSolver = true
	state, mask, err := p01DecodeSample(r)
	if err != nil {
		if _, ok := err.(*Refused); ok {
			trialSay("refuse wire")
		}
		trialSay("refuse other_error")
	}
	if !r.Finish() {
		trialSay("refuse wire")
	}
	trialSay("ok " + strconv.FormatInt(r.BitsRead(), 10) + " " + strconv.Itoa(state) + " " + strconv.Itoa(mask))
}
