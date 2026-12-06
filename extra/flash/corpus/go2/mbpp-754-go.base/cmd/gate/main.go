// canary: sprint-corpus-282396d3-8d4e-4341-9087-baca8ff02cc3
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

	p "exercism.local/task754"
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
		v := p.ExtractIndexList([]int{1, 1, 3, 4, 5, 6, 7}, []int{0, 1, 2, 3, 4, 5, 7}, []int{0, 1, 2, 3, 4, 5, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.ExtractIndexList([]int{1, 1, 3, 4, 5, 6, 7}, []int{0, 1, 2, 3, 4, 6, 5}, []int{0, 1, 2, 3, 4, 6, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.ExtractIndexList([]int{1, 1, 3, 4, 6, 5, 6}, []int{0, 1, 2, 3, 4, 5, 7}, []int{0, 1, 2, 3, 4, 5, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.ExtractIndexList([]int{1, 2, 3, 4, 6, 6, 6}, []int{0, 1, 2, 3, 4, 5, 7}, []int{0, 1, 2, 3, 4, 5, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.ExtractIndexList([]int{}, []int{}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.ExtractIndexList([]int{10, 30}, []int{0, 10}, []int{0, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.ExtractIndexList([]int{1, 2, 3}, []int{3, 2, 3}, []int{3, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.ExtractIndexList([]int{1, 2, 3}, []int{1, 3, 3}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.ExtractIndexList([]int{1, 2, 3}, []int{1, 2, 3}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.ExtractIndexList([]int{10, 20, 30}, []int{0, 10}, []int{10, 15, 20})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.ExtractIndexList([]int{10, 20}, []int{10, 20}, []int{10, 20})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.ExtractIndexList([]int{2, 3, 4, 5}, []int{9, 8, 7, 6, 5}, []int{6, 7, 8})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.ExtractIndexList([]int{10, 20, 30}, []int{0, 5, 10}, []int{10, 15, 20})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.ExtractIndexList([]int{10, 20, 30}, []int{0, 5, 10}, []int{10, 20, 30})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.ExtractIndexList([]int{1, 2, 4, 5}, []int{1, 2, 4, 5}, []int{9, 8, 7, 6, 5, 9})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.ExtractIndexList([]int{2, 3, 4, 5}, []int{2, 3, 4, 5}, []int{9, 8, 7, 6, 5, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.ExtractIndexList([]int{2, 3, 4, 5}, []int{9, 8, 7, 6, 5, 6}, []int{2, 3, 4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.ExtractIndexList([]int{-20, 20, 30}, []int{5, 10, 10}, []int{-20, 20, 30})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.ExtractIndexList([]int{1, 2, 3, 4, 5}, []int{8, 7, 6, 5}, []int{6, 7, 8, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.ExtractIndexList([]int{10, 20, 30}, []int{0, 5, 10, 10}, []int{0, 5, 10, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.ExtractIndexList([]int{1, 2, 4, 5}, []int{1, 2, 4, 5}, []int{9, 8, 7, 6, 5, 9, 9})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.ExtractIndexList([]int{1, 2, 3, 4, 5}, []int{9, 8, 7, 6, 5}, []int{6, 7, 8, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.ExtractIndexList([]int{10, 20, 31}, []int{0, 5, 10}, []int{10, 15, 15, 20, 20})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.ExtractIndexList([]int{10, 20, 30}, []int{0, 5, 10, 10}, []int{10, 19, 15, 20})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.ExtractIndexList([]int{1, 2, 3, 4, 5}, []int{6, 7, 8, 9, 10}, []int{9, 8, 7, 6, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.ExtractIndexList([]int{2, 3, 4, 5, 3}, []int{9, 8, 7, 6, 5, 6}, []int{2, 3, 4, 5, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.ExtractIndexList([]int{2, 6, 8, 7, 8}, []int{2, 6, 8, 7, 8}, []int{9, 8, 7, 6, -54})
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.ExtractIndexList([]int{10, 10, 20, 30}, []int{10, 15, 15}, []int{10, 15, 15})
		return `{"v":` + enc0(v) + "}"
	})
}
