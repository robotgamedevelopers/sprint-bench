---
family: corpus
slot: exercism-knapsack-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: be439093b2ae74a2ddc9e0b9658436ecb5075298
base_files_sha256: 47b3c07154cd849d41c5ac2e2ed7ad6e2684a7cd758dd97cc684c2b7b845bb5e
cases_sha256: c634a5680754b3f45ddb13dcd37c94eab3ba10f27616c4394f44db8a8b63f184
owned: solution.gd
licence: MIT
notice: extra/reserve/corpus/gdscript/exercism-knapsack-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=exercism/knapsack kind=spec-impl

# Knapsack (GDScript)

## The task

### Introduction

Lhakpa is a [Sherpa][sherpa] mountain guide and porter.
After months of careful planning, the expedition Lhakpa works for is about to leave.
She will be paid the value she carried to the base camp.

In front of her are many items, each with a value and weight.
Lhakpa would gladly take all of the items, but her knapsack can only hold so much weight.

[sherpa]: https://en.wikipedia.org/wiki/Sherpa_people#Mountaineering

### Instructions

Your task is to determine which items to take so that the total value of her selection is maximized, taking into account the knapsack's carrying capacity.

Items will be represented as a list of items.
Each item will have a weight and value.
All values given will be strictly positive.
Lhakpa can take only one of each item.

For example:

```text
Items: [
  { "weight": 5, "value": 10 },
  { "weight": 4, "value": 40 },
  { "weight": 6, "value": 30 },
  { "weight": 4, "value": 50 }
]

Knapsack Maximum Weight: 10
```

For the above, the first item has weight 5 and value 10, the second item has weight 4 and value 40, and so on.
In this example, Lhakpa should take the second and fourth item to maximize her value, which, in this case, is 90.
She cannot get more than 90 as her knapsack has a weight limit of 10.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_maximum_value(arg_maximum_weight: int, arg_weights: Array, arg_values: Array) -> int:
```

- `solve_maximum_value` returns `int`. the largest total value of a selection of items whose total weight is at most maximum_weight, each item taken at most once; item i has weight weights[i] and value values[i] (the two lists have the same length, every weight and value is positive); 0 when nothing fits

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/knapsack` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
