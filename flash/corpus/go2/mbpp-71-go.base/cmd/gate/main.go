// canary: sprint-corpus-d484ca75-5975-43df-96ac-4c466317432c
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

	p "exercism.local/task71"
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
		v := p.CombSort([]int{5, 15, 37, 25, 79})
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.CombSort([]int{41, 32, 15, 19, 22})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.CombSort([]int{99, 15, 13, 47})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.CombSort([]int{1, 2, 2, 3, 4, 7, 8, 8})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 7, 8, 8})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 7, 8, 8, 77})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.CombSort([]int{500, 999, 1500, 3000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 4, 7, 7, 8})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 7, 7, 8, 8})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 5, 6, 7, 8, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 5, 7, 8, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.CombSort([]int{11, 11, 44, 55, 66, 89, 99})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 5, 6, 6, 7, 9, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 5, 7, 8, 9, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 5, 6, 6, 8, 9, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.CombSort([]int{500, 999, 1500, 1500, 3000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.CombSort([]int{500, 1000, 1500, 2000, 3000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.CombSort([]int{11, 11, 44, 55, 66, 66, 89, 99})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 5, 7, 8, 9, 10, 100})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 5, 5, 6, 6, 8, 9, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 5, 6, 7, 7, 8, 9, 9, 10})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.CombSort([]int{2, 3, 4, 5, 6, 6, 7, 9, 9, 10, 6999})
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.CombSort([]int{8, 11, 22, 33, 44, 66, 77, 88, 99})
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.CombSort([]int{1, 2, 3, 4, 4, 5, 7, 8, 9, 9, 10, 99})
		return `{"v":` + enc0(v) + "}"
	})
}
