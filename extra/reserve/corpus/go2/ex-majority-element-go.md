---
family: corpus
slot: ex-majority-element-go
language: go2
corpus_language: go
revision: 1
base: 058b1abddcd3fde67617cc0eec7f80ddd638b661
base_files_sha256: 8f29f1b395289decd4730e570d16eb1533c0b36cccde9db250f12aa1fffeeb64
cases_sha256: ae5f3ba2f8d1abf27e08411284c820bf1c20ddcf59578cfd4e84adb3d1ea3948
owned: majorityelement.go
licence: MIT
notice: extra/reserve/corpus/go2/ex-majority-element-go.base/NOTICE.md
---
tier: flash
PATHS: majorityelement.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/majority-element kind=spec-impl

# Majority Element (Go)

## The task

### Majority Element

You've been tasked with identifying if there's a color of candy in a bag that represents the
majority share of the bag. The majority element is one which takes up over half of the space in a
collection. Given a list of elements representing the colors, return the color found as the
majority, otherwise indicate that no majority has been found.

Write `majority_finder(colors)`. `colors` is a list of color names, each one of `"Red"`,
`"Orange"`, `"Yellow"`, `"Green"`, `"Blue"` and `"Purple"`. Return the color that occurs more than
`len(colors) / 2` times, or the empty string `""` when no color does.

For a simple list, `["Red", "Red", "Blue", "Red", "Green"]`, the returned value should be `"Red"`
because Red occurs 3 times out of a list of 5. But for a list `["Red", "Red", "Blue", "Green"]`,
there is no majority despite Red being the most common element, because 2/4 is not greater than
half of the elements.

Bonus: can your implementation stay fast (linear time, constant extra space) when the list is long?

## Interface

Implement these functions in `majorityelement.go`, package `majorityelement` (Go 1.26 or newer, standard library only):

```go
// MajorityFinder: the color occurring more than half the time, or "" when there is none
func MajorityFinder(colors []string) string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/unison `exercises/practice/majority-element` at `5a9fe660f0ee` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
