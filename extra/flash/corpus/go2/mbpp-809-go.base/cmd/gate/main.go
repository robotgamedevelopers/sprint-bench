// canary: sprint-corpus-54d2f3a1-aa1c-4469-98e6-55706f64971c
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

	p "exercism.local/task809"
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
		v := p.CheckSmaller([]int{1, 2, 3}, []int{2, 3, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.CheckSmaller([]int{4, 5, 6}, []int{3, 4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.CheckSmaller([]int{11, 12, 13}, []int{10, 11, 12})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.CheckSmaller([]int{}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.CheckSmaller([]int{2, 3}, []int{2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.CheckSmaller([]int{1, 2, 3}, []int{4, 5, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.CheckSmaller([]int{1, 2, 3}, []int{3, 2, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.CheckSmaller([]int{1, 2, 3}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.CheckSmaller([]int{4, 5, 6}, []int{4, 5, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.CheckSmaller([]int{4, 5, 6}, []int{5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.CheckSmaller([]int{1, 2, 3}, []int{2, 1, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.CheckSmaller([]int{4, 5, 6}, []int{6, 4, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.CheckSmaller([]int{4, 5, 7}, []int{5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.CheckSmaller([]int{2, 1, 4}, []int{2, 1, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.CheckSmaller([]int{5, 6, 6}, []int{5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.CheckSmaller([]int{4, 6, 6}, []int{4, 6, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.CheckSmaller([]int{5, 6, 7}, []int{5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.CheckSmaller([]int{4, 5, 5}, []int{5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.CheckSmaller([]int{1, 99, 3}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.CheckSmaller([]int{1, -5, 3}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.CheckSmaller([]int{1, 2, -6}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.CheckSmaller([]int{4, 6, 6}, []int{15, 6, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.CheckSmaller([]int{2, 1, 4}, []int{2, 1, 99})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.CheckSmaller([]int{-5, 5, 6}, []int{5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.CheckSmaller([]int{6, 7, 7}, []int{-11, 6, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.CheckSmaller([]int{1, -4, 3}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.CheckSmaller([]int{-40, 5, 7}, []int{5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
}
