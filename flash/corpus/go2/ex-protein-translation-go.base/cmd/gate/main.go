// canary: sprint-corpus-cf5b135f-85e8-4146-9433-822ee15aa867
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

	p "exercism.local/proteintranslation"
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
		v, err := p.Proteins("")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p002", func() string {
		v, err := p.Proteins("AUG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p003", func() string {
		v, err := p.Proteins("UUU")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p004", func() string {
		v, err := p.Proteins("UUC")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p005", func() string {
		v, err := p.Proteins("UUA")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p006", func() string {
		v, err := p.Proteins("UUG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p007", func() string {
		v, err := p.Proteins("UCU")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p008", func() string {
		v, err := p.Proteins("UCC")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p009", func() string {
		v, err := p.Proteins("UCA")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p010", func() string {
		v, err := p.Proteins("UCG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p011", func() string {
		v, err := p.Proteins("UAU")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p012", func() string {
		v, err := p.Proteins("UAC")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p013", func() string {
		v, err := p.Proteins("UGU")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p014", func() string {
		v, err := p.Proteins("UGC")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p015", func() string {
		v, err := p.Proteins("UGG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p016", func() string {
		v, err := p.Proteins("UAA")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p017", func() string {
		v, err := p.Proteins("UAG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p018", func() string {
		v, err := p.Proteins("UGA")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p019", func() string {
		v, err := p.Proteins("UUUUUU")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p020", func() string {
		v, err := p.Proteins("UUAUUG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p021", func() string {
		v, err := p.Proteins("AUGUUUUGG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p022", func() string {
		v, err := p.Proteins("UAGUGG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p023", func() string {
		v, err := p.Proteins("UGGUAG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p024", func() string {
		v, err := p.Proteins("AUGUUUUAA")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p025", func() string {
		v, err := p.Proteins("UGGUAGUGG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p026", func() string {
		v, err := p.Proteins("UGGUGUUAUUAAUGGUUU")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p027", func() string {
		v, err := p.Proteins("AUGAUG")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p028", func() string {
		v, err := p.Proteins("XYZ")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p029", func() string {
		v, err := p.Proteins("AUGU")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
	one("p030", func() string {
		v, err := p.Proteins("UUCUUCUAAUGGU")
		if err != nil {
			return `{"e":1}`
		}
		return `{"v":` + enc0(v) + "}"
	})
}
