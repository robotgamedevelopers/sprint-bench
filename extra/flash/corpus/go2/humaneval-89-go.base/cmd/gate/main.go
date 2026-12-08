// canary: sprint-corpus-d0dbe5e0-20b5-444e-9711-4e46761245d0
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

	p "exercism.local/task89"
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
		v := p.Encrypt("hi")
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.Encrypt("asdfghjkl")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.Encrypt("gf")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.Encrypt("et")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.Encrypt("faewfawefaewg")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.Encrypt("hellomyfriend")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.Encrypt("dxzdlmnilfuhmilufhlihufnmlimnufhlimnufhfucufh")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.Encrypt("a")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.Encrypt("")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.Encrypt("t")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.Encrypt("d")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.Encrypt("e")
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.Encrypt("f")
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.Encrypt("s")
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.Encrypt("r")
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.Encrypt("at")
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.Encrypt("zz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.Encrypt("ho")
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.Encrypt("aa")
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.Encrypt("ef")
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.Encrypt("ft")
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.Encrypt("df")
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.Encrypt("hl")
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.Encrypt("ld")
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.Encrypt("bb")
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.Encrypt("abc")
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.Encrypt("kmt")
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.Encrypt("uvz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.Encrypt("zzz")
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.Encrypt("wxy")
		return `{"v":` + enc0(v) + "}"
	})
	one("p030", func() string {
		v := p.Encrypt("rgf")
		return `{"v":` + enc0(v) + "}"
	})
	one("p031", func() string {
		v := p.Encrypt("hel")
		return `{"v":` + enc0(v) + "}"
	})
}
