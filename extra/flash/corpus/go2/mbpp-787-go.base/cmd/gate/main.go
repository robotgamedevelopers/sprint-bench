// canary: sprint-corpus-cfa2cd75-78de-4dc0-92e1-fba5b656e807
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

	p "exercism.local/task787"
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

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.TextMatchThree("ac")
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.TextMatchThree("dc")
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.TextMatchThree("abbbba")
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.TextMatchThree("caacabbbba")
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.TextMatchThree("")
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.TextMatchThree("wah")
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.TextMatchThree("wahh")
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.TextMatchThree("gHZZZiS")
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.TextMatchThree("gHZZiSWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.TextMatchThree("AyLkNrPEwE")
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.TextMatchThree("gHZgHZWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.TextMatchThree("gHZZiSWTLLZSWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.TextMatchThree("gHZZiSWmgHZZiSWmTLL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.TextMatchThree("gHZZiSWmgHZZiSWgmTLL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.TextMatchThree("gHZZiSWmgHZZiSWimTLL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.TextMatchThree("gHZZiSWmgHZZiSgWgmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.TextMatchThree("gHZgHZgHZZiZZiSWmTLZSWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.TextMatchThree("gHZgHZZiSWmgHZZiSWTLLZSWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.TextMatchThree("gHZgHZZiSWmgHZZiSWmTLLZSWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.TextMatchThree("gZHZgHZZiSWmgHZZiSWmTLLZSWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.TextMatchThree("gHZgHZLLZiSWmgHZZiSWTLLZSHWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.TextMatchThree("gHZgHZZiSWmggHZZiSWmgHZZiSWgmLZSWmTL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.TextMatchThree("gHZZiSWmgHZZiSWmTgHZZimgHZZiSWgmTLLLL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.TextMatchThree("gHZZiSWmgHZZiSWmTgHZZiSWmgHZZiSWgmTLLLL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.TextMatchThree("gHZZiSgHZZiSWmgHZZiSWgmTLLWmgHZZiSWgmTLL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v := p.TextMatchThree("gHZZiSWmgHZZiSWmTLgHZZiSWmgHZZiSWgmTLLLL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v := p.TextMatchThree("gHZZiSWmggHZZiSWmTLgHZZiSWmgHZZiSWgmTLLLL")
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v := p.TextMatchThree("gHZZiSgHZZiSWmgHZZiSWgmTLLWmgHZZiSWgmTmLL")
		return `{"v":` + enc0(v) + "}"
	})
}
