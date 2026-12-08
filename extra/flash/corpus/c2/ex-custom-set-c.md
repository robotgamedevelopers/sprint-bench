---
family: corpus
slot: ex-custom-set-c
language: c2
corpus_language: c
revision: 1
base: 0969583e1ce01734befbd9d204fa9465d418839a
base_files_sha256: 33bf74a2fb5c3c46548cb75defd9a36dac05aa0d25d62797d9305b15ef06ba7d
cases_sha256: 972733937a18dcc1b01553307f7c9e06115642e41872b5a7c148ffdc937f8848
owned: custom_set.c
licence: MIT
notice: extra/flash/corpus/c2/ex-custom-set-c.base/NOTICE.md
---
tier: flash
PATHS: custom_set.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=exercism/custom-set kind=spec-impl

# Custom Set (C)

## The task

### Instructions

Create a custom set type.

Sometimes it is necessary to define a custom data structure of some type, like a set.
In this exercise you will define your own set.
How it works internally doesn't matter, as long as it behaves like a set of unique elements.

## Interface

Implement the functions declared in `custom_set.h` in `custom_set.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef CUSTOM_SET_H
#define CUSTOM_SET_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// whether the set has no elements; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool is_empty(ex_list_int set);

// whether element is in the set; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool contains(ex_list_int set, int64_t element);

// whether every element of set1 is in set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool is_subset(ex_list_int set1, ex_list_int set2);

// whether set1 and set2 share no element; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool is_disjoint(ex_list_int set1, ex_list_int set2);

// whether set1 and set2 have the same elements; a set is given as a list of integers in any order; a value repeated in the list is the same single element
bool is_equal(ex_list_int set1, ex_list_int set2);

// the set with element added; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
ex_list_int add_element(ex_list_int set, int64_t element);

// the elements in both set1 and set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
ex_list_int intersection(ex_list_int set1, ex_list_int set2);

// the elements of set1 that are not in set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
ex_list_int difference(ex_list_int set1, ex_list_int set2);

// the elements in set1 or set2 or both; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
ex_list_int union_of(ex_list_int set1, ex_list_int set2);

#endif // CUSTOM_SET_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/custom-set` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
