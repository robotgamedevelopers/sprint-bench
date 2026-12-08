// canary: sprint-corpus-36f8008f-d34b-4548-9bfb-582fdccdc969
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

	p "exercism.local/task42"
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

func enc1(v int) string {
	return strconv.FormatInt(int64(v), 10)
}
func enc0(v []int) string {
	parts := make([]string, len(v))
	for i, x := range v {
		parts[i] = enc1(x)
	}
	return "[" + strings.Join(parts, ",") + "]"
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.IncrList([]int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.IncrList([]int{3, 2, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.IncrList([]int{5, 2, 5, 2, 3, 3, 9, 0, 123})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.IncrList([]int{7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.IncrList([]int{0})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.IncrList([]int{-5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.IncrList([]int{7, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.IncrList([]int{7, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.IncrList([]int{8, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.IncrList([]int{3, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.IncrList([]int{6, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.IncrList([]int{0, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.IncrList([]int{-2, -1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.IncrList([]int{7, 6, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.IncrList([]int{7, 8, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.IncrList([]int{9999, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.IncrList([]int{0, 0, 0, 0})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.IncrList([]int{2, 2, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.IncrList([]int{1, 0, 0, 0})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.IncrList([]int{1, 1, 0, 0})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.IncrList([]int{7, 6, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.IncrList([]int{6, 6, 7, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.IncrList([]int{80000, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.IncrList([]int{7, 7, 7, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.IncrList([]int{-10, 0, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.IncrList([]int{2, -1, 500})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.IncrList([]int{-1, -5, -5})
		return `{"v":` + enc0(v) + "}"
	})
}
