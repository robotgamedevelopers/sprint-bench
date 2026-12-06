// canary: sprint-corpus-7d478074-3b9b-4fa7-9a1a-7e6f0f8408f8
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

	p "exercism.local/task616"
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
		v := p.TupleModulo([]int{10, 4, 5, 6}, []int{5, 6, 7, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.TupleModulo([]int{11, 5, 6, 7}, []int{6, 7, 8, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.TupleModulo([]int{12, 6, 7, 8}, []int{7, 8, 9, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.TupleModulo([]int{}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.TupleModulo([]int{11}, []int{10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.TupleModulo([]int{0, 0, 0}, []int{1, 1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.TupleModulo([]int{0, 0, 0}, []int{1, 4, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.TupleModulo([]int{1, 0, 1}, []int{1, 1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.TupleModulo([]int{1, 4, 1}, []int{1, 4, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.TupleModulo([]int{1, 4, 1}, []int{1, 5, 30})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.TupleModulo([]int{1, 3, 1}, []int{1, 5, 30})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.TupleModulo([]int{2, 11, 5}, []int{2, 11, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.TupleModulo([]int{1, 5, 30}, []int{1, 5, 30})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.TupleModulo([]int{1, 5, 30}, []int{1, 6, 30})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.TupleModulo([]int{0, 0, 0, 0}, []int{1, 4, 2, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.TupleModulo([]int{2, 3, 4, 5}, []int{2, 3, 4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.TupleModulo([]int{2, 5, 8, 11}, []int{2, 3, 4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.TupleModulo([]int{2, 8, 11, 5}, []int{2, 3, 4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.TupleModulo([]int{0, 1, 0, 0}, []int{1, 1, 20, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.TupleModulo([]int{2, 3, 4, 5}, []int{2, 5, 8, 11})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.TupleModulo([]int{2, 3, 4, 24}, []int{2, 3, 4, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.TupleModulo([]int{10, 30, 40}, []int{10, 40, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.TupleModulo([]int{2, 5, 8, 11}, []int{2, 5, 8, 11})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.TupleModulo([]int{2, 5, 8, 20}, []int{2, 5, 8, 11})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.TupleModulo([]int{8, 5, 8, 11}, []int{2, 5, 8, 11})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.TupleModulo([]int{9, 5, 8, 11}, []int{2, 5, 8, 11})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.TupleModulo([]int{10, 40, 10}, []int{10, 30, 40})
		return `{"v":` + enc0(v) + "}"
	})
}
