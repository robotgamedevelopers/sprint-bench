---
family: corpus
slot: ex-majority-element-odin
language: odin
corpus_language: odin
revision: 1
base: c7028c510e93601d332dc9f1c920f9da38f33566
base_files_sha256: 04602671646b8ddadb81f6ef0ac41ade05f4c8699299016652722d760bfcee83
cases_sha256: 4c0eff50923daa2dd42716f34fbe5ecd43e0e59cf0df5c1a606242905c27b0da
owned: solution/solution.odin
licence: MIT
notice: extra/flash/corpus/odin/ex-majority-element-odin.base/NOTICE.md
---
tier: flash
PATHS: solution/solution.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=exercism/majority-element kind=spec-impl

# Majority Element (Odin)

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

Implement these procedures in `solution/solution.odin`, package `solution`,
using Odin dev-2026-11 or newer and its standard library.

```odin
// the color occurring more than half the time, or "" when there is none
majority_finder :: proc(colors: []string) -> string
// Input strings for this procedure are ASCII.
```

Integers are signed 64-bit. Lists and sets use slices. Set members must be unique. optional values use the built-in Maybe(T) union (nil means absent).
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (driver_gate/main.odin) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/unison `exercises/practice/majority-element` at `5a9fe660f0ee` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
