---
family: corpus
slot: ex-knapsack-c
language: c2
corpus_language: c
revision: 1
base: 54fc8c88ca1fa51b3c748cd6350156e473fee583
base_files_sha256: 4e4818072ca6a33253072dc46809d1152661f8e44369faf01b1e2ca91c86b0d6
cases_sha256: c6ce290a8026cd1333b556109b16d68f6705c71f74ae1ae13973e0c9b4eaa2e7
owned: knapsack.c
licence: MIT
notice: extra/reserve/corpus/c2/ex-knapsack-c.base/NOTICE.md
---
tier: flash
PATHS: knapsack.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=exercism/knapsack kind=spec-impl

# Knapsack (C)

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

Implement the functions declared in `knapsack.h` in `knapsack.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef KNAPSACK_H
#define KNAPSACK_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// the largest total value of a selection of items whose total weight is at most maximum_weight, each item taken at most once; item i has weight weights[i] and value values[i] (the two lists have the same length, every weight and value is positive); 0 when nothing fits
int64_t maximum_value(int64_t maximum_weight, ex_list_int weights, ex_list_int values);

#endif // KNAPSACK_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/knapsack` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
