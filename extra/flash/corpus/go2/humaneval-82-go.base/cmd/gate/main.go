// canary: sprint-corpus-15cfa8f7-62f7-4ac0-9fec-4c46b54744f8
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

	p "exercism.local/task82"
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
		v := p.PrimeLength("Hello")
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.PrimeLength("abcdcba")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.PrimeLength("kittens")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.PrimeLength("orange")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.PrimeLength("wow")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.PrimeLength("world")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.PrimeLength("MadaM")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.PrimeLength("Wow")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.PrimeLength("")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.PrimeLength("HI")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.PrimeLength("go")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.PrimeLength("gogo")
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.PrimeLength("aaaaaaaaaaaaaaa")
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.PrimeLength("Madam")
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.PrimeLength("M")
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.PrimeLength("0")
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.PrimeLength("a")
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.PrimeLength("ab")
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.PrimeLength("Z")
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.PrimeLength("pZ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.PrimeLength("aa")
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.PrimeLength("p")
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.PrimeLength("x")
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.PrimeLength("dD")
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.PrimeLength("ss")
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.PrimeLength("he")
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.PrimeLength("C")
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.PrimeLength("W")
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.PrimeLength("is")
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.PrimeLength("qu")
		return `{"v":` + enc0(v) + "}"
	})
	one("p030", func() string {
		v := p.PrimeLength("cO")
		return `{"v":` + enc0(v) + "}"
	})
	one("p031", func() string {
		v := p.PrimeLength("b")
		return `{"v":` + enc0(v) + "}"
	})
	one("p032", func() string {
		v := p.PrimeLength("eD")
		return `{"v":` + enc0(v) + "}"
	})
	one("p033", func() string {
		v := p.PrimeLength(" ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p034", func() string {
		v := p.PrimeLength("A")
		return `{"v":` + enc0(v) + "}"
	})
	one("p035", func() string {
		v := p.PrimeLength("g")
		return `{"v":` + enc0(v) + "}"
	})
	one("p036", func() string {
		v := p.PrimeLength("y")
		return `{"v":` + enc0(v) + "}"
	})
	one("p037", func() string {
		v := p.PrimeLength("ma")
		return `{"v":` + enc0(v) + "}"
	})
	one("p038", func() string {
		v := p.PrimeLength("i")
		return `{"v":` + enc0(v) + "}"
	})
	one("p039", func() string {
		v := p.PrimeLength("ii")
		return `{"v":` + enc0(v) + "}"
	})
}
