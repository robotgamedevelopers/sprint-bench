---
family: corpus
slot: mbpp-103-c
language: c2
corpus_language: c
revision: 1
base: db73d496c989fb15ab20c46e40dec252a1438b20
base_files_sha256: 1b81716f5d26e0078a139e9fe7920e5f64462bcab811cef2b7d07d1f39738c4e
cases_sha256: da01103140e7a2c5dce7c868203c96076d674ca10341b6c7f8a1e506f1ee73d1
owned: 103.c
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/c2/mbpp-103-c.base/NOTICE.md
---
tier: flash
PATHS: 103.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=mbpp/103 kind=spec-impl

# eulerian num (C)

## The task

For a positive integer n, return the number of permutations of 1 through n with exactly m descents. A descent is a position where the following element is smaller. The inputs n and m are nonnegative. Following the upstream public examples, return 0 whenever n is 0, including for (0, 0). Return 0 when m is at least n. Each expected result fits in a signed 64-bit integer.

## Interface

Implement the functions declared in `103.h` in `103.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef CARDGEN_103_H
#define CARDGEN_103_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

int64_t eulerian_num(int64_t n, int64_t m);

#endif // CARDGEN_103_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/103` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
