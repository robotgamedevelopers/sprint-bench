// canary: sprint-corpus-6c6da7cc-c475-4cb7-9563-1036f1878548
// starfn calls the functions of one Starlark file (go.starlark.net, the pin in
// go.mod, the same as the stdio host) once per case of a calls file and prints
// each raw outcome for the separate judge (cardgen/runtime/check.py):
//
//	@@case <id> {"v": <value>}   the call returned a value of the declared type
//	@@case <id> {"e": 1}         a function declared with errors called fail()
//	@@case <id> {"x": "<why>"}   anything else: a crash, a wrong type, bad UTF-8
//
//	starfn SOLUTION CALLS
//
// The calls file holds call inputs only (never expectations):
//
//	# canary: ...
//	f <TAB> name <TAB> errors(0|1) <TAB> return type <TAB> param type ...
//	c <TAB> case id <TAB> function index <TAB> JSON array of arguments
//
// Results are decoded strictly by the declared type: a list is a list and never
// a tuple, a tuple has its exact length, a set is a set, a map has string keys,
// an int fits 64 bits, a float is a finite float, and every string is valid
// UTF-8 (never repaired). The program's print() goes to standard error.
package main

import (
	"bufio"
	"bytes"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"math"
	"os"
	"sort"
	"strconv"
	"strings"
	"unicode/utf8"

	"go.starlark.net/starlark"
	"go.starlark.net/syntax"
)

// ---- types (the problem-record grammar) ----

type kind struct {
	name  string // int float bool string list set map optional tuple
	elems []*kind
}

func parseType(s string) (*kind, error) {
	s = strings.TrimSpace(s)
	switch s {
	case "int", "float", "bool", "string":
		return &kind{name: s}, nil
	}
	for _, p := range []struct{ prefix, name string }{
		{"list<", "list"}, {"set<", "set"}, {"optional<", "optional"}, {"map<string,", "map"}, {"tuple<", "tuple"},
	} {
		if !strings.HasPrefix(s, p.prefix) || !strings.HasSuffix(s, ">") {
			continue
		}
		inner := s[len(p.prefix) : len(s)-1]
		var parts []string
		if p.name == "tuple" {
			depth, start := 0, 0
			for i, c := range inner {
				switch c {
				case '<':
					depth++
				case '>':
					depth--
				case ',':
					if depth == 0 {
						parts = append(parts, inner[start:i])
						start = i + 1
					}
				}
			}
			parts = append(parts, inner[start:])
		} else {
			parts = []string{inner}
		}
		k := &kind{name: p.name}
		for _, part := range parts {
			e, err := parseType(part)
			if err != nil {
				return nil, err
			}
			k.elems = append(k.elems, e)
		}
		return k, nil
	}
	return nil, fmt.Errorf("not a type: %q", s)
}

// ---- arguments: JSON (call inputs) to Starlark values ----

func toStarlark(k *kind, raw json.RawMessage) (starlark.Value, error) {
	dec := json.NewDecoder(bytes.NewReader(raw))
	dec.UseNumber()
	var v any
	if err := dec.Decode(&v); err != nil {
		return nil, err
	}
	return fromJSON(k, v)
}

func fromJSON(k *kind, v any) (starlark.Value, error) {
	bad := fmt.Errorf("argument is not a %s", k.name)
	switch k.name {
	case "int":
		n, ok := v.(json.Number)
		if !ok {
			return nil, bad
		}
		i, err := strconv.ParseInt(string(n), 10, 64)
		if err != nil {
			return nil, err
		}
		return starlark.MakeInt64(i), nil
	case "float":
		n, ok := v.(json.Number)
		if !ok {
			return nil, bad
		}
		f, err := strconv.ParseFloat(string(n), 64)
		if err != nil {
			return nil, err
		}
		return starlark.Float(f), nil
	case "bool":
		b, ok := v.(bool)
		if !ok {
			return nil, bad
		}
		return starlark.Bool(b), nil
	case "string":
		s, ok := v.(string)
		if !ok {
			return nil, bad
		}
		return starlark.String(s), nil
	case "optional":
		if v == nil {
			return starlark.None, nil
		}
		return fromJSON(k.elems[0], v)
	case "map":
		m, ok := v.(map[string]any)
		if !ok {
			return nil, bad
		}
		keys := make([]string, 0, len(m))
		for key := range m {
			keys = append(keys, key)
		}
		sort.Strings(keys)
		d := starlark.NewDict(len(m))
		for _, key := range keys {
			x, err := fromJSON(k.elems[0], m[key])
			if err != nil {
				return nil, err
			}
			if err := d.SetKey(starlark.String(key), x); err != nil {
				return nil, err
			}
		}
		return d, nil
	}
	arr, ok := v.([]any)
	if !ok {
		return nil, bad
	}
	vals := make([]starlark.Value, len(arr))
	for i, x := range arr {
		e := k.elems[0]
		if k.name == "tuple" {
			if len(arr) != len(k.elems) {
				return nil, errors.New("argument tuple has the wrong length")
			}
			e = k.elems[i]
		}
		y, err := fromJSON(e, x)
		if err != nil {
			return nil, err
		}
		vals[i] = y
	}
	switch k.name {
	case "list":
		return starlark.NewList(vals), nil
	case "tuple":
		if len(arr) != len(k.elems) {
			return nil, errors.New("argument tuple has the wrong length")
		}
		return starlark.Tuple(vals), nil
	case "set":
		s := starlark.NewSet(len(vals))
		for _, x := range vals {
			if err := s.Insert(x); err != nil {
				return nil, err
			}
		}
		if s.Len() != len(vals) {
			return nil, errors.New("duplicate set element in an argument")
		}
		return s, nil
	}
	return nil, fmt.Errorf("unknown type %s", k.name)
}

