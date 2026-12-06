// canary: sprint-corpus-a2a18892-5ba0-4843-96cb-95c50106a57f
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

	p "exercism.local/task388"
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
	one("p000", func() string {
		v := p.HighestPowerOf2(10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.HighestPowerOf2(19)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.HighestPowerOf2(32)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.HighestPowerOf2(1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.HighestPowerOf2(2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.HighestPowerOf2(4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.HighestPowerOf2(3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.HighestPowerOf2(9)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.HighestPowerOf2(8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.HighestPowerOf2(7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.HighestPowerOf2(5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.HighestPowerOf2(6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.HighestPowerOf2(11)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.HighestPowerOf2(12)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.HighestPowerOf2(13)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.HighestPowerOf2(14)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.HighestPowerOf2(15)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.HighestPowerOf2(40)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.HighestPowerOf2(39)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.HighestPowerOf2(42)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.HighestPowerOf2(38)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.HighestPowerOf2(70)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.HighestPowerOf2(37)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.HighestPowerOf2(69)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.HighestPowerOf2(36)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.HighestPowerOf2(35)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.HighestPowerOf2(34)
		return `{"v":` + enc0(v) + "}"
	})
}
