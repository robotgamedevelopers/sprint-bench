// Trial driver for go2 p01-const-enum-flags: speaks the token line of
// tools/line_bridge.py over the candidate's p01Encode/p01Decode.
package main

import (
	"bufio"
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
	if err != nil {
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

func trialDec(tok string) (uint64, bool) {
	v, err := strconv.ParseUint(tok, 10, 64)
	if err != nil || strconv.FormatUint(v, 10) != tok {
		return 0, false
	}
	return v, true
}

func main() {
	defer trialGuard()
	args := os.Args[1:]
	line, err := bufio.NewReader(os.Stdin).ReadString('\n')
	if err != nil && line == "" {
		trialDie()
	}
	if strings.TrimSuffix(line, "\n") != strings.Join(args, " ") {
		trialDie()
	}
	switch {
	case len(args) == 4 && args[0] == "encode" && args[1] == "Sample":
		state, ok1 := trialDec(args[2])
		mask, ok2 := trialDec(args[3])
		if !ok1 || !ok2 {
			trialSay("refuse invalid_value")
		}
		trialInSolver = true
		out, bits, reason := p01Encode(state, mask)
		switch reason {
		case "":
			trialSay("ok " + strconv.Itoa(bits) + " " + trialHexOut(out))
		case "invalid_value":
			trialSay("refuse invalid_value")
		default:
			trialFault("wrong_shape")
		}
	case len(args) == 3 && args[0] == "decode" && args[1] == "Sample":
		trialInSolver = true
		state, mask, bits, reason := p01Decode(trialUnhex(args[2]))
		switch reason {
		case "":
			trialSay("ok " + strconv.Itoa(bits) + " " + strconv.FormatUint(state, 10) + " " + strconv.FormatUint(mask, 10))
		case "wire":
			trialSay("refuse wire")
		default:
			trialFault("wrong_shape")
		}
	default:
		trialDie()
	}
}
