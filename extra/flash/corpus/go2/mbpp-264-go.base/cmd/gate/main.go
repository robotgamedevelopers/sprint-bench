// canary: sprint-corpus-bd50bfe0-be07-4691-9f31-4274b3a27ac8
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

	p "exercism.local/task264"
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
		v := p.DogAge(12)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.DogAge(15)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.DogAge(24)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.DogAge(3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.DogAge(4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.DogAge(5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.DogAge(6)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.DogAge(7)
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.DogAge(8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.DogAge(9)
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.DogAge(21)
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.DogAge(20)
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.DogAge(19)
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.DogAge(18)
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.DogAge(17)
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.DogAge(16)
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.DogAge(10)
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.DogAge(11)
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.DogAge(30)
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.DogAge(29)
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.DogAge(99)
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.DogAge(28)
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.DogAge(98)
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.DogAge(27)
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.DogAge(26)
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.DogAge(97)
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.DogAge(25)
		return `{"v":` + enc0(v) + "}"
	})
}
