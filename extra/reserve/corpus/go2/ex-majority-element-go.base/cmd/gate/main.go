// canary: sprint-corpus-867ea66a-4d70-4306-9691-3855ecbca720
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

	p "exercism.local/majorityelement"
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
	one("p001", func() string {
		v := p.MajorityFinder([]string{"Red", "Blue", "Red", "Red", "Yellow"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.MajorityFinder([]string{"Red", "Blue", "Green", "Yellow"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.MajorityFinder([]string{"Red", "Blue", "Red", "Green", "Red", "Yellow"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.MajorityFinder([]string{"Red", "Red", "Blue", "Blue", "Red", "Blue"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.MajorityFinder([]string{})
		return `{"v":` + enc0(v) + "}"
	})
}
