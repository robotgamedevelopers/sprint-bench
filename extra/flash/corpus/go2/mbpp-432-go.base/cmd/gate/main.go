// canary: sprint-corpus-053066f6-e617-4586-9756-eee6c3858d03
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

	p "exercism.local/task432"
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

func enc0(v float64) string {
	if math.IsNaN(v) || math.IsInf(v, 0) {
		panic("not a finite float")
	}
	return strconv.FormatFloat(v, 'g', -1, 64)
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.MedianTrapezium(15, 25, 35)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.MedianTrapezium(10, 20, 30)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.MedianTrapezium(6, 9, 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.MedianTrapezium(0, 0, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.MedianTrapezium(-88, 0, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.MedianTrapezium(-88, 0, -88)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.MedianTrapezium(1, 0, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.MedianTrapezium(0, 999999, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.MedianTrapezium(0, 1000000, 999998)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.MedianTrapezium(1000001, 0, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.MedianTrapezium(1000000, 0, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.MedianTrapezium(1000001, 1000000, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.MedianTrapezium(0, 10000001, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.MedianTrapezium(-88, 999999, 10000001)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.MedianTrapezium(10000000, 1000001, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.MedianTrapezium(-88, 1000000, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.MedianTrapezium(0, 10000002, 10000002)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.MedianTrapezium(9999999, 10000001, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.MedianTrapezium(0, 10000001, 10000001)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.MedianTrapezium(999997, 999998, 999997)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.MedianTrapezium(1000001, 999997, 999998)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.MedianTrapezium(-88, 10000000, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.MedianTrapezium(999999, 1000000, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.MedianTrapezium(1000000, 999999, 1000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.MedianTrapezium(999997, 1000001, 1000001)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.MedianTrapezium(999997, 999998, 10000000)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.MedianTrapezium(999999, 1000000, 10000001)
		return `{"v":` + enc0(v) + "}"
	})
}
