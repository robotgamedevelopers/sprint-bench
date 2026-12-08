---
family: corpus
slot: ex-queen-attack-c
language: c2
corpus_language: c
revision: 1
base: 81b0ca93cb923cd727cb1e41f3bf99c8b026b272
base_files_sha256: 4083106365dbe04319f928ee0429b8d39fa769464e3359a9f123801df54796ef
cases_sha256: 177757813b9fdcffe9b6213b8d9526d6d0807ae8ebbd92454fbcda03fbbc8ce1
owned: queen_attack.c
licence: MIT
notice: extra/flash/corpus/c2/ex-queen-attack-c.base/NOTICE.md
---
tier: flash
PATHS: queen_attack.c
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=c2 source=exercism/queen-attack kind=spec-impl

# Queen Attack (C)

## The task

### Instructions

Given the position of two queens on a chess board, indicate whether or not they are positioned so that they can attack each other.

In the game of chess, a queen can attack pieces which are on the same row, column, or diagonal.

A chessboard can be represented by an 8 by 8 array.

So if you are told the white queen is at `c5` (zero-indexed at column 2, row 3) and the black queen at `f2` (zero-indexed at column 5, row 6), then you know that the set-up is like so:

![A chess board with two queens. Arrows emanating from the queen at c5 indicate possible directions of capture along file, rank and diagonal.](https://assets.exercism.org/images/exercises/queen-attack/queen-capture.svg)

You are also able to answer whether the queens can attack each other.
In this case, that answer would be yes, they can, because both pieces share a diagonal.

### Credit

The chessboard image was made by [habere-et-dispertire][habere-et-dispertire] using LaTeX and the [chessboard package][chessboard-package] by Ulrike Fischer.

[habere-et-dispertire]: https://exercism.org/profiles/habere-et-dispertire
[chessboard-package]: https://github.com/u-fischer/chessboard

## Interface

Implement the functions declared in `queen_attack.h` in `queen_attack.c` (C11, compiled with `cc -std=c11`, standard library only; do not edit the header):

```c
#ifndef QUEEN_ATTACK_H
#define QUEEN_ATTACK_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { int64_t *items; size_t len; } ex_list_int;

// validates a queen's position on the 8x8 board (rows and columns numbered 0 to 7): true when row and column are both in 0..7, an error otherwise
bool create(int64_t row, int64_t column, bool *out);

// white and black are two valid queens on different squares, each given as [row, column]; true when they share a row, a column or a diagonal
bool can_attack(ex_list_int white, ex_list_int black);

#endif // QUEEN_ATTACK_H
```

Types: `int` is `int64_t`; a list is a struct of `items` and `len`; a map is a struct of parallel `keys` and `values` arrays and `len` (key order does not matter, keys must be distinct). Arguments are read-only. Return strings and arrays in memory you allocate (`malloc`); the caller never frees them. An empty list may have `items == NULL`. Under `-std=c11` POSIX functions such as `strdup` are not declared: use `malloc` and `memcpy`.
A function with an `out` parameter returns `false` for an error (as the description says) and `true` with the result stored in `*out` otherwise.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.c) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/queen-attack` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
