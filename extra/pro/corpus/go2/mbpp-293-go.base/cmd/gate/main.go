// canary: sprint-corpus-b34dca86-508e-41fb-9615-290aaed040bb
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

	p "exercism.local/task293"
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
		v := p.OthersideRightangle(7, 8)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.OthersideRightangle(3, 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.OthersideRightangle(7, 15)
		return `{"v":` + enc0(v) + "}"
	})
}
