// canary: sprint-corpus-9dd17f08-3a09-4966-9635-1b805c5f5972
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

	p "exercism.local/task140"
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

func enc0(v string) string {
	return quoteString(v)
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.FixSpaces("Example")
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.FixSpaces("Mudasir Hanif ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.FixSpaces("Yellow Yellow  Dirty  Fellow")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.FixSpaces("Exa   mple")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.FixSpaces("   Exa 1 2 2 mple")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.FixSpaces("")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.FixSpaces("2")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.FixSpaces("1")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.FixSpaces("E")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.FixSpaces("R")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.FixSpaces("s")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.FixSpaces("3")
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.FixSpaces("h")
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.FixSpaces("T")
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.FixSpaces("n")
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.FixSpaces(" ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.FixSpaces("m")
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.FixSpaces("e")
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.FixSpaces("a")
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.FixSpaces("in")
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.FixSpaces("   ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.FixSpaces("gs")
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.FixSpaces("  ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.FixSpaces("11")
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.FixSpaces("wo")
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.FixSpaces("hh")
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.FixSpaces("hs")
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.FixSpaces("-E")
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.FixSpaces("ss")
		return `{"v":` + enc0(v) + "}"
	})
}
