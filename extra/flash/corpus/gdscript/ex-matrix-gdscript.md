---
family: corpus
slot: ex-matrix-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 8bd472b78cd9a44632e82f145a3de7d6c9754062
base_files_sha256: ce320e4dbd269289b1ece722052091cb67ba13dc85e9b74b91683d3967bb6027
cases_sha256: dcee802b2b35eabeee17d36bf2f346fa7976c1c9955903b96c3759c7a3861ef7
owned: solution.gd
licence: MIT
notice: extra/flash/corpus/gdscript/ex-matrix-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=exercism/matrix kind=spec-impl

# Matrix (GDScript)

## The task

### Instructions

Given a string representing a matrix of numbers, return the rows and columns of that matrix.

So given a string with embedded newlines like:

```text
9 8 7
5 3 2
6 6 7
```

representing this matrix:

```text
    1  2  3
  |---------
1 | 9  8  7
2 | 5  3  2
3 | 6  6  7
```

your code should be able to spit out:

- A list of the rows, reading each row left-to-right while moving top-to-bottom across the rows,
- A list of the columns, reading each column top-to-bottom while moving from left-to-right.

The rows for our example matrix:

- 9, 8, 7
- 5, 3, 2
- 6, 6, 7

And its columns:

- 9, 5, 6
- 8, 3, 6
- 7, 2, 7

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_row(arg_matrix: String, arg_index: int) -> Array:
static func solve_column(arg_matrix: String, arg_index: int) -> Array:
```

- `solve_row` returns `list<int>`. row number index (1-based) of matrix: rows are separated by \n, numbers in a row by single spaces; every number is a non-negative integer and index is always in range
- `solve_column` returns `list<int>`. column number index (1-based) of matrix, read top to bottom (same format as row; the matrix is rectangular)

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/matrix` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
