// Trusted template driver for the go2 p05-int128-fixed helpers. It is built in
// its own package with the rendered shared runtime and the rendered slot
// template (package main), apart from the standalone file
// (tools/trial_other.py), and answers the slot's token line with the last token
// "template" (tools/line_bridge.py):
//
//	encode uint128 VALUE template | decode uint128 HEX template
//	encode int128 MIN MAX VALUE template | decode int128 MIN MAX HEX template
//	encode fixed|ufixed I F MIN MAX RAW template | decode fixed|ufixed I F MIN MAX HEX template
//
// uint128 calls p05WriteUint128 / p05ReadUint128. int128 calls p05WriteRanged /
// p05ReadRanged at MIN and MAX; fixed and ufixed call them at the raw bounds
// MIN*2^F and MAX*2^F. encode uses one fresh BitWriter and replies
// "ok BITS HEX" (BitsWritten, then the bytes of Finish). decode reads the field
// from a BitReader over the packet, then runs the shared read-side END
// (Finish), and replies "ok BITS INTEGER" (BitsRead after the helper). A write
// error must be *InvalidValue with nothing written; a read error must be
// *Refused whose Reason is value_out_of_range or past_end. A false Finish is
// named from the packet (trailing_data when a whole byte is left, else
// nonzero_padding). Anything else is answered with a token the ledger never
// expects.
package main

import (
	"encoding/hex"
	"math/big"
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

func trialInt(tok string) *big.Int {
	v, ok := new(big.Int).SetString(tok, 10)
	if !ok || v.String() != tok {
		trialDie()
	}
	return v
}

func trialSmall(tok string) uint {
	n, err := strconv.Atoi(tok)
	if err != nil || n < 0 || n > 128 || strconv.Itoa(n) != tok {
		trialDie()
	}
	return uint(n)
}

func trialPacket(tok string) []byte {
	if tok == "-" {
		return []byte{}
	}
	b, err := hex.DecodeString(tok)
	if err != nil || len(b) == 0 || hex.EncodeToString(b) != tok {
		trialDie()
	}
	return b
}

func trialEncode(write func(*BitWriter) error) {
	w := NewBitWriter(make([]byte, 64))
	trialInSolver = true
	if err := write(w); err != nil {
		if _, ok := err.(*InvalidValue); !ok {
			trialSay("refuse other_error")
		}
		if w.BitsWritten() != 0 {
			trialSay("refuse wrote_before_invalid")
		}
		trialSay("refuse invalid_value")
	}
	bits := w.BitsWritten()
	out := w.Finish()
	text := "-"
	if len(out) > 0 {
		text = hex.EncodeToString(out)
	}
	trialSay("ok " + strconv.FormatInt(bits, 10) + " " + text)
}

func trialDecode(data []byte, read func(*BitReader) (*big.Int, error)) {
	r := NewBitReader(data)
	trialInSolver = true
	v, err := read(r)
	if err != nil {
		if e, ok := err.(*Refused); ok && (e.Reason == "value_out_of_range" || e.Reason == "past_end") {
			trialSay("refuse " + e.Reason)
		}
		trialSay("refuse other_error")
	}
	if v == nil {
		trialSay("refuse nil_value")
	}
	bits := r.BitsRead()
	if !r.Finish() {
		left := 8*int64(len(data)) - bits
		switch {
		case left >= 8:
			trialSay("refuse trailing_data")
		case left > 0 && data[len(data)-1]>>(8-left) != 0:
			trialSay("refuse nonzero_padding")
		}
		trialSay("refuse end_not_met")
	}
	trialSay("ok " + strconv.FormatInt(bits, 10) + " " + v.String())
}

func main() {
	defer trialGuard()
	args := os.Args[1:]
	if len(args) < 4 || args[len(args)-1] != "template" {
		trialDie()
	}
	op, layout, args := args[0], args[1], args[2:len(args)-1]
	var min, max *big.Int
	switch {
	case layout == "uint128" && len(args) == 1:
	case layout == "int128" && len(args) == 3:
		min, max = trialInt(args[0]), trialInt(args[1])
	case (layout == "fixed" || layout == "ufixed") && len(args) == 5:
		trialSmall(args[0])
		f := trialSmall(args[1])
		min = new(big.Int).Lsh(trialInt(args[2]), f)
		max = new(big.Int).Lsh(trialInt(args[3]), f)
	default:
		trialDie()
	}
	operand := args[len(args)-1]
	switch op {
	case "encode":
		v := trialInt(operand)
		if layout == "uint128" {
			trialEncode(func(w *BitWriter) error { return p05WriteUint128(w, v) })
		}
		trialEncode(func(w *BitWriter) error { return p05WriteRanged(w, v, min, max) })
	case "decode":
		data := trialPacket(operand)
		if layout == "uint128" {
			trialDecode(data, func(r *BitReader) (*big.Int, error) { return p05ReadUint128(r) })
		}
		trialDecode(data, func(r *BitReader) (*big.Int, error) { return p05ReadRanged(r, min, max) })
	}
	trialDie()
}