// ---- results: Starlark values to JSON, strictly by the declared type ----

func quote(s string) (string, error) {
	if !utf8.ValidString(s) {
		return "", errors.New("string is not valid UTF-8")
	}
	var b strings.Builder
	b.WriteByte('"')
	for _, r := range s {
		switch {
		case r == '"' || r == '\\':
			b.WriteByte('\\')
			b.WriteRune(r)
		case r < 0x20 || r == 0x7f:
			fmt.Fprintf(&b, "\\u%04x", r)
		default:
			b.WriteRune(r)
		}
	}
	b.WriteByte('"')
	return b.String(), nil
}

func encode(k *kind, v starlark.Value) (string, error) {
	wrong := func() (string, error) {
		return "", fmt.Errorf("returned a %s where the declared type wants %s", v.Type(), k.name)
	}
	switch k.name {
	case "int":
		i, ok := v.(starlark.Int)
		if !ok {
			return wrong()
		}
		n, ok := i.Int64()
		if !ok {
			return "", errors.New("int outside the signed 64-bit range")
		}
		return strconv.FormatInt(n, 10), nil
	case "float":
		f, ok := v.(starlark.Float)
		if !ok {
			return wrong()
		}
		x := float64(f)
		if math.IsNaN(x) || math.IsInf(x, 0) {
			return "", errors.New("float is not finite")
		}
		s := strconv.FormatFloat(x, 'g', -1, 64)
		if !strings.ContainsAny(s, ".e") {
			s += ".0"
		}
		return s, nil
	case "bool":
		b, ok := v.(starlark.Bool)
		if !ok {
			return wrong()
		}
		return strconv.FormatBool(bool(b)), nil
	case "string":
		s, ok := v.(starlark.String)
		if !ok {
			return wrong()
		}
		return quote(string(s))
	case "optional":
		if v == starlark.None {
			return "null", nil
		}
		return encode(k.elems[0], v)
	case "map":
		d, ok := v.(*starlark.Dict)
		if !ok {
			return wrong()
		}
		type entry struct{ key, val string }
		var out []entry
		for _, item := range d.Items() {
			key, ok := item[0].(starlark.String)
			if !ok {
				return "", fmt.Errorf("map key is a %s, not a string", item[0].Type())
			}
			qk, err := quote(string(key))
			if err != nil {
				return "", err
			}
			val, err := encode(k.elems[0], item[1])
			if err != nil {
				return "", err
			}
			out = append(out, entry{qk, val})
		}
		sort.Slice(out, func(i, j int) bool { return out[i].key < out[j].key })
		parts := make([]string, len(out))
		for i, e := range out {
			parts[i] = e.key + ":" + e.val
		}
		return "{" + strings.Join(parts, ",") + "}", nil
	}
	var items []starlark.Value
	switch k.name {
	case "list":
		l, ok := v.(*starlark.List)
		if !ok {
			return wrong()
		}
		for i := 0; i < l.Len(); i++ {
			items = append(items, l.Index(i))
		}
	case "tuple":
		t, ok := v.(starlark.Tuple)
		if !ok {
			return wrong()
		}
		if len(t) != len(k.elems) {
			return "", fmt.Errorf("tuple of length %d where the declared type has %d", len(t), len(k.elems))
		}
		items = t
	case "set":
		s, ok := v.(*starlark.Set)
		if !ok {
			return wrong()
		}
		it := s.Iterate()
		var x starlark.Value
		for it.Next(&x) {
			items = append(items, x)
		}
		it.Done()
	default:
		return "", fmt.Errorf("unknown type %s", k.name)
	}
	parts := make([]string, len(items))
	for i, x := range items {
		e := k.elems[0]
		if k.name == "tuple" {
			e = k.elems[i]
		}
		s, err := encode(e, x)
		if err != nil {
			return "", err
		}
		parts[i] = s
	}
	return "[" + strings.Join(parts, ",") + "]", nil
}

// ---- the calls ----

type function struct {
	name    string
	errors  bool
	returns *kind
	params  []*kind
}

const failedKey = "starfn.failed"

