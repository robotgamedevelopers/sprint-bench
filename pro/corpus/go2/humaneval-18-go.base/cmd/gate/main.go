// canary: sprint-corpus-85c83d03-ab18-4bfe-999e-d4309208b721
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

	p "exercism.local/task18"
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

func enc0(v int) string {
	return strconv.FormatInt(int64(v), 10)
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.HowManyTimes("", "x")
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.HowManyTimes("xyxyxyx", "x")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.HowManyTimes("cacacacac", "cac")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.HowManyTimes("john doe", "john")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.HowManyTimes("e", "e")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.HowManyTimes("b", "b")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.HowManyTimes("x", "x")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.HowManyTimes("x", "y")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.HowManyTimes(" ", " ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.HowManyTimes("p", "p")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.HowManyTimes("", "xyz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.HowManyTimes("o", "of")
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.HowManyTimes("bb", "bb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.HowManyTimes("zz", "zz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.HowManyTimes("eg", "eg")
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.HowManyTimes("zzz", "z")
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.HowManyTimes("ap", "of")
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.HowManyTimes("c", "cac")
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.HowManyTimes("b", "cac")
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.HowManyTimes("ba", "ba")
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.HowManyTimes("dol", "a")
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.HowManyTimes("AA", "AA")
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.HowManyTimes("ab", "ba")
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.HowManyTimes("ap", "ap")
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.HowManyTimes("of", "of")
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.HowManyTimes("ba", "of")
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.HowManyTimes("ba", "an")
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.HowManyTimes("an", "an")
		return `{"v":` + enc0(v) + "}"
	})
}
