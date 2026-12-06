// canary: sprint-corpus-32708750-7339-46ac-9bb1-d4e3a91af26e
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

	p "exercism.local/railfencecipher"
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
		v := p.Encode("XOXOXOXOXOXOXOXOXO", 2)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.Encode("WEAREDISCOVEREDFLEEATONCE", 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.Encode("EXERCISES", 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.Decode("TEITELHDVLSNHDTISEIIEA", 3)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.Decode("EIEXMSMESAORIWSCE", 5)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.Decode("133714114238148966225439541018335470986172518171757571896261", 6)
		return `{"v":` + enc0(v) + "}"
	})
}
