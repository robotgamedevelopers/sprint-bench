// canary: sprint-corpus-d6bc5e17-23d0-46d9-9f38-1f0d42d224f2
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

	p "exercism.local/task35"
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
		v := p.MaxElement([]int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.MaxElement([]int{5, 3, -5, 2, -3, 3, 9, 0, 124, 1, -10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.MaxElement([]int{99})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.MaxElement([]int{0, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.MaxElement([]int{100})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.MaxElement([]int{101})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.MaxElement([]int{1, 1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.MaxElement([]int{0, 1, 0})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.MaxElement([]int{0, 0, 0, 0})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.MaxElement([]int{1, 1, 1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.MaxElement([]int{-2, -3, 0})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.MaxElement([]int{2, 2, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.MaxElement([]int{1, -1000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.MaxElement([]int{49, 100})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.MaxElement([]int{100, 100})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.MaxElement([]int{-1, -4, -5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.MaxElement([]int{2, 2, 2, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.MaxElement([]int{-1000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.MaxElement([]int{3, 2, 2, 2, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.MaxElement([]int{-1001})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.MaxElement([]int{8, 7, 6, 5, 4, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.MaxElement([]int{2, 2, 2, 1, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.MaxElement([]int{8, 6, 6, 4, 6, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.MaxElement([]int{2, 2, 2, 2, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.MaxElement([]int{2, 1, 3, 2, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.MaxElement([]int{3, 2, 2, 2, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
}
