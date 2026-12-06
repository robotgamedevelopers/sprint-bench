// canary: sprint-corpus-a7330d71-86ee-43d3-98df-4f4b9878c72c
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

	p "exercism.local/task90"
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
		v := p.LenLog([]string{"python", "PHP", "bigdata"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.LenLog([]string{"a", "ab", "abc"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.LenLog([]string{"small", "big", "tall"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.LenLog([]string{"Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.LenLog([]string{"Longest", "length"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.LenLog([]string{"Longest", "word", "length"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.LenLog([]string{"Longest", "length", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.LenLog([]string{"Lot", "word", "length", "word"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.LenLog([]string{"leth", "LongestThis", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.LenLog([]string{"Longest", "word", "length", "word"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.LenLog([]string{"length", "LongestThis", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.LenLog([]string{"Longest", "word", "length", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.LenLog([]string{"LLot", "word", "length", "word", "word"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.LenLog([]string{"LLot", "word", "length", "word", "panda"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.LenLog([]string{"Longest", "Lonngest", "length", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.LenLog([]string{"Lonpgest", "monkey", "", "length", "length"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.LenLog([]string{"fox", "LongestThis", "Longsest", "example"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.LenLog([]string{"zera", "Lot", "word", "length", "word", "zera"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.LenLog([]string{"lgth", "Longest", "length", "Longest", "length"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.LenLog([]string{"Longest", "word", "length", "Longest", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.LenLog([]string{"leth", "LongestThis", "leelephantth", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.LenLog([]string{"lgth", "Longest", "length", "Longest", "length", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.LenLog([]string{"This", "is", "", "a", "complex", "example", "to", "test", "the"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.LenLog([]string{"Longest", "word", "Lonpgest", "length", "Longest", "Longest"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.LenLog([]string{"This", "a", "example", "to", "test", "thte", "function", "a", "a"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.LenLog([]string{"is", "a", "complex", "", "to", "test", "the", "function", "a", "a"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.LenLog([]string{"is", "a", "complex", "word", "to", "test", "the", "function", "a", "a"})
		return `{"v":` + enc0(v) + "}"
	})
}
