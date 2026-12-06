// canary: sprint-corpus-d2762c0f-7a48-40f3-97a7-bc7286df88ad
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

	p "exercism.local/task139"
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
		v := p.CircleCircumference(10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.CircleCircumference(5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.CircleCircumference(4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.CircleCircumference(82)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.CircleCircumference(41)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.CircleCircumference(87)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.CircleCircumference(29)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.CircleCircumference(58)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.CircleCircumference(70)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.CircleCircumference(3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.CircleCircumference(51)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.CircleCircumference(50)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.CircleCircumference(49)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.CircleCircumference(52)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.CircleCircumference(78)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.CircleCircumference(15)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.CircleCircumference(14)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.CircleCircumference(53)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.CircleCircumference(76)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.CircleCircumference(80)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.CircleCircumference(83)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.CircleCircumference(43)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.CircleCircumference(13)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.CircleCircumference(85)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.CircleCircumference(47)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.CircleCircumference(84)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.CircleCircumference(45)
		return `{"v":` + enc0(v) + "}"
	})
}
