---
family: corpus
slot: mbpp-432-c
language: c2
corpus_language: c
revision: 1
base: 5d0d272a68ba42d4fac2d37f5a0da717edaa3b2b
base_files_sha256: 0d1dd673fe164944ce3a07e240b02c74278269d10886db4f934551b49a845343
cases_sha256: 3610f78a86c8e19b89cbc6d86390d1e900a8012da1a15e8e6d7577df2fb5519b
owned: 432.c
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/c2/mbpp-432-c.base/NOTICE.md
---
tier: flash
PATHS: 432.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=mbpp/432 kind=spec-impl

# median trapezium (C)

## The task

Write a function to find the median length of a trapezium.

## Interface

Implement the functions declared in `432.h` in `432.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef CARDGEN_432_H
#define CARDGEN_432_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

double median_trapezium(int64_t base1, int64_t base2, int64_t height);

#endif // CARDGEN_432_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/432` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
