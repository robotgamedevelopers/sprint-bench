// canary: sprint-corpus-8e6e0f37-265c-424e-9fc1-9e780dd59b2e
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

	p "exercism.local/bottleneckshipment"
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
		v := p.Dispatch([]int{1, 1, 2, 2, 0, 2, 0, 2, 0, 0, 2, 7, 0, 0, 2, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.Dispatch([]int{1, 1, 0, 1, 0, 1, 0, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.Dispatch([]int{2, 2, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 0, 0, 1, 1, 1, 0, 1, 2, 0, 1, 1, 5})
		return `{"v":` + enc0(v) + "}"
	})
}
