---
family: corpus
slot: ex-series-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: e412baf081b41e49e4c83e8dec76683b08ffbab4
base_files_sha256: f9a7b40b3b8e99c69acf7a2ce060369829e1285e09eca85a1d1ce5462307fe49
cases_sha256: a3e7290077dc70869e33eddaa9d43e239a3c96fb152ccfc0b76088b5973a315e
owned: solution.gd
licence: MIT
notice: extra/flash/corpus/gdscript/ex-series-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=exercism/series kind=spec-impl

# Series (GDScript)

## The task

### Instructions

Given a string of digits, output all the contiguous substrings of length `n` in that string in the order that they appear.

For example, the string "49142" has the following 3-digit series:

- "491"
- "914"
- "142"

And the following 4-digit series:

- "4914"
- "9142"

And if you ask for a 6-digit series from a 5-digit string, you deserve whatever you get.

Note that these series are only required to occupy _adjacent positions_ in the input;
the digits need not be _numerically consecutive_.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_slices(arg_series: String, arg_length: int) -> Variant:
```

- `solve_slices` returns `list<string>`. Return all contiguous substrings of the given ASCII decimal digits in starting-index order, including repeated substrings. Signal a domain error if length is less than one or greater than the number of digits, including for an empty input string.

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/series` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
