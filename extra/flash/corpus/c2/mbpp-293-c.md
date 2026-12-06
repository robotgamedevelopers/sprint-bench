---
family: corpus
slot: mbpp-293-c
language: c2
corpus_language: c
revision: 1
base: f6f4df288ab9d33ef1d8299e5c4515a535c0b7fd
base_files_sha256: 50c0c2d24b3e80a4d6c61039a7093d5d92e0260a7591aadc700f553a8fd2f175
cases_sha256: 291bb478142caa688cbf5fe878e80355605d751692a0b12bb6e6d8465d2a6ee5
owned: 293.c
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/c2/mbpp-293-c.base/NOTICE.md
---
tier: flash
PATHS: 293.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=mbpp/293 kind=spec-impl

# otherside rightangle (C)

## The task

Given positive integer lengths w and h of the two perpendicular legs of a right triangle, return the length of its hypotenuse.

## Interface

Implement the functions declared in `293.h` in `293.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef EX_293_H
#define EX_293_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

double otherside_rightangle(int64_t w, int64_t h);

#endif // EX_293_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/293` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
