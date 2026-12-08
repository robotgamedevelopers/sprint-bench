---
family: corpus
slot: ex-knapsack-python
language: python2
corpus_language: python
revision: 1
base: bb2e6869701a6233ab8ec41d832c92f2a75603e1
base_files_sha256: 24d1e7a98284bbcc76d85ddf6bd3349f3a62d5edf3e0bef24d09b913cefd184f
cases_sha256: ec1f26a5962ac1905280511aa0a6c2e96af015fcab1e7feb01fe84f7f958b8cb
owned: knapsack.py
licence: MIT
notice: extra/flash/corpus/python2/ex-knapsack-python.base/NOTICE.md
---
tier: flash
PATHS: knapsack.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=exercism/knapsack kind=spec-impl

# Knapsack (Python)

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

Implement these functions in `knapsack.py` (Python 3.11 or newer, standard library only):

```python
def maximum_value(maximum_weight: int, weights: list[int], values: list[int]) -> int:
    """the largest total value of a selection of items whose total weight is at most maximum_weight, each item taken at most once; item i has weight weights[i] and value values[i] (the two lists have the same length, every weight and value is positive); 0 when nothing fits"""
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/knapsack` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
