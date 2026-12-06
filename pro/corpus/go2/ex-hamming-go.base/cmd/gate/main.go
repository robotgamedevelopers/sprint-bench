// canary: sprint-corpus-fb40fee3-22fc-4c5f-94e8-16924abda5ed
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

	p "exercism.local/hamming"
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
	one("p001", func() string {
		v, err := p.Distance("", "")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v, err := p.Distance("A", "A")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v, err := p.Distance("G", "T")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v, err := p.Distance("GGACTGAAATCTG", "GGACTGAAATCTG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v, err := p.Distance("GGACGGATTCTG", "AGGACGGATTCT")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v, err := p.Distance("AATG", "AAA")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v, err := p.Distance("ATA", "AGTG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v, err := p.Distance("", "G")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v, err := p.Distance("G", "")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
}
