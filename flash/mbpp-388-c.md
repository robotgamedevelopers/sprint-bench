# highest Power of 2 (C)

## The task

Write a function to find the highest power of 2 that is less than or equal to n.

The input n is a positive integer.

## Interface

Implement the functions declared in `388.h` in `388.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef CARDGEN_388_H
#define CARDGEN_388_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

int64_t highest_power_of_2(int64_t n);

#endif // CARDGEN_388_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/388` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.

[Full card](../extra/flash/corpus/c2/mbpp-388-c.md) · [Starter files](../extra/flash/corpus/c2/mbpp-388-c.base/)
