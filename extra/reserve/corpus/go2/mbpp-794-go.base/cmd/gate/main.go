// canary: sprint-corpus-8213dc7d-459e-415e-951d-7dcf1384604e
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

	p "exercism.local/task794"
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
		v := p.TextStartaEndb("aabbbb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.TextStartaEndb("aabAbbbc")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.TextStartaEndb("accddbbjjj")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.TextStartaEndb("")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.TextStartaEndb("ab")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.TextStartaEndb("a")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.TextStartaEndb("b")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.TextStartaEndb("aab")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.TextStartaEndb("aabb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.TextStartaEndb("aaab")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.TextStartaEndb("aSLQ")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.TextStartaEndb("LaSL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.TextStartaEndb("aaaaab")
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.TextStartaEndb("xyz123")
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.TextStartaEndb("aBXbdk")
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.TextStartaEndb("aabbabb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.TextStartaEndb("aabaabbb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.TextStartaEndb("aBXbdUk")
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.TextStartaEndb("zAxZKNA")
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.TextStartaEndb("axyz123bb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.TextStartaEndb("aBXGdUCk")
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.TextStartaEndb("ababaabbb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.TextStartaEndb("aabaaabbb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.TextStartaEndb("axyxz123bb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.TextStartaEndb("xaabbyz123")
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.TextStartaEndb("xaabbyz1323")
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.TextStartaEndb("xaabbyz1z23")
		return `{"v":` + enc0(v) + "}"
	})
}
