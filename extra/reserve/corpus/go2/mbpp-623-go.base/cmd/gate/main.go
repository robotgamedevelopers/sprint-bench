// canary: sprint-corpus-cf58c275-a36d-4409-9705-293dc654c787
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

	p "exercism.local/task623"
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
		v := p.NthNums([]int{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.NthNums([]int{10, 20, 30}, 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.NthNums([]int{12, 15}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.NthNums([]int{}, 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.NthNums([]int{}, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.NthNums([]int{-50, 0, 50, 100}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.NthNums([]int{5, 0, 50, 100}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.NthNums([]int{-50, 0, 50, 0}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.NthNums([]int{-10, -5, 0, 5, 10}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.NthNums([]int{-10, 0, 5, 9, 5}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.NthNums([]int{-100, -50, 0, 50, 1}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.NthNums([]int{-49, 0, 50, 100}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.NthNums([]int{-10, -5, 0, 5, 10}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.NthNums([]int{-100, -50, 0, 50, 100}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.NthNums([]int{-100, -49, 0, 50, 100}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.NthNums([]int{-10, -5, 0, 5, 10, 5}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.NthNums([]int{5, 0, 50, 99, 100}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.NthNums([]int{-2, 0, 2, -4, 6}, 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.NthNums([]int{-100, -50, 0, 100, 100}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.NthNums([]int{50, -100, -49, 50, 100}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.NthNums([]int{-10, -5, 0, 5, 10}, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.NthNums([]int{-10, -5, 0, 6, 10}, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.NthNums([]int{-50, 0, 50, 100, 0}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.NthNums([]int{-100, -50, 0, 50, 1, 49}, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.NthNums([]int{-10, -5, 0, 5, 10, 5}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.NthNums([]int{-2, 0, 2, -4, 6}, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.NthNums([]int{-100, -50, 0, 10, 50, 100}, 0)
		return `{"v":` + enc0(v) + "}"
	})
}
