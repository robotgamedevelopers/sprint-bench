// canary: sprint-corpus-de81c186-e0e1-4220-940b-d7cfb5880da3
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

	p "exercism.local/binarysearch"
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
	one("p001", func() string {
		v, err := p.Find([]int{6}, 6)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v, err := p.Find([]int{1, 3, 4, 6, 8, 9, 11}, 6)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v, err := p.Find([]int{1, 3, 4, 6, 8, 9, 11}, 1)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v, err := p.Find([]int{1, 3, 4, 6, 8, 9, 11}, 11)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v, err := p.Find([]int{1, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 634}, 144)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v, err := p.Find([]int{1, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377}, 21)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v, err := p.Find([]int{1, 3, 4, 6, 8, 9, 11}, 7)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v, err := p.Find([]int{1, 3, 4, 6, 8, 9, 11}, 0)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v, err := p.Find([]int{1, 3, 4, 6, 8, 9, 11}, 13)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v, err := p.Find([]int{}, 1)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v, err := p.Find([]int{1, 2}, 0)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
}
