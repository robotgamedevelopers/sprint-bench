// canary: sprint-corpus-75ee290b-bba8-4b3d-9b61-f914da3a73ee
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

	p "exercism.local/customset"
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

func main() {
	os.Stdout = os.Stderr
	one("p001", func() string {
		v := p.IsEmpty([]int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v := p.IsEmpty([]int{1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v := p.Contains([]int{}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v := p.Contains([]int{1, 2, 3}, 1)
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v := p.Contains([]int{1, 2, 3}, 4)
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v := p.IsSubset([]int{}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v := p.IsSubset([]int{}, []int{1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v := p.IsSubset([]int{1}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v := p.IsSubset([]int{1, 2, 3}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v := p.IsSubset([]int{1, 2, 3}, []int{4, 1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v := p.IsSubset([]int{1, 2, 3}, []int{4, 1, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v := p.IsDisjoint([]int{}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v := p.IsDisjoint([]int{}, []int{1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v := p.IsDisjoint([]int{1}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v := p.IsDisjoint([]int{1, 2}, []int{2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v := p.IsDisjoint([]int{1, 2}, []int{3, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v := p.IsEqual([]int{}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v := p.IsEqual([]int{}, []int{1, 2, 3})
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v := p.IsEqual([]int{1, 2, 3}, []int{})
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v := p.IsEqual([]int{1, 2}, []int{2, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v := p.IsEqual([]int{1, 2, 3}, []int{1, 2, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v := p.IsEqual([]int{1, 2, 3}, []int{1, 2, 3, 4})
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v := p.IsEqual([]int{1}, []int{1, 1})
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v := p.AddElement([]int{}, 3)
		return `{"v":` + enc1(v) + "}"
	})
	one("p025", func() string {
		v := p.AddElement([]int{1, 2, 4}, 3)
		return `{"v":` + enc1(v) + "}"
	})
	one("p026", func() string {
		v := p.AddElement([]int{1, 2, 3}, 3)
		return `{"v":` + enc1(v) + "}"
	})
	one("p027", func() string {
		v := p.Intersection([]int{}, []int{})
		return `{"v":` + enc1(v) + "}"
	})
	one("p028", func() string {
		v := p.Intersection([]int{}, []int{3, 2, 5})
		return `{"v":` + enc1(v) + "}"
	})
	one("p029", func() string {
		v := p.Intersection([]int{1, 2, 3, 4}, []int{})
		return `{"v":` + enc1(v) + "}"
	})
	one("p030", func() string {
		v := p.Intersection([]int{1, 2, 3}, []int{4, 5, 6})
		return `{"v":` + enc1(v) + "}"
	})
	one("p031", func() string {
		v := p.Intersection([]int{1, 2, 3, 4}, []int{3, 2, 5})
		return `{"v":` + enc1(v) + "}"
	})
	one("p032", func() string {
		v := p.Difference([]int{}, []int{})
		return `{"v":` + enc1(v) + "}"
	})
	one("p033", func() string {
		v := p.Difference([]int{}, []int{3, 2, 5})
		return `{"v":` + enc1(v) + "}"
	})
	one("p034", func() string {
		v := p.Difference([]int{1, 2, 3, 4}, []int{})
		return `{"v":` + enc1(v) + "}"
	})
	one("p035", func() string {
		v := p.Difference([]int{3, 2, 1}, []int{2, 4})
		return `{"v":` + enc1(v) + "}"
	})
	one("p036", func() string {
		v := p.Difference([]int{1, 1}, []int{1})
		return `{"v":` + enc1(v) + "}"
	})
	one("p037", func() string {
		v := p.UnionOf([]int{}, []int{})
		return `{"v":` + enc1(v) + "}"
	})
	one("p038", func() string {
		v := p.UnionOf([]int{}, []int{2})
		return `{"v":` + enc1(v) + "}"
	})
	one("p039", func() string {
		v := p.UnionOf([]int{1, 3}, []int{})
		return `{"v":` + enc1(v) + "}"
	})
	one("p040", func() string {
		v := p.UnionOf([]int{1, 3}, []int{2, 3})
		return `{"v":` + enc1(v) + "}"
	})
}
