---
family: corpus
slot: mbpp-92-c
language: c2
corpus_language: c
revision: 1
base: 7ddf62af1cf0aa1a351574b8901951ff5a2c061e
base_files_sha256: 06b6d256ada93d3b7c26328a74b2ac6ad7886af066b724dbfa1a7aa6d6f0d292
cases_sha256: 4ac8cc5631866387d457c73f41b4774386f5350244f0412755cf52195b270a25
owned: 92.c
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/c2/mbpp-92-c.base/NOTICE.md
---
tier: flash
PATHS: 92.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=mbpp/92 kind=spec-impl

# is undulating (C)

## The task

Write a function to check whether the given number is undulating or not.

The input is a nonnegative integer. Its decimal digits must alternate between exactly two distinct digits.

## Interface

Implement the functions declared in `92.h` in `92.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef CARDGEN_92_H
#define CARDGEN_92_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

bool is_undulating(int64_t n);

#endif // CARDGEN_92_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/92` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