// fail replaces the universal fail for the program: a domain error is a call
// to fail(), recorded on the thread (Starlark has no way to catch it).
func fail(thread *starlark.Thread, b *starlark.Builtin, args starlark.Tuple, kwargs []starlark.Tuple) (starlark.Value, error) {
	sep := " "
	if err := starlark.UnpackArgs("fail", nil, kwargs, "sep?", &sep); err != nil {
		return nil, err
	}
	thread.SetLocal(failedKey, true)
	parts := make([]string, len(args))
	for i, a := range args {
		if s, ok := starlark.AsString(a); ok {
			parts[i] = s
		} else {
			parts[i] = a.String()
		}
	}
	return nil, errors.New("fail: " + strings.Join(parts, sep))
}

func outcome(fn *function, g starlark.StringDict, args starlark.Tuple, stderr io.Writer) string {
	x := func(why string) string {
		q, _ := quote(strings.ToValidUTF8(why, "?"))
		return `{"x":` + q + `}`
	}
	callee, ok := g[fn.name]
	if !ok {
		return x("solution.star defines no function " + fn.name)
	}
	if _, ok := callee.(*starlark.Function); !ok {
		return x(fn.name + " is not a function")
	}
	thread := &starlark.Thread{Name: fn.name, Print: func(_ *starlark.Thread, msg string) {
		fmt.Fprintln(stderr, msg)
	}}
	result, err := starlark.Call(thread, callee, args, nil)
	if err != nil {
		if failed, _ := thread.Local(failedKey).(bool); failed && fn.errors {
			return `{"e":1}`
		}
		return x(err.Error())
	}
	s, err := encode(fn.returns, result)
	if err != nil {
		return x(err.Error())
	}
	return `{"v":` + s + `}`
}

func run(solution, calls string, stdout, stderr io.Writer) error {
	data, err := os.ReadFile(calls)
	if err != nil {
		return err
	}
	var fns []*function
	type call struct {
		id   string
		fn   int
		args json.RawMessage
	}
	var cases []call
	for _, line := range strings.Split(string(data), "\n") {
		if line == "" || strings.HasPrefix(line, "#") {
			continue
		}
		cols := strings.Split(line, "\t")
		switch {
		case cols[0] == "f" && len(cols) >= 4:
			ret, err := parseType(cols[3])
			if err != nil {
				return err
			}
			fn := &function{name: cols[1], errors: cols[2] == "1", returns: ret}
			for _, p := range cols[4:] {
				t, err := parseType(p)
				if err != nil {
					return err
				}
				fn.params = append(fn.params, t)
			}
			fns = append(fns, fn)
		case cols[0] == "c" && len(cols) == 4:
			i, err := strconv.Atoi(cols[2])
			if err != nil || i < 0 || i >= len(fns) {
				return fmt.Errorf("bad function index in %q", line)
			}
			cases = append(cases, call{cols[1], i, json.RawMessage(cols[3])})
		default:
			return fmt.Errorf("bad calls line %q", line)
		}
	}
	out := bufio.NewWriter(stdout)
	defer out.Flush()
	thread := &starlark.Thread{Name: "load", Print: func(_ *starlark.Thread, msg string) {
		fmt.Fprintln(stderr, msg)
	}}
	opts := &syntax.FileOptions{While: true, Recursion: true, TopLevelControl: true, GlobalReassign: true, Set: true}
	pre := starlark.StringDict{"fail": starlark.NewBuiltin("fail", fail)}
	g, err := starlark.ExecFileOptions(opts, thread, solution, nil, pre)
	if err != nil {
		return fmt.Errorf("loading %s: %w", solution, err)
	}
	for _, c := range cases {
		fn := fns[c.fn]
		var raw []json.RawMessage
		if err := json.Unmarshal(c.args, &raw); err != nil || len(raw) != len(fn.params) {
			return fmt.Errorf("case %s: bad arguments", c.id)
		}
		args := make(starlark.Tuple, len(raw))
		for i, a := range raw {
			v, err := toStarlark(fn.params[i], a)
			if err != nil {
				return fmt.Errorf("case %s: argument %d: %w", c.id, i+1, err)
			}
			args[i] = v
		}
		fmt.Fprintf(out, "@@case %s %s\n", c.id, outcome(fn, g, args, stderr))
		if err := out.Flush(); err != nil {
			return err
		}
	}
	return nil
}

func main() {
	if len(os.Args) != 3 {
		fmt.Fprintln(os.Stderr, "usage: starfn SOLUTION CALLS")
		os.Exit(2)
	}
	if err := run(os.Args[1], os.Args[2], os.Stdout, os.Stderr); err != nil {
		var e *starlark.EvalError
		if errors.As(err, &e) {
			fmt.Fprintln(os.Stderr, err.Error()+"\n"+e.Backtrace())
		} else {
			fmt.Fprintln(os.Stderr, err)
		}
		os.Exit(1)
	}
}
