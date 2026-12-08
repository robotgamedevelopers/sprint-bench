---
family: corpus
slot: ex-majority-element-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 768652c31a5c472d169017cba2497d1fc8758755
base_files_sha256: ffdd1b24c61b1b82ea6fa22320d120af143b535923c2bfeb9b392b7e0587dcf0
cases_sha256: c73289eaa148b8bc10d574105bbcf38143ea056fc12e4aae0894f9d5d503ff45
owned: solution.gd
licence: MIT
notice: extra/flash/corpus/gdscript/ex-majority-element-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=exercism/majority-element kind=spec-impl

# Majority Element (GDScript)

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

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_majority_finder(arg_colors: Array) -> String:
```

- `solve_majority_finder` returns `string`. the color occurring more than half the time, or "" when there is none

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/unison `exercises/practice/majority-element` at `5a9fe660f0ee` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
