---
family: corpus
slot: mbpp-292-c
language: c2
corpus_language: c
revision: 1
base: 1332e721adbda588b862a3f2d21486f4a0025261
base_files_sha256: c4cb81f13ff41dcc9a2998f0ca3133636b35beeed484028625518240a7332a13
cases_sha256: bfcf78de65b949df7c5047a8d48dff33f27d6e3bc6e04e88769e8da65bcc10fb
owned: 292.c
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/c2/mbpp-292-c.base/NOTICE.md
---
tier: flash
PATHS: 292.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=mbpp/292 kind=spec-impl

# find (C)

## The task

Write a function to find quotient of two numbers (rounded down to the nearest integer).

## Interface

Implement the functions declared in `292.h` in `292.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef CARDGEN_292_H
#define CARDGEN_292_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

int64_t find(int64_t n, int64_t m);

#endif // CARDGEN_292_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/292` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
