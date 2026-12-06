// canary: sprint-corpus-79358342-9053-4be8-984b-8b2d7552732a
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

	p "exercism.local/task614"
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
		v := p.CummulativeSum([][]int{[]int{1, 3}, []int{5, 6, 7}, []int{2, 6}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.CummulativeSum([][]int{[]int{2, 4}, []int{6, 7, 8}, []int{3, 7}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.CummulativeSum([][]int{[]int{3, 5}, []int{7, 8, 9}, []int{4, 8}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.CummulativeSum([][]int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.CummulativeSum([][]int{[]int{10, -5}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.CummulativeSum([][]int{[]int{1, 2, 3}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.CummulativeSum([][]int{[]int{180, -2}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.CummulativeSum([][]int{[]int{180, 7, -2}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.CummulativeSum([][]int{[]int{3, 5, -2, -4, 6}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.CummulativeSum([][]int{[]int{10, -5}, []int{7, -2}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.CummulativeSum([][]int{[]int{3, 5, -2, -4, 6, -4}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.CummulativeSum([][]int{[]int{10, -4}, []int{7, -2, 7}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.CummulativeSum([][]int{[]int{7, 9, 9}, []int{1, 2, 3, 1}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.CummulativeSum([][]int{[]int{4, 5, 6}, []int{7, 8, 9, 9}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.CummulativeSum([][]int{[]int{180, -2}, []int{180, -2}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.CummulativeSum([][]int{[]int{0, 0, 0, 0}, []int{0, 0, 0, 0, 0}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.CummulativeSum([][]int{[]int{7, 9, 9, 9, 9}, []int{7, 8, 9, 9}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.CummulativeSum([][]int{[]int{10, -5}, []int{7, -2}, []int{7, -2}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.CummulativeSum([][]int{[]int{10, -4}, []int{10}, []int{7, -2, 7}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.CummulativeSum([][]int{[]int{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.CummulativeSum([][]int{[]int{3, 5, -2, -4, 6}, []int{-1, 2, -3}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.CummulativeSum([][]int{[]int{1, 2, 3, 3, 5, 6, 7, 8, 9, 10}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.CummulativeSum([][]int{[]int{10, -5}, []int{-3, -8, 2}, []int{7, -2}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.CummulativeSum([][]int{[]int{1, 2, 3}, []int{4, 5, 6}, []int{7, 8, 9}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.CummulativeSum([][]int{[]int{-1, 7, 8, -2}, []int{-1, 7, 8, -2}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.CummulativeSum([][]int{[]int{10, -5}, []int{7, 140}, []int{10, -5}})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.CummulativeSum([][]int{[]int{10, -4}, []int{}, []int{7, -2, 7}, []int{10}})
		return `{"v":` + enc0(v) + "}"
	})
}
