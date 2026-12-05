// Trusted template driver for the go2 t04-table-strings-bytes helpers. It is
// built in its own package with the rendered shared runtime and the rendered
// slot template (package main), apart from the standalone file
// (tools/trial_other.py), and answers the token line that ends in "template"
// (tools/line_bridge.py):
//
//	encode Note title=s:UTF8HEX payload=b:BYTEHEX seq=INT template
//	decode Note HEX template
//
// encode builds a t04Note, calls t04EncodeNote once and replies
// "ok BITS HEX" (BITS is eight times the packet's byte count); decode calls
// t04DecodeNote once over the packet and replies
// "ok title=s:UTF8HEX payload=b:BYTEHEX seq=INT". A write error must be an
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

// trialOctets reads lowercase hex, two digits per byte; "" is no bytes.
func trialOctets(s string) []byte {
	if strings.ToLower(s) != s {
		trialDie()
	}
	b, err := hex.DecodeString(s)
	if err != nil {
		trialDie()
	}
	return b
}

func trialTagged(tok, prefix string) []byte {
	value, ok := strings.CutPrefix(tok, prefix)
	if !ok {
		trialDie()
	}
	return trialOctets(value)
}

func trialSeq(tok string) int32 {
	value, ok := strings.CutPrefix(tok, "seq=")
	if !ok || value == "" || value == "-0" || (value[0] == '0' && len(value) > 1) ||
		strings.HasPrefix(value, "-0") || strings.HasPrefix(value, "+") {
		trialDie()
	}
	n, err := strconv.ParseInt(value, 10, 32)
	if err != nil {
		trialDie()
	}
	return int32(n)
}

func trialPacket(tok string) []byte {
	if tok == "-" {
		return []byte{}
	}
	b := trialOctets(tok)
	if len(b) == 0 {
		trialDie()
	}
	return b
}

func main() {
	defer trialGuard()
	args := os.Args[1:]
	if len(args) < 2 || args[len(args)-1] != "template" || args[1] != "Note" {
		trialDie()
	}
	switch {
	case args[0] == "encode" && len(args) == 6:
		title := trialTagged(args[2], "title=s:")
		payload := trialTagged(args[3], "payload=b:")
		seq := trialSeq(args[4])
		trialInSolver = true
		packet, err := t04EncodeNote(t04Note{Title: string(title), Payload: payload, Seq: seq})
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
		data := trialPacket(args[2])
		trialInSolver = true
		v, err := t04DecodeNote(data)
		if err != nil {
			if bad, ok := err.(*Refused); ok && bad != nil && bad.Reason == "wire_damaged" {
				trialSay("refuse wire_damaged")
			}
			trialSay("refuse other_error")
		}
		trialSay("ok title=s:" + hex.EncodeToString([]byte(v.Title)) +
			" payload=b:" + hex.EncodeToString(v.Payload) +
			" seq=" + strconv.FormatInt(int64(v.Seq), 10))
	}
	trialDie()
}
