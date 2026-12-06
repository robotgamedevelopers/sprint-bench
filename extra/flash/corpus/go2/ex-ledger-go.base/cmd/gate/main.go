// canary: sprint-corpus-2b6a767c-1333-46ff-97fa-85aa40a8b3c9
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

	p "exercism.local/ledger"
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

func enc1(v string) string {
	return quoteString(v)
}
func enc0(v []string) string {
	parts := make([]string, len(v))
	for i, x := range v {
		parts[i] = enc1(x)
	}
	return "[" + strings.Join(parts, ",") + "]"
}

func main() {
	os.Stdout = os.Stderr
	one("p001", func() string {
		v := p.FormatEntries("USD", "en_US", []string{}, []string{}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.FormatEntries("USD", "en_US", []string{"2015-01-01"}, []string{"Buy present"}, []int{-1000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.FormatEntries("USD", "en_US", []string{"2015-01-02", "2015-01-01"}, []string{"Get present", "Buy present"}, []int{1000, -1000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.FormatEntries("USD", "en_US", []string{"2015-01-01", "2015-01-01", "2015-01-01"}, []string{"Something", "Something", "Something"}, []int{0, -1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.FormatEntries("USD", "en_US", []string{"2015-01-01"}, []string{"Freude schoner Gotterfunken"}, []int{-123456})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.FormatEntries("EUR", "en_US", []string{"2015-01-01"}, []string{"Buy present"}, []int{-1000})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.FormatEntries("USD", "nl_NL", []string{"2015-03-12"}, []string{"Buy present"}, []int{123456})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.FormatEntries("EUR", "nl_NL", []string{"2015-03-12"}, []string{"Buy present"}, []int{123456})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.FormatEntries("USD", "nl_NL", []string{"2015-03-12"}, []string{"Buy present"}, []int{-12345})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.FormatEntries("USD", "en_US", []string{"2015-03-12"}, []string{"Buy present"}, []int{-12345})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.FormatEntries("USD", "en_US", []string{"2015-01-01", "2015-01-01"}, []string{"Get present", "Buy present"}, []int{1000, -1000})
		return `{"v":` + enc0(v) + "}"
	})
}
