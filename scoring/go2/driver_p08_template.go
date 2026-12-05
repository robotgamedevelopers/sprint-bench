// Trial driver for the go2 p08-packet-structs-unions template helpers. It is
// built in its own package with the rendered shared runtime and the rendered
// slot template (package main), apart from the standalone file, and answers
// the slot's token line with "template" last:
//
//	encode ArmsDisagree LEAD FLAG A B TAIL template
//	encode HoldsUneven LEAD TAG ARM TAIL template
//	decode ArmsDisagree|HoldsUneven HEX template
//
// encode calls p08WriteArmsDisagree or p08WriteHoldsUneven on a fresh
// BitWriter and replies "ok BITS HEX" (BitsWritten before Finish). A write
// error must be *InvalidValue and leave the writer untouched.
//
// decode calls p08ReadArmsDisagree or p08ReadHoldsUneven on a BitReader over
// the packet and replies "ok BITS LEAD FLAG A B TAIL" or "ok BITS LEAD TAG ARM
// TAIL" (BitsRead after the helper), after the shared read-side END (Finish):
// a failed END is named here, trailing_data when a whole byte is left, else
// nonzero_padding. A read error must be *Refused with one of the slot's
// read-side names; value_out_of_range must stop the cursor at the tag (bit 7).
// Any other error or shape is passed on as a reply the ledger never expects.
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

func trialDecimal(s string) uint64 {
	if s == "" || (s[0] == '0' && len(s) > 1) {
		trialDie()
	}
	v, err := strconv.ParseUint(s, 10, 64)
	if err != nil {
		trialDie()
	}
	return v
}

func trialU(v uint64) string { return strconv.FormatUint(v, 10) }

func trialEncode(write func(*BitWriter) error) {
	writer := NewBitWriter(make([]byte, 16))
	trialInSolver = true
	if err := write(writer); err != nil {
		if _, ok := err.(*InvalidValue); !ok {
			trialSay("refuse other_error")
		}
		if writer.BitsWritten() != 0 {
			trialSay("refuse writer_modified_on_refusal")
		}
		trialSay("refuse invalid_value")
	}
	bits := writer.BitsWritten()
	out := writer.Finish()
	if bits < 1 || int64(len(out)) != (bits+7)/8 {
		trialSay("refuse other_error")
	}
	trialSay("ok " + strconv.FormatInt(bits, 10) + " " + hex.EncodeToString(out))
}

func trialReadError(err error, reader *BitReader) {
	r, ok := err.(*Refused)
	if !ok {
		trialSay("refuse other_error")
	}
	switch r.Reason {
	case "past_end", "trailing_data", "nonzero_padding":
		trialSay("refuse " + r.Reason)
	case "value_out_of_range":
		if reader.BitsRead() != 7 {
			trialSay("refuse tag_refused_off_the_tag")
		}
		trialSay("refuse value_out_of_range")
	}
	trialSay("refuse other_error")
}

func trialEnd(reader *BitReader, data []byte) int64 {
	bits := reader.BitsRead()
	if !reader.Finish() {
		if 8*int64(len(data))-bits >= 8 {
			trialSay("refuse trailing_data")
		}
		trialSay("refuse nonzero_padding")
	}
	return bits
}

func main() {
	defer trialGuard()
	args := os.Args[1:]
	if len(args) < 4 || args[len(args)-1] != "template" {
		trialDie()
	}
	args = args[:len(args)-1]
	op, layout := args[0], args[1]
	switch {
	case op == "encode" && layout == "ArmsDisagree" && len(args) == 7:
		lead, flag, a, b, tail := trialDecimal(args[2]), args[3], trialDecimal(args[4]), trialDecimal(args[5]), trialDecimal(args[6])
		if flag != "0" && flag != "1" {
			trialDie()
		}
		trialEncode(func(w *BitWriter) error { return p08WriteArmsDisagree(w, lead, flag == "1", a, b, tail) })
	case op == "encode" && layout == "HoldsUneven" && len(args) == 6:
		lead, tag, arm, tail := trialDecimal(args[2]), trialDecimal(args[3]), trialDecimal(args[4]), trialDecimal(args[5])
		trialEncode(func(w *BitWriter) error { return p08WriteHoldsUneven(w, lead, tag, arm, tail) })
	case op == "decode" && len(args) == 3 && (layout == "ArmsDisagree" || layout == "HoldsUneven"):
		data := []byte{}
		if args[2] != "-" {
			b, err := hex.DecodeString(args[2])
			if err != nil || strings.ToLower(args[2]) != args[2] {
				trialDie()
			}
			data = b
		}
		reader := NewBitReader(data)
		trialInSolver = true
		if layout == "ArmsDisagree" {
			lead, flag, a, b, tail, err := p08ReadArmsDisagree(reader)
			if err != nil {
				trialReadError(err, reader)
			}
			bits := trialEnd(reader, data)
			f := "0"
			if flag {
				f = "1"
			}
			trialSay("ok " + strconv.FormatInt(bits, 10) + " " + trialU(lead) + " " + f + " " + trialU(a) + " " + trialU(b) + " " + trialU(tail))
		}
		lead, tag, arm, tail, err := p08ReadHoldsUneven(reader)
		if err != nil {
			trialReadError(err, reader)
		}
		bits := trialEnd(reader, data)
		trialSay("ok " + strconv.FormatInt(bits, 10) + " " + trialU(lead) + " " + trialU(tag) + " " + trialU(arm) + " " + trialU(tail))
	}
	trialDie()
}
