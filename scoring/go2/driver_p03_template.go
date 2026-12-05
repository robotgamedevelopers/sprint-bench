// Trusted template driver for the Go2 P03 helpers. Built as package main with the
// rendered shared runtime and the rendered slot template, apart from the
// standalone file (tools/trial_other.py), it answers a JSON request whose params
// carry "surface": "template" with one JSON record shaped like go2/driver.go's.
package main

import (
	"bytes"
	"encoding/hex"
	"encoding/json"
	"io"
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
		_, _ = os.Stdout.WriteString(`{"ok":false,"reason":"solver_exception"}` + "\n")
		os.Exit(0)
	}
}

func trialParseValue(dec *json.Decoder) (any, error) {
	tok, err := dec.Token()
	if err != nil {
		return nil, err
	}
	delim, ok := tok.(json.Delim)
	if !ok {
		return tok, nil
	}
	switch delim {
	case '{':
		m := map[string]any{}
		for dec.More() {
			keyTok, err := dec.Token()
			if err != nil {
				return nil, err
			}
			key, ok := keyTok.(string)
			if !ok {
				return nil, io.ErrUnexpectedEOF
			}
			if _, dup := m[key]; dup {
				return nil, io.ErrUnexpectedEOF
			}
			val, err := trialParseValue(dec)
			if err != nil {
				return nil, err
			}
			m[key] = val
		}
		end, err := dec.Token()
		if err != nil || end != json.Delim('}') {
			return nil, io.ErrUnexpectedEOF
		}
		return m, nil
	case '[':
		var items []any
		for dec.More() {
			val, err := trialParseValue(dec)
			if err != nil {
				return nil, err
			}
			items = append(items, val)
		}
		end, err := dec.Token()
		if err != nil || end != json.Delim(']') {
			return nil, io.ErrUnexpectedEOF
		}
		return items, nil
	default:
		return nil, io.ErrUnexpectedEOF
	}
}

func trialObj(v any) (map[string]any, bool) {
	m, ok := v.(map[string]any)
	return m, ok
}

func trialStr(v any) (string, bool) {
	s, ok := v.(string)
	return s, ok
}

func trialExactKeys(m map[string]any, keys ...string) bool {
	if len(m) != len(keys) {
		return false
	}
	for _, key := range keys {
		if _, ok := m[key]; !ok {
			return false
		}
	}
	return true
}

func trialParseI64(s string) (int64, bool) {
	if s == "" || s[0] == '+' {
		return 0, false
	}
	body := s
	if s[0] == '-' {
		body = s[1:]
		if body == "" {
			return 0, false
		}
	}
	if len(body) > 1 && body[0] == '0' {
		return 0, false
	}
	n, err := strconv.ParseInt(s, 10, 64)
	if err != nil {
		return 0, false
	}
	return n, true
}

func trialSay(s string) {
	_, _ = os.Stdout.WriteString(s + "\n")
	os.Exit(0)
}

func trialRefuse(reason string) { trialSay(`{"ok":false,"reason":"` + reason + `"}`) }

// trialReadRefusal reports a read-side error: a *Refused with one of the rule
// tokens, else other_error (never a reason the ledger expects).
func trialReadRefusal(err error, allowed ...string) {
	if ref, ok := err.(*Refused); ok && ref != nil {
		for _, a := range allowed {
			if ref.Reason == a {
				trialRefuse(a)
			}
		}
	}
	trialRefuse("other_error")
}

func main() {
	defer trialGuard()
	raw, err := io.ReadAll(io.LimitReader(os.Stdin, 1<<20+1))
	if err != nil || len(raw) == 0 || len(raw) > 1<<20 || raw[len(raw)-1] != '\n' || bytes.Count(raw, []byte("\n")) != 1 {
		trialDie()
	}
	dec := json.NewDecoder(bytes.NewReader(raw[:len(raw)-1]))
	dec.UseNumber()
	top, err := trialParseValue(dec)
	if err != nil {
		trialDie()
	}
	if _, err = dec.Token(); err != io.EOF {
		trialDie()
	}
	req, ok := trialObj(top)
	if !ok || !trialExactKeys(req, "v", "slot", "op", "params", "input") {
		trialDie()
	}
	if ver, ok := req["v"].(json.Number); !ok || ver.String() != "1" {
		trialDie()
	}
	if slot, ok := trialStr(req["slot"]); !ok || slot != "p03-ranged-int" {
		trialDie()
	}
	op, ok := trialStr(req["op"])
	if !ok {
		trialDie()
	}
	params, ok := trialObj(req["params"])
	if !ok || !trialExactKeys(params, "min", "max", "surface") {
		trialDie()
	}
	if surface, ok := trialStr(params["surface"]); !ok || surface != "template" {
		trialDie()
	}
	minS, ok1 := trialStr(params["min"])
	maxS, ok2 := trialStr(params["max"])
	if !ok1 || !ok2 {
		trialDie()
	}
	lo, ok1 := trialParseI64(minS)
	hi, ok2 := trialParseI64(maxS)
	if !ok1 || !ok2 {
		trialDie()
	}
	input, ok := trialObj(req["input"])
	if !ok {
		trialDie()
	}
	switch op {
	case "encode":
		if !trialExactKeys(input, "integer") {
			trialDie()
		}
		text, ok := trialStr(input["integer"])
		if !ok {
			trialDie()
		}
		value, ok := trialParseI64(text)
		if !ok {
			trialDie()
		}
		trialInSolver = true
		w := p03NewWriter()
		if err := p03PutRanged(w, lo, hi, value); err != nil {
			if inv, ok := err.(*InvalidValue); ok && inv != nil {
				trialRefuse("invalid_value")
			}
			trialRefuse("other_error")
		}
		bits := p03BitsWritten(w)
		if bits != p03BitsRequired(lo, hi) {
			trialRefuse("other_error")
		}
		out := p03WriterFinish(w)
		trialSay(`{"ok":true,"value":{"bytes":"` + hex.EncodeToString(out) + `","bits":` + strconv.Itoa(bits) + `}}`)
	case "decode":
		if !trialExactKeys(input, "bytes") || lo > hi {
			trialDie()
		}
		hx, ok := trialStr(input["bytes"])
		if !ok {
			trialDie()
		}
		in, err := hex.DecodeString(hx)
		if err != nil {
			trialDie()
		}
		trialInSolver = true
		r := p03NewReader(in)
		value, err := p03GetRanged(r, lo, hi)
		if err != nil {
			trialReadRefusal(err, "past_end", "value_out_of_range")
		}
		if err := p03ReaderFinish(r); err != nil {
			trialReadRefusal(err, "trailing_data", "nonzero_padding")
		}
		bits := p03BitsRead(r)
		if bits != p03BitsRequired(lo, hi) {
			trialRefuse("other_error")
		}
		trialSay(`{"ok":true,"value":{"integer":"` + strconv.FormatInt(value, 10) + `","bits":` + strconv.Itoa(bits) + `}}`)
	default:
		trialDie()
	}
}
