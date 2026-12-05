// canary: sprint-corpus-6f9f725b-0a92-45f4-9361-37aa33a22948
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

	p "exercism.local/basicsmonitorrush"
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
	one("p001", func() string {
		v := p.AllocateCubicles([]int{65, 1, 56})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.AllocateCubicles([]int{5, 6, 18, 56, 18, 8, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.AllocateCubicles([]int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.AllocateCubicles([]int{5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.AllocateCubicles([]int{3, 3, 3, 3, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.AllocateCubicles([]int{3, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.AllocateCubicles([]int{5, 5, 6, 18, 56, 18, 8, 1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.AllocateCubicles([]int{5, 6, 18, 56, 18, 8, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.AllocateCubicles([]int{52, 7, 26, 29, 54, 17, 22, 29, 29, 36, 2, 31, 44, 25, 47, 30, 44, 47, 59, 30})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.AllocateCubicles([]int{38, 21, 19, 2, 25, 62, 40, 50, 12, 8, 33, 47, 5, 37, 59, 30, 60, 4, 35, 63, 7, 53, 13, 24, 16, 6, 10, 11, 20, 18, 43, 46, 32, 9, 26, 36, 28, 44, 65, 45, 56, 15, 58, 49, 51, 3, 22, 39, 31, 52})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.AllocateCubicles([]int{5, 17, 23, 3, 18, 43, 59, 62, 13, 48, 54, 40, 21, 18, 2, 7, 21, 35, 13, 27, 42, 21, 38, 13, 60, 13, 65, 52, 38, 14, 59, 63, 51, 4, 31, 13, 19, 42, 27, 65, 1, 34, 32, 46, 13, 4, 29, 46, 11, 56})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.AllocateCubicles([]int{21, 12, 54, 50, 51, 4, 9, 7, 4, 11, 33, 35, 42, 56, 4, 43, 42, 33, 64, 55, 55, 3, 5, 8, 53, 44, 3, 2, 49, 1, 23, 65, 29, 33, 47, 57, 65, 57, 22, 48, 30, 42, 64, 55, 3, 14, 55, 41, 60, 45, 56, 58, 13, 33, 39, 1, 42, 40, 44, 36, 28, 47, 6, 52, 65, 8, 17, 47, 54, 54, 4, 24, 41, 1, 23, 37, 65, 13, 30, 26, 48, 29, 28, 34, 55, 62, 58, 52, 28, 12, 15, 10, 45, 29, 19, 46, 11})
		return `{"v":` + enc0(v) + "}"
	})
}
