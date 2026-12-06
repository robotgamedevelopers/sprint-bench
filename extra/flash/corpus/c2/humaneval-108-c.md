---
family: corpus
slot: humaneval-108-c
language: c2
corpus_language: c
revision: 1
base: a49613732107ce0ae44f8b0e2968b318c784dcff
base_files_sha256: 27ead2d89fcf3c9143b0babe070e050cf02f5aaa3273d1632fb0fb66f55e5800
cases_sha256: 2ebce758eadf3204ebd3dbe16850cae677078518daac58d8a17542f6e50c4bd2
owned: 108.c
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/c2/humaneval-108-c.base/NOTICE.md
---
tier: flash
PATHS: 108.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=humaneval/108 kind=spec-impl

# count nums (C)

## The task

Write a function count_nums which takes an array of integers and returns
the number of elements which has a sum of digits > 0.
If a number is negative, then its first signed digit will be negative:
e.g. -123 has signed digits -1, 2, and 3.
>>> count_nums([]) == 0
>>> count_nums([-1, 11, -11]) == 1
>>> count_nums([1, 1, 2]) == 3

## Interface

Implement the functions declared in `108.h` in `108.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef EX_108_H
#define EX_108_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

int64_t count_nums(ex_list_int arr);

#endif // EX_108_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/108` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
