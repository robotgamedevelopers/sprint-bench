// canary: sprint-corpus-12619b70-049e-45c4-9d2e-3a6d5cb37ae7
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

	p "exercism.local/cyclicspectrumidentifiability"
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

func main() {
	os.Stdout = os.Stderr
	one("one", func() string {
		v := p.CyclicFibers(2, []int{1, 1, 1, 0})
		return `{"v":` + enc0(v) + "}"
	})
	one("several", func() string {
		v := p.CyclicFibers(1, []int{3, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("inconsistent", func() string {
		v := p.CyclicFibers(2, []int{1, 1, 0, 2})
		return `{"v":` + enc0(v) + "}"
	})
}
