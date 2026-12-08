// canary: sprint-corpus-84c78986-d67a-4056-9859-22c06e11620e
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

	p "exercism.local/task157"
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
		v := p.RightAngleTriangle(3, 4, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.RightAngleTriangle(1, 2, 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.RightAngleTriangle(10, 6, 8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.RightAngleTriangle(2, 2, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.RightAngleTriangle(7, 24, 25)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.RightAngleTriangle(10, 5, 7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.RightAngleTriangle(5, 12, 13)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.RightAngleTriangle(15, 8, 17)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.RightAngleTriangle(48, 55, 73)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.RightAngleTriangle(1, 1, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.RightAngleTriangle(2, 2, 10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.RightAngleTriangle(5, 3, 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.RightAngleTriangle(4, 5, 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.RightAngleTriangle(6, 8, 10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.RightAngleTriangle(4, 7, 8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.RightAngleTriangle(3, 5, 6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.RightAngleTriangle(3, 4, 6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.RightAngleTriangle(5, 4, 8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.RightAngleTriangle(3, 5, 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.RightAngleTriangle(3, 8, 7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.RightAngleTriangle(3, 4, 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.RightAngleTriangle(5, 5, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.RightAngleTriangle(5, 6, 6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.RightAngleTriangle(1, 1, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.RightAngleTriangle(3, 4, 7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.RightAngleTriangle(1, 2, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.RightAngleTriangle(2, 1, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.RightAngleTriangle(2, 2, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.RightAngleTriangle(1, 8, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.RightAngleTriangle(8, 8, 8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p030", func() string {
		v := p.RightAngleTriangle(9, 12, 15)
		return `{"v":` + enc0(v) + "}"
	})
	one("p031", func() string {
		v := p.RightAngleTriangle(7, 9, 12)
		return `{"v":` + enc0(v) + "}"
	})
	one("p032", func() string {
		v := p.RightAngleTriangle(8, 15, 17)
		return `{"v":` + enc0(v) + "}"
	})
	one("p033", func() string {
		v := p.RightAngleTriangle(5, 13, 12)
		return `{"v":` + enc0(v) + "}"
	})
	one("p034", func() string {
		v := p.RightAngleTriangle(6, 8, 13)
		return `{"v":` + enc0(v) + "}"
	})
}
