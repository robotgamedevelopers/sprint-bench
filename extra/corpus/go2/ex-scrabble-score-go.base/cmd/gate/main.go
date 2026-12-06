// canary: sprint-corpus-ee092059-b3d6-4524-97d0-ff00e6adf5a5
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

	p "exercism.local/scrabblescore"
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
		v := p.Score("a")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.Score("A")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.Score("f")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.Score("at")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.Score("zoo")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.Score("street")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.Score("quirky")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.Score("OxyphenButazone")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.Score("pinata")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.Score("")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.Score("abcdefghijklmnopqrstuvwxyz")
		return `{"v":` + enc0(v) + "}"
	})
}
