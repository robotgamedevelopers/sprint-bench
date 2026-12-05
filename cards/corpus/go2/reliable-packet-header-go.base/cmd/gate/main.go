// canary: sprint-corpus-73042f4c-8359-49af-90fa-92190cd9d736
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

	p "exercism.local/packetheader"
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

func enc1(v int) string {
	return strconv.FormatInt(int64(v), 10)
}
func enc0(v []int) string {
	parts := make([]string, len(v))
	for i, x := range v {
		parts[i] = enc1(x)
	}
	return "[" + strings.Join(parts, ",") + "]"
}

func main() {
	os.Stdout = os.Stderr
	one("p000", func() string {
		v := p.PacketHeader(0, 0, 4294967295)
		return `{"v":` + enc0(v) + "}"
	})
	one("p001", func() string {
		v := p.PacketHeader(255, 0, 0)
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.PacketHeader(256, 0, 4278255360)
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.PacketHeader(7, 65535, 3735928559)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.PacketHeader(65535, 255, 4294967040)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.PacketHeader(32768, 32760, 16777215)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.PacketHeader(1, 254, 255)
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.PacketHeader(1000, 999, 4294902015)
		return `{"v":` + enc0(v) + "}"
	})
}
