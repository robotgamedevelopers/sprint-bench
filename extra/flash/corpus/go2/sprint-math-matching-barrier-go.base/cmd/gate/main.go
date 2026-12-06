// canary: sprint-corpus-a649d4b0-2ced-41d6-96fd-7c2d1191c791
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

	p "exercism.local/matchingbarrier"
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
		v := p.CertifyMatching(4, []int{0, 1, 1, 2, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.CertifyMatching(4, []int{0, 1, 0, 2, 0, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.CertifyMatching(6, []int{0, 1, 1, 2, 0, 2, 0, 3, 0, 4, 0, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.CertifyMatching(1, []int{})
		return `{"v":` + enc0(v) + "}"
	})
}
