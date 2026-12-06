// canary: sprint-corpus-214e16e3-5fb2-45a0-9a4b-1b499f48c035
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

	p "exercism.local/task803"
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
		v := p.IsPerfectSquare(10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.IsPerfectSquare(36)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.IsPerfectSquare(14)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.IsPerfectSquare(196)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.IsPerfectSquare(125)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.IsPerfectSquare(15625)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.IsPerfectSquare(81)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.IsPerfectSquare(64)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.IsPerfectSquare(16)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.IsPerfectSquare(25)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.IsPerfectSquare(-9)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.IsPerfectSquare(-8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.IsPerfectSquare(-7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.IsPerfectSquare(84)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.IsPerfectSquare(83)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.IsPerfectSquare(82)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.IsPerfectSquare(85)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.IsPerfectSquare(98)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.IsPerfectSquare(86)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.IsPerfectSquare(97)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.IsPerfectSquare(-6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.IsPerfectSquare(67)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.IsPerfectSquare(87)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.IsPerfectSquare(68)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.IsPerfectSquare(23)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.IsPerfectSquare(99)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.IsPerfectSquare(69)
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.IsPerfectSquare(70)
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.IsPerfectSquare(37)
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.IsPerfectSquare(22)
		return `{"v":` + enc0(v) + "}"
	})
}
