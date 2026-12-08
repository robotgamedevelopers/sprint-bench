---
family: corpus
slot: ex-majority-element-js
language: js2
corpus_language: js
revision: 1
base: 827e74f6753146e46c7e554769552c368a27c457
base_files_sha256: a06619b4c858cabdd656f67aeea3debc464f41708a98c0f829bff0a9fe4568d5
cases_sha256: 119274fb197b89c3bc8cde8f1fbe86eed225d106ac04f392fae9bb1a0e289367
owned: solution.js
licence: MIT
notice: extra/flash/corpus/js2/ex-majority-element-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=exercism/majority-element kind=spec-impl

# Majority Element (JavaScript)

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

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `majority_finder(colors: list<string>) -> string` — the color occurring more than half the time, or "" when there is none

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/unison `exercises/practice/majority-element` at `5a9fe660f0ee` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
