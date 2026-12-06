// canary: sprint-corpus-43308825-599f-4062-9809-f848c6b8db34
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

	p "exercism.local/task420"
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
		v := p.CubeSum(2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.CubeSum(3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.CubeSum(4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.CubeSum(7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.CubeSum(6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.CubeSum(5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.CubeSum(9)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.CubeSum(8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.CubeSum(12)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.CubeSum(26)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.CubeSum(25)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.CubeSum(24)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.CubeSum(35)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.CubeSum(36)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.CubeSum(37)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.CubeSum(34)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.CubeSum(33)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.CubeSum(28)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.CubeSum(39)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.CubeSum(40)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.CubeSum(38)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.CubeSum(27)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.CubeSum(32)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.CubeSum(31)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.CubeSum(29)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.CubeSum(45)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.CubeSum(30)
		return `{"v":` + enc0(v) + "}"
	})
}
