// canary: sprint-corpus-65103cc8-1f86-4279-9d52-5c7e51596650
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

	p "exercism.local/task439"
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
		v := p.MultipleToSingle([]int{11, 33, 50})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.MultipleToSingle([]int{-1, 2, 3, 4, 5, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.MultipleToSingle([]int{10, 15, 20, 25})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.MultipleToSingle([]int{999999, 100000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.MultipleToSingle([]int{999999, 8, 100000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.MultipleToSingle([]int{1000000, 999999, 100000})
		return `{"v":` + enc0(v) + "}"
	})
}
