// canary: sprint-corpus-c79e96d3-58c8-4c09-9bc4-3b2a98a76051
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

	p "exercism.local/task134"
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
		v := p.CheckIfLastCharIsALetter("apple")
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.CheckIfLastCharIsALetter("apple pi e")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.CheckIfLastCharIsALetter("eeeee")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.CheckIfLastCharIsALetter("A")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.CheckIfLastCharIsALetter("Pumpkin pie ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.CheckIfLastCharIsALetter("Pumpkin pie 1")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.CheckIfLastCharIsALetter("")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.CheckIfLastCharIsALetter("eeeee e ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.CheckIfLastCharIsALetter("apple pie")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.CheckIfLastCharIsALetter("apple pi e ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.CheckIfLastCharIsALetter("p")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.CheckIfLastCharIsALetter("a")
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.CheckIfLastCharIsALetter("n")
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.CheckIfLastCharIsALetter("d")
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.CheckIfLastCharIsALetter("t")
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.CheckIfLastCharIsALetter("i")
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.CheckIfLastCharIsALetter("Z")
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.CheckIfLastCharIsALetter("e")
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.CheckIfLastCharIsALetter("!")
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.CheckIfLastCharIsALetter(".")
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.CheckIfLastCharIsALetter(" ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.CheckIfLastCharIsALetter("1")
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.CheckIfLastCharIsALetter("12")
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.CheckIfLastCharIsALetter("21")
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.CheckIfLastCharIsALetter("pi")
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.CheckIfLastCharIsALetter("ap")
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.CheckIfLastCharIsALetter("ff")
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.CheckIfLastCharIsALetter("or")
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.CheckIfLastCharIsALetter("ee")
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.CheckIfLastCharIsALetter("jl")
		return `{"v":` + enc0(v) + "}"
	})
	one("p030", func() string {
		v := p.CheckIfLastCharIsALetter("id")
		return `{"v":` + enc0(v) + "}"
	})
	one("p031", func() string {
		v := p.CheckIfLastCharIsALetter("it")
		return `{"v":` + enc0(v) + "}"
	})
	one("p032", func() string {
		v := p.CheckIfLastCharIsALetter("t?")
		return `{"v":` + enc0(v) + "}"
	})
	one("p033", func() string {
		v := p.CheckIfLastCharIsALetter("pp")
		return `{"v":` + enc0(v) + "}"
	})
}
