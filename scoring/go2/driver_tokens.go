// Trial driver for the go2 token slots. Speaks the token line over the
// candidate's run. Compiled as driver.go beside runtime/slot_<slot>.go.
package main

import (
	"io"
	"os"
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

func trialASCII(s string) bool {
	for i := 0; i < len(s); i++ {
		if s[i] < 0x20 || s[i] >= 0x80 {
			return false
		}
	}
	return true
}

func main() {
	defer trialGuard()
	tokens := os.Args[1:]
	raw, err := io.ReadAll(io.LimitReader(os.Stdin, 1<<20+1))
	want := strings.Join(tokens, " ")
	if err != nil || len(raw) == 0 || len(raw) > 1<<20 || raw[len(raw)-1] != 10 || string(raw[:len(raw)-1]) != want {
		trialDie()
	}
	trialInSolver = true
	reply := run(tokens)
	if !trialASCII(reply) {
		trialFault("wrong_shape")
	}
	_, _ = os.Stdout.WriteString(reply)
	_, _ = os.Stdout.Write([]byte{10})
}
