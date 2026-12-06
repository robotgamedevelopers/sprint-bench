// canary: sprint-corpus-8b64775b-831e-4f66-9968-291eb9808aff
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

	p "exercism.local/task56"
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
		v := p.Check(70)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.Check(23)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.Check(73)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.Check(1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.Check(0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.Check(9)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.Check(8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.Check(2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.Check(7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.Check(3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.Check(6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.Check(5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.Check(4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.Check(10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.Check(20)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.Check(11)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.Check(22)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.Check(33)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.Check(44)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.Check(55)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.Check(66)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.Check(77)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.Check(88)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.Check(99)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.Check(12)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.Check(21)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.Check(34)
		return `{"v":` + enc0(v) + "}"
	})
}
