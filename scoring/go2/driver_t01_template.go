// Trusted template driver for the go2 t01-table-scalars helpers. It is built in
// its own package with the rendered shared runtime and the rendered slot
// template (package main), apart from the standalone file
// (tools/trial_other.py), and answers the token line that ends in "template"
// (tools/line_bridge.py):
//
//	encode Pilot alpha=INT beta=INT gamma=INT delta=INT template
//	decode Pilot HEX template
//
// encode builds a t01Pilot, calls t01EncodePilot once and replies
// "ok BITS HEX" (BITS is eight times the packet's byte count); decode calls
// t01DecodePilot once over the packet and replies
// "ok alpha=INT beta=INT gamma=INT delta=INT". A write error must be an
// *InvalidValue and a read error a *Refused, each with Reason wire_damaged; any
// other error is replied as "refuse other_error", which no ledger row expects.
package main

import (
	"encoding/hex"
	"os"
	"strconv"
	"strings"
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

func trialField(tok, name string, bits int) int64 {
	value, ok := strings.CutPrefix(tok, name+"=")
	if !ok || value == "" || value == "-0" || (value[0] == '0' && len(value) > 1) ||
		strings.HasPrefix(value, "-0") || strings.HasPrefix(value, "+") {
		trialDie()
	}
	n, err := strconv.ParseInt(value, 10, bits)
	if err != nil {
		trialDie()
	}
	return n
}

func trialHex(tok string) []byte {
	if tok == "-" {
		return []byte{}
	}
	if strings.ToLower(tok) != tok {
		trialDie()
	}
	b, err := hex.DecodeString(tok)
	if err != nil || len(b) == 0 {
		trialDie()
	}
	return b
}

func main() {
	defer trialGuard()
	args := os.Args[1:]
	if len(args) < 2 || args[len(args)-1] != "template" || args[1] != "Pilot" {
		trialDie()
	}
	switch {
	case args[0] == "encode" && len(args) == 7:
		alpha := trialField(args[2], "alpha", 16)
		beta := trialField(args[3], "beta", 32)
		gamma := trialField(args[4], "gamma", 64)
		delta := trialField(args[5], "delta", 17)
		if delta < 0 || delta > 0xffff {
			trialDie()
		}
		trialInSolver = true
		packet, err := t01EncodePilot(t01Pilot{Alpha: int16(alpha), Beta: int32(beta), Gamma: gamma, Delta: uint16(delta)})
		if err != nil {
			if bad, ok := err.(*InvalidValue); ok && bad != nil && bad.Reason == "wire_damaged" {
				trialSay("refuse wire_damaged")
			}
			trialSay("refuse other_error")
		}
		if len(packet) == 0 {
			trialSay("refuse other_error")
		}
		trialSay("ok " + strconv.Itoa(8*len(packet)) + " " + hex.EncodeToString(packet))
	case args[0] == "decode" && len(args) == 4:
		data := trialHex(args[2])
		trialInSolver = true
		v, err := t01DecodePilot(data)
		if err != nil {
			if bad, ok := err.(*Refused); ok && bad != nil && bad.Reason == "wire_damaged" {
				trialSay("refuse wire_damaged")
			}
			trialSay("refuse other_error")
		}
		trialSay("ok alpha=" + strconv.FormatInt(int64(v.Alpha), 10) +
			" beta=" + strconv.FormatInt(int64(v.Beta), 10) +
			" gamma=" + strconv.FormatInt(v.Gamma, 10) +
			" delta=" + strconv.FormatUint(uint64(v.Delta), 10))
	}
	trialDie()
}
