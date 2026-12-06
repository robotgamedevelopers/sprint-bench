// canary: sprint-corpus-5b098f7d-deeb-468b-9a8d-f8217d153fcf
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

	p "exercism.local/task52"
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

func enc0(v bool) string {
	return strconv.FormatBool(v)
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.BelowThreshold([]int{1, 2, 4, 10}, 100)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.BelowThreshold([]int{1, 20, 4, 10}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.BelowThreshold([]int{1, 20, 4, 10}, 21)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.BelowThreshold([]int{1, 20, 4, 10}, 22)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.BelowThreshold([]int{1, 8, 4, 10}, 11)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.BelowThreshold([]int{1, 8, 4, 10}, 10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.BelowThreshold([]int{}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.BelowThreshold([]int{}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.BelowThreshold([]int{}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.BelowThreshold([]int{}, -1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.BelowThreshold([]int{}, -2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.BelowThreshold([]int{4}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.BelowThreshold([]int{}, 999)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.BelowThreshold([]int{5}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.BelowThreshold([]int{}, 1000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.BelowThreshold([]int{}, 1001)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.BelowThreshold([]int{}, 2000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.BelowThreshold([]int{10}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.BelowThreshold([]int{1, 3, 4}, 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.BelowThreshold([]int{1, 5, 7}, 10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.BelowThreshold([]int{1, 3, 4}, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.BelowThreshold([]int{3, 5, 7}, 11)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.BelowThreshold([]int{}, 7000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.BelowThreshold([]int{5, 5, 5}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.BelowThreshold([]int{0, 0, 0, 0}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.BelowThreshold([]int{1, 3, 7, 5}, 8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.BelowThreshold([]int{-2, -4}, -4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.BelowThreshold([]int{1, 3, 7, 5}, 9)
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.BelowThreshold([]int{-2, -4}, -5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.BelowThreshold([]int{-3, -2, 4}, 8)
		return `{"v":` + enc0(v) + "}"
	})
}
