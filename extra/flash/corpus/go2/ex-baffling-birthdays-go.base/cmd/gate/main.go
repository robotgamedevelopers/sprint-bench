// canary: sprint-corpus-d4531499-e527-47dd-9b5e-66f4b806c542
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

	p "exercism.local/bafflingbirthdays"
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
func enc1(v float64) string {
	if math.IsNaN(v) || math.IsInf(v, 0) {
		panic("not a finite float")
	}
	return strconv.FormatFloat(v, 'g', -1, 64)
}

func main() {
	os.Stdout = os.Stderr
	one("p001", func() string {
		v := p.SharedBirthday([]string{"2000-01-01"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.SharedBirthday([]string{"2000-01-01", "2000-01-01"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.SharedBirthday([]string{"2012-05-09", "2012-05-17"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.SharedBirthday([]string{"1999-10-23", "1988-10-23"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.SharedBirthday([]string{"2007-12-19", "2007-04-27"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.SharedBirthday([]string{"1997-08-04", "1963-11-23"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.SharedBirthday([]string{"1966-07-29", "1977-02-12", "2001-12-25", "1980-11-10"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.SharedBirthday([]string{"1966-07-29", "1977-02-12", "2001-07-29", "1980-11-10"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.SharedBirthday([]string{"1966-07-29", "1977-02-12", "2001-12-25", "1980-07-29", "2019-02-12"})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.EstimatedProbabilityOfSharedBirthday(1)
		return `{"v":` + enc1(v) + "}"
	})
	one("p011", func() string {
		v := p.EstimatedProbabilityOfSharedBirthday(10)
		return `{"v":` + enc1(v) + "}"
	})
	one("p012", func() string {
		v := p.EstimatedProbabilityOfSharedBirthday(23)
		return `{"v":` + enc1(v) + "}"
	})
	one("p013", func() string {
		v := p.EstimatedProbabilityOfSharedBirthday(70)
		return `{"v":` + enc1(v) + "}"
	})
}
