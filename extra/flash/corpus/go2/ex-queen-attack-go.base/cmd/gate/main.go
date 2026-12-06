// canary: sprint-corpus-79b73707-ace4-4fde-956d-dfcb3c333878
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

	p "exercism.local/queenattack"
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
	one("p001", func() string {
		v, err := p.Create(2, 2)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v, err := p.Create(-2, 2)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v, err := p.Create(8, 4)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v, err := p.Create(2, -2)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v, err := p.Create(4, 8)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.CanAttack([]int{2, 4}, []int{6, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.CanAttack([]int{2, 4}, []int{2, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.CanAttack([]int{4, 5}, []int{2, 5})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.CanAttack([]int{2, 2}, []int{0, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.CanAttack([]int{2, 2}, []int{3, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.CanAttack([]int{2, 2}, []int{1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.CanAttack([]int{1, 7}, []int{0, 6})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.CanAttack([]int{4, 1}, []int{2, 5})
		return `{"v":` + enc0(v) + "}"
	})
}
