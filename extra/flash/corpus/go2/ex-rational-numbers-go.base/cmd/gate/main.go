// canary: sprint-corpus-c9585eb5-89de-41b4-9444-810f4a32774f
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

	p "exercism.local/rationalnumbers"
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
func enc2(v float64) string {
	if math.IsNaN(v) || math.IsInf(v, 0) {
		panic("not a finite float")
	}
	return strconv.FormatFloat(v, 'g', -1, 64)
}

func main() {
	os.Stdout = os.Stderr
	one("p001", func() string {
		v := p.Add([]int{1, 2}, []int{2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.Add([]int{1, 2}, []int{-2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.Add([]int{-1, 2}, []int{-2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.Add([]int{1, 2}, []int{-1, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.Sub([]int{1, 2}, []int{2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.Sub([]int{1, 2}, []int{-2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.Sub([]int{-1, 2}, []int{-2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.Sub([]int{1, 2}, []int{1, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.Mul([]int{1, 2}, []int{2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.Mul([]int{-1, 2}, []int{2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.Mul([]int{-1, 2}, []int{-2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.Mul([]int{1, 2}, []int{2, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.Mul([]int{1, 2}, []int{1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.Mul([]int{1, 2}, []int{0, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.Divide([]int{1, 2}, []int{2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.Divide([]int{1, 2}, []int{-2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.Divide([]int{-1, 2}, []int{-2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.Divide([]int{1, 2}, []int{1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.Absolute([]int{1, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.Absolute([]int{-1, -2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.Absolute([]int{-1, 2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.Absolute([]int{1, -2})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.Absolute([]int{0, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.Absolute([]int{2, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.ExpRational([]int{1, 2}, 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.ExpRational([]int{-1, 2}, 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.ExpRational([]int{3, 5}, -2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.ExpRational([]int{-3, 5}, -2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.ExpRational([]int{-3, 5}, -3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p030", func() string {
		v := p.ExpRational([]int{0, 1}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p031", func() string {
		v := p.ExpRational([]int{1, 1}, 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p032", func() string {
		v := p.ExpRational([]int{1, 2}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p033", func() string {
		v := p.ExpRational([]int{-1, 2}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p034", func() string {
		v := p.ExpReal(8, []int{4, 3})
		return `{"v":` + enc2(v) + "}"
	})
	one("p035", func() string {
		v := p.ExpReal(9, []int{-1, 2})
		return `{"v":` + enc2(v) + "}"
	})
	one("p036", func() string {
		v := p.ExpReal(2, []int{0, 1})
		return `{"v":` + enc2(v) + "}"
	})
	one("p037", func() string {
		v := p.Reduce([]int{2, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p038", func() string {
		v := p.Reduce([]int{3, -4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p039", func() string {
		v := p.Reduce([]int{-4, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p040", func() string {
		v := p.Reduce([]int{3, -9})
		return `{"v":` + enc0(v) + "}"
	})
	one("p041", func() string {
		v := p.Reduce([]int{0, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p042", func() string {
		v := p.Reduce([]int{-14, 7})
		return `{"v":` + enc0(v) + "}"
	})
	one("p043", func() string {
		v := p.Reduce([]int{13, 13})
		return `{"v":` + enc0(v) + "}"
	})
}
