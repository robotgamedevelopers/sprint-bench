// canary: sprint-corpus-a2d8439d-02ca-4df1-9b6d-2019b6d5d60b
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

	p "exercism.local/task606"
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
		v := p.RadianDegree(90)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.RadianDegree(60)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.RadianDegree(120)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.RadianDegree(0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.RadianDegree(88)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.RadianDegree(44)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.RadianDegree(-88)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.RadianDegree(87)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.RadianDegree(32)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.RadianDegree(-261)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.RadianDegree(31)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.RadianDegree(86)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.RadianDegree(89)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.RadianDegree(85)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.RadianDegree(43)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.RadianDegree(18)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.RadianDegree(-82)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.RadianDegree(29)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.RadianDegree(42)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.RadianDegree(9)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.RadianDegree(28)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.RadianDegree(63)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.RadianDegree(91)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.RadianDegree(62)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.RadianDegree(-270)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.RadianDegree(-92)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.RadianDegree(-179)
		return `{"v":` + enc0(v) + "}"
	})
}
