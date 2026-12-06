---
family: corpus
slot: ex-parallel-letter-frequency-c
language: c2
corpus_language: c
revision: 1
base: 0b7b550eef47f1ae1970b52a2d9379c167e97ecc
base_files_sha256: bf9426795a5f8bed2ff13c617f901280490266782a3adc4b2f426abf74a45228
cases_sha256: a4b6858088f70be67fefd4e7d94d0bf1202ba0522108cec8effb17e4ccbb8167
owned: parallel_letter_frequency.c
licence: MIT
notice: extra/flash/corpus/c2/ex-parallel-letter-frequency-c.base/NOTICE.md
---
tier: flash
PATHS: parallel_letter_frequency.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=exercism/parallel-letter-frequency kind=spec-impl

# Parallel Letter Frequency (C)

## The task

### Instructions

Count the frequency of letters in texts using parallel computation.

Parallelism is about doing things in parallel that can also be done sequentially.
A common example is counting the frequency of letters.
Employ parallelism to calculate the total frequency of each letter in a list of texts.

## Interface

Implement the functions declared in `parallel_letter_frequency.h` in `parallel_letter_frequency.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef PARALLEL_LETTER_FREQUENCY_H
#define PARALLEL_LETTER_FREQUENCY_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { char **items; size_t len; } ex_list_string;
typedef struct { char **keys; int64_t *values; size_t len; } ex_map_int;

// how many times each letter occurs across all texts, keyed by the lower-cased letter (one character); digits, whitespace and punctuation are not letters and are not counted. The only non-ASCII characters in any case are letters with no upper/lower case distinction (such as 本 or ほ) or that are already lower case (φ, ø); each counts as itself
ex_map_int calculate_frequencies(ex_list_string texts);

#endif // PARALLEL_LETTER_FREQUENCY_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/parallel-letter-frequency` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
