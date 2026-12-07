// canary: sprint-corpus-b16fba84-6d84-4954-9c13-ac6dc75e53b9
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

	p "exercism.local/task99"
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

func enc0(v string) string {
	return quoteString(v)
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.DecimalToBinary(8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.DecimalToBinary(18)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.DecimalToBinary(7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.DecimalToBinary(0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.DecimalToBinary(1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.DecimalToBinary(2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.DecimalToBinary(3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.DecimalToBinary(-1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.DecimalToBinary(4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.DecimalToBinary(-2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.DecimalToBinary(-3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.DecimalToBinary(-5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.DecimalToBinary(-6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.DecimalToBinary(-7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.DecimalToBinary(-4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.DecimalToBinary(13)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.DecimalToBinary(14)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.DecimalToBinary(26)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.DecimalToBinary(25)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.DecimalToBinary(27)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.DecimalToBinary(28)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.DecimalToBinary(24)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.DecimalToBinary(29)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.DecimalToBinary(30)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.DecimalToBinary(23)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.DecimalToBinary(20)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.DecimalToBinary(31)
		return `{"v":` + enc0(v) + "}"
	})
}
