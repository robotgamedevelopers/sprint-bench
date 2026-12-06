// canary: sprint-corpus-eefb5eba-3203-4ac5-9dbb-ca1426defe42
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

	p "exercism.local/task126"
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
		v := p.IsSorted([]int{5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.IsSorted([]int{1, 2, 3, 4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.IsSorted([]int{1, 3, 2, 4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.IsSorted([]int{1, 2, 3, 4, 5, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.IsSorted([]int{1, 2, 3, 4, 5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.IsSorted([]int{1, 3, 2, 4, 5, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.IsSorted([]int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.IsSorted([]int{1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.IsSorted([]int{3, 2, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.IsSorted([]int{1, 2, 2, 2, 3, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.IsSorted([]int{1, 2, 3, 3, 3, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.IsSorted([]int{1, 2, 2, 3, 3, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.IsSorted([]int{1, 2, 3, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.IsSorted([]int{2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.IsSorted([]int{0, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.IsSorted([]int{1, 9})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.IsSorted([]int{1, 8})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.IsSorted([]int{1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.IsSorted([]int{1, 4, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.IsSorted([]int{1, 1, 9})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.IsSorted([]int{0, 2, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.IsSorted([]int{1, 3, 9})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.IsSorted([]int{0, 0, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.IsSorted([]int{4, 3, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.IsSorted([]int{5, 3, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.IsSorted([]int{0, 3, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.IsSorted([]int{1, 6, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.IsSorted([]int{1, 7, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.IsSorted([]int{0, 2, 3, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.IsSorted([]int{0, 2, 4, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p030", func() string {
		v := p.IsSorted([]int{1, 1, 2, 9})
		return `{"v":` + enc0(v) + "}"
	})
	one("p031", func() string {
		v := p.IsSorted([]int{0, 1, 4, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p032", func() string {
		v := p.IsSorted([]int{0, 0, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p033", func() string {
		v := p.IsSorted([]int{10, 8, 9})
		return `{"v":` + enc0(v) + "}"
	})
	one("p034", func() string {
		v := p.IsSorted([]int{4, 3, 2, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p035", func() string {
		v := p.IsSorted([]int{4, 1, 3, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p036", func() string {
		v := p.IsSorted([]int{1, 0, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
}
