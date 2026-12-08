// canary: sprint-corpus-fe6b8b63-8269-47ba-9a43-4ae94c010923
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

	p "exercism.local/palindromeproducts"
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

func enc2(v int) string {
	return strconv.FormatInt(int64(v), 10)
}
func enc1(v []int) string {
	parts := make([]string, len(v))
	for i, x := range v {
		parts[i] = enc2(x)
	}
	return "[" + strings.Join(parts, ",") + "]"
}
func enc0(v [][]int) string {
	parts := make([]string, len(v))
	for i, x := range v {
		parts[i] = enc1(x)
	}
	return "[" + strings.Join(parts, ",") + "]"
}

func main() {
	os.Stdout = os.Stderr
	one("p001", func() string {
		v, err := p.Smallest(1, 9)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v, err := p.Largest(1, 9)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v, err := p.Smallest(10, 99)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v, err := p.Largest(10, 99)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v, err := p.Smallest(100, 999)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v, err := p.Largest(100, 999)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v, err := p.Smallest(1000, 9999)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v, err := p.Largest(1000, 9999)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v, err := p.Smallest(1002, 1003)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v, err := p.Largest(15, 15)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v, err := p.Smallest(10000, 1)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v, err := p.Largest(2, 1)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v, err := p.Smallest(3215, 4000)
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
}
