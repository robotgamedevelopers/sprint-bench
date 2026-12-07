---
family: corpus
slot: mbpp-606-c
language: c2
corpus_language: c
revision: 1
base: 6479eacc47b962abc6370bfda0930b5065e88009
base_files_sha256: 501e6df5db2405f4810495673f7f9a01a4df6ca0b2c7cd04a2ba245b66f9debd
cases_sha256: b6f559e97f0b312bde6ce1186f9d80266c00991af9ea3b4dcb708899943303b7
owned: 606.c
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/c2/mbpp-606-c.base/NOTICE.md
---
tier: flash
PATHS: 606.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=mbpp/606 kind=spec-impl

# radian degree (C)

## The task

Write a function to convert degrees to radians.

## Interface

Implement the functions declared in `606.h` in `606.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef EX_606_H
#define EX_606_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

double radian_degree(int64_t degree);

#endif // EX_606_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/606` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
