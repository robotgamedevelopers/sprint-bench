// canary: sprint-corpus-c2ab141b-8cae-4511-909c-8133f2b482c3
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

	p "exercism.local/task782"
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
		v := p.OddLengthSum([]int{1, 2, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.OddLengthSum([]int{1, 2, 1, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.OddLengthSum([]int{1, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.OddLengthSum([]int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.OddLengthSum([]int{4, 3, 1, 9, 7, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.OddLengthSum([]int{4, 3, 2, 1, 9, 10, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.OddLengthSum([]int{4, 3, 2, 9, 10, 7, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.OddLengthSum([]int{8, 4, 3, 2, 1, 9, 7, -60})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.OddLengthSum([]int{4, 3, 2, 1, 9, 10, 7, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.OddLengthSum([]int{4, 3, 2, 1, 9, 10, 7, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.OddLengthSum([]int{0, 9, 5, 10, 9, 4, 2, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.OddLengthSum([]int{-60, 3, 2, 1, 9, 10, 7, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.OddLengthSum([]int{4, 3, 2, 1, 9, 10, -2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.OddLengthSum([]int{-2, 0, 21, -9, -7, -60})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.OddLengthSum([]int{8, 4, 3, 2, 1, 9, 10, 7, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.OddLengthSum([]int{8, 4, 3, 2, 1, 8, 10, 7, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.OddLengthSum([]int{4, 3, 2, 5, 9, 10, -20, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.OddLengthSum([]int{0, 9, 5, 9, 4, 2, 3, -3, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.OddLengthSum([]int{4, -50, 2, 1, 9, 9, 7, 9, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.OddLengthSum([]int{4, 3, 2, 1, 9, 10, 10, 7, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.OddLengthSum([]int{0, -1, 5, 10, -3, 2, 8, -6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.OddLengthSum([]int{-20, -3, -40, -50, -60})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.OddLengthSum([]int{4, 3, -2, 2, 1, 9, 10, 7, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.OddLengthSum([]int{-60, 3, 2, 1, 9, 10, -2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.OddLengthSum([]int{4, -50, 2, 1, 9, 10, 7, 9, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.OddLengthSum([]int{-20, -4, -40, -50, -60})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.OddLengthSum([]int{0, 5, 10, -3, 2, 8, 9, -6, 4})
		return `{"v":` + enc0(v) + "}"
	})
}
