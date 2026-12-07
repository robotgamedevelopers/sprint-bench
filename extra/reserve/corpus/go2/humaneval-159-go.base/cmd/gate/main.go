// canary: sprint-corpus-0e2f1893-23cb-4b1d-9e1a-fb954febf15a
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

	p "exercism.local/task159"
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

func enc1(v int) string {
	return strconv.FormatInt(int64(v), 10)
}
func enc0(v []int) string {
	parts := make([]string, len(v))
	for i, x := range v {
		parts[i] = enc1(x)
	}
	return "[" + strings.Join(parts, ",") + "]"
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.Eat(5, 6, 10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.Eat(4, 8, 9)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.Eat(1, 10, 10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.Eat(2, 11, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.Eat(4, 5, 7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.Eat(4, 5, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.Eat(0, 0, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.Eat(5, 0, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.Eat(2, 2, 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.Eat(0, 0, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.Eat(0, 0, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.Eat(1, 0, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.Eat(6, 0, 6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.Eat(0, 4, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.Eat(0, 5, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.Eat(3, 9, 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.Eat(4, 5, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.Eat(0, 1, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.Eat(9, 0, 7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.Eat(1, 9, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.Eat(0, 6, 7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.Eat(0, 7, 7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.Eat(0, 5, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.Eat(6, 1, 7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.Eat(2, 3, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.Eat(0, 10, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.Eat(1, 10, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.Eat(5, 6, 6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v := p.Eat(5, 5, 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v := p.Eat(7, 7, 6)
		return `{"v":` + enc0(v) + "}"
	})
}
