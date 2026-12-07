---
family: corpus
slot: humaneval-131-c
language: c2
corpus_language: c
revision: 1
base: 038eb74d8a10a26184eed256aa785be1cdcf74ee
base_files_sha256: 678cd0e6b89f946c22493712d1e45791d15fce75578638cab3f4253ab887c683
cases_sha256: d2aa9a1311f3d6abd1f54a6425643c771783cdd14b3742a26b0732f0ac62fd2f
owned: 131.c
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/c2/humaneval-131-c.base/NOTICE.md
---
tier: flash
PATHS: 131.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=humaneval/131 kind=spec-impl

# digits (C)

## The task

Given a positive integer n, return the product of the odd digits.
Return 0 if all digits are even.
For example:
digits(1)  == 1
digits(4)  == 0
digits(235) == 15

## Interface

Implement the functions declared in `131.h` in `131.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef EX_131_H
#define EX_131_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

int64_t digits(int64_t n);

#endif // EX_131_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/131` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
