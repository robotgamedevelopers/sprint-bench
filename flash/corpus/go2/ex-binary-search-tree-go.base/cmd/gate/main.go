// canary: sprint-corpus-7c820d5f-fd64-44f2-969a-60dbc15bb9ee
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

	p "exercism.local/binarysearchtree"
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

func enc0(v string) string {
	return quoteString(v)
}
func enc2(v int) string {
	return strconv.FormatInt(int64(v), 10)
}
func enc1(v []int) string {
	parts := make([]string, len(v))
	for i, x := range v {
		parts[i] = enc2(x)
	}
	return "[" + strings.Join(parts, ",") + "]"
}

func main() {
	os.Stdout = os.Stderr
	one("p001", func() string {
		v := p.TreeShape([]int{4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.TreeShape([]int{4, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.TreeShape([]int{4, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.TreeShape([]int{4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.TreeShape([]int{4, 2, 6, 1, 3, 5, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.SortedData([]int{2})
		return `{"v":` + enc1(v) + "}"
	})
	one("p007", func() string {
		v := p.SortedData([]int{2, 1})
		return `{"v":` + enc1(v) + "}"
	})
	one("p008", func() string {
		v := p.SortedData([]int{2, 2})
		return `{"v":` + enc1(v) + "}"
	})
	one("p009", func() string {
		v := p.SortedData([]int{2, 3})
		return `{"v":` + enc1(v) + "}"
	})
	one("p010", func() string {
		v := p.SortedData([]int{2, 1, 3, 6, 7, 5})
		return `{"v":` + enc1(v) + "}"
	})
}
