---
family: corpus
slot: humaneval-52-c
language: c2
corpus_language: c
revision: 1
base: 8f3e73b1596608f51326ea9fc110ac5eef37f5ad
base_files_sha256: eca12541c7710a6b5f15611bb904e170f2d5ad7f356deacdb455a8ba6f4ba8b8
cases_sha256: 6e7bca1bd7d8eaecb25b72ebfcc347b2efc49517b84a0e57415052c2e7ad5692
owned: 52.c
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/c2/humaneval-52-c.base/NOTICE.md
---
tier: flash
PATHS: 52.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=humaneval/52 kind=spec-impl

# below threshold (C)

## The task

Return True if all numbers in the list l are below threshold t.
>>> below_threshold([1, 2, 4, 10], 100)
True
>>> below_threshold([1, 20, 4, 10], 5)
False

## Interface

Implement the functions declared in `52.h` in `52.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef EX_52_H
#define EX_52_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

bool below_threshold(ex_list_int l, int64_t t);

#endif // EX_52_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/52` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
