---
family: corpus
slot: sprint-math-cyclic-spectrum-identifiability-c
language: c2
corpus_language: c
revision: 1
base: 03de6c1cc87372afa037608c2416fabd0b2b4425
base_files_sha256: 62ff780682a203ca89eea7ce317db743eb18ab77ab2556a5479b6a216bcbb4ae
cases_sha256: 8141dc1e7408228c9d4e5c00f426f8f8776eedce5757fbe22dcc1c2d9afeb364
owned: cyclic_spectrum_identifiability.c
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/c2/sprint-math-cyclic-spectrum-identifiability-c.base/NOTICE.md
---
tier: beyond
PATHS: cyclic_spectrum_identifiability.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (C)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement the functions declared in `cyclic_spectrum_identifiability.h` in `cyclic_spectrum_identifiability.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef CYCLIC_SPECTRUM_IDENTIFIABILITY_H
#define CYCLIC_SPECTRUM_IDENTIFIABILITY_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

char *cyclic_fibers(int64_t k, ex_list_int counts);

#endif // CYCLIC_SPECTRUM_IDENTIFIABILITY_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `sprint-math/cyclic-spectrum-identifiability` at `8b01ef1fbc96` (AGPL-3.0-or-later, Stella (Sprint Bench contributor)); see `NOTICE.md`.
