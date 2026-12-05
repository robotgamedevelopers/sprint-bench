// Trial driver for go2 p06-strings-bytes: speaks the token line of
// tools/line_bridge.py over the candidate's p06Decode/p06Encode.
package main

import (
	"encoding/hex"
	"os"
	"strconv"
)

func trialDie() { os.Exit(1) }

// trialInSolver is set just before the driver first calls the solver. A panic after that is
// the solver's (the driver's own checks before the call exit, never panic): a completed
// observation, one reply the scorer reads as a named mismatch (tools/compare_cases.py
// SOLVER_FAULTS), never a missing reply. A panic before it, or in another goroutine, is
// not recovered: no record, a hold.
var trialInSolver bool

func trialGuard() {
	if r := recover(); r != nil {
		if !trialInSolver {
			panic(r)
		}
		trialFault("exception")
	}
}

// trialFault replies for a solver that was called and failed: it panicked, or returned a
// result of a shape its contract never allows.
func trialFault(kind string) {
	_, _ = os.Stdout.WriteString("refuse solver_" + kind + "\n")
	os.Exit(0)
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

func main() {
	defer trialGuard()
	args := os.Args[1:]
	if len(args) != 4 {
		trialDie()
	}
	var isString bool
	switch args[1] {
	case "string":
		isString = true
	case "bytes":
	default:
		trialDie()
	}
	max, err := strconv.ParseInt(args[2], 10, 32)
	if err != nil || max < 0 {
		trialDie()
	}
	in := trialUnhex(args[3])
	var out []byte
	var bits int
	var reason string
	switch args[0] {
	case "decode":
		trialInSolver = true
		out, bits, reason = p06Decode(isString, int(max), in)
	case "encode":
		trialInSolver = true
		out, bits, reason = p06Encode(isString, int(max), in)
	default:
		trialDie()
	}
	switch reason {
	case "":
	case "value_out_of_range", "past_end", "trailing_data", "nonzero_padding", "embedded_nul", "invalid_utf8":
		trialSay("refuse " + reason)
	default:
		trialFault("wrong_shape")
	}
	if bits < 0 || (args[0] == "encode" && (bits+7)/8 != len(out)) {
		trialFault("wrong_shape")
	}
	trialSay("ok " + strconv.Itoa(bits) + " " + trialHexOut(out))
}
