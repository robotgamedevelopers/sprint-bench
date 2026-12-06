// canary: sprint-corpus-f00d95df-9d56-414b-9413-48458e7ec571
// The gate driver: calls the package's functions with each case and prints the raw result;
// tests/check.py judges. Do not edit.
package main

import (
	"encoding/json"
	"fmt"
	"math"
	"os"
	"sort"
	"strconv"
	"strings"
	"unicode/utf8"

	p "exercism.local/task454"
)

var (
	_ = math.IsNaN
	_ = sort.Strings
	_ = strconv.Itoa
	_ = strings.Join
)

var out = os.Stdout

func quoteString(value string) string {
	if !utf8.ValidString(value) {
		panic("invalid UTF-8 in returned string")
	}
	encoded, _ := json.Marshal(value)
	return string(encoded)
}

func ptr[T any](v T) *T { return &v }

var _ = ptr[int]

func one(id string, f func() string) {
	res := func() (s string) {
		defer func() {
			if r := recover(); r != nil {
				b, _ := json.Marshal(fmt.Sprint(r))
				s = `{"x":` + string(b) + "}"
			}
		}()
		return f()
	}()
	fmt.Fprintf(out, "@@case %s %s\n", id, res)
}

func enc0(v bool) string {
	return strconv.FormatBool(v)
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.TextMatchWordz("pythonz.")
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.TextMatchWordz("xyz.")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.TextMatchWordz("  lang  .")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.TextMatchWordz("")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.TextMatchWordz("z")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.TextMatchWordz("x")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.TextMatchWordz("*z")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.TextMatchWordz("n")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.TextMatchWordz("*")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.TextMatchWordz("xz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.TextMatchWordz("zz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.TextMatchWordz("l")
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.TextMatchWordz("*z@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.TextMatchWordz("**z")
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.TextMatchWordz("*@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.TextMatchWordz("*zz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.TextMatchWordz("zzz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.TextMatchWordz("**z@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.TextMatchWordz("z*z@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.TextMatchWordz("*@@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.TextMatchWordz("z x z")
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.TextMatchWordz("**zz@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.TextMatchWordz("***z@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.TextMatchWordz("z*zz@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.TextMatchWordz("*@*z@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.TextMatchWordz("***@")
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.TextMatchWordz("z**z@")
		return `{"v":` + enc0(v) + "}"
	})
}
