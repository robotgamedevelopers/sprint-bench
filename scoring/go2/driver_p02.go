// Trial driver for go2 p02-int-bits: speaks the token line of
// tools/line_bridge.py over the candidate's p02Decode/p02Encode.
package main

import (
	"encoding/hex"
	"os"
	"strconv"
	"strings"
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
	if len(args) != 3 && len(args) != 5 {
		trialDie()
	}
	var widths []int
	for _, w := range strings.Split(args[1], ",") {
		n, err := strconv.Atoi(w)
		if err != nil {
			trialDie()
		}
		widths = append(widths, n)
	}
	if len(args) == 5 && args[3] == "template" {
        trialInSolver = true
        trialTemplate(args[0], strings.Split(args[4], ","), widths, args[2])
    }
    switch args[0] {
	case "decode":
		trialInSolver = true
		values, bits, reason := p02Decode(widths, trialUnhex(args[2]))
		switch reason {
		case "":
		case "past_end", "trailing_data", "nonzero_padding":
			trialSay("refuse " + reason)
		default:
			trialFault("wrong_shape")
		}
		if len(values) != len(widths) {
			trialFault("wrong_shape")
		}
		parts := make([]string, len(values))
		for i, v := range values {
			parts[i] = strconv.FormatUint(v, 10)
		}
		if len(args) == 5 { trialSay("ok " + strconv.Itoa(bits) + " " + strings.Join(parts," ")) }; trialSay("ok " + strings.Join(parts, " "))
	case "encode":
		texts := strings.Split(args[2], ",")
		if len(texts) != len(widths) {
			trialDie()
		}
		values := make([]uint64, len(texts))
		for i, s := range texts {
			v, err := strconv.ParseUint(s, 10, 64)
			if err != nil {
				// not representable as an unsigned 64-bit integer
				trialSay("refuse value_out_of_range")
			}
			values[i] = v
		}
		trialInSolver = true
		out, bits, reason := p02Encode(widths, values)
		switch reason {
		case "":
		case "value_out_of_range":
			trialSay("refuse " + reason)
		default:
			trialFault("wrong_shape")
		}
		if bits < 0 || (bits+7)/8 != len(out) {
			trialFault("wrong_shape")
		}
		trialSay("ok " + strconv.Itoa(bits) + " " + trialHexOut(out))
	default:
		trialDie()
	}
}
