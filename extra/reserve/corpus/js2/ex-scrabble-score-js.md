---
family: corpus
slot: ex-scrabble-score-js
language: js2
corpus_language: js
revision: 1
base: d651e213ec85b3ffe02fc277ec676b5f99deff8a
base_files_sha256: dca8906c982198ffeabbd793eeb0af939f1f169a2293199adb0a0c04e5e95a5b
cases_sha256: eb98cc16ae6b6e999351d07e4044da3a9db71b9758826d80bbbd4b5cbb5c7954
owned: solution.js
licence: MIT
notice: extra/reserve/corpus/js2/ex-scrabble-score-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=exercism/scrabble-score kind=spec-impl

# Scrabble Score (JavaScript)

## The task

### Introduction

[Scrabble][wikipedia] is a word game where players place letter tiles on a board to form words.
Each letter has a value.
A word's score is the sum of its letters' values.

[wikipedia]: https://en.wikipedia.org/wiki/Scrabble

### Instructions

Your task is to compute a word's Scrabble score by summing the values of its letters.

The letters are valued as follows:

| Letter                       | Value |
| ---------------------------- | ----- |
| A, E, I, O, U, L, N, R, S, T | 1     |
| D, G                         | 2     |
| B, C, M, P                   | 3     |
| F, H, V, W, Y                | 4     |
| K                            | 5     |
| J, X                         | 8     |
| Q, Z                         | 10    |

For example, the word "cabbage" is worth 14 points:

- 3 points for C
- 1 point for A
- 3 points for B
- 3 points for B
- 1 point for A
- 2 points for G
- 1 point for E

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `score(word: string) -> int` — Score an ASCII word using the table in the instructions. Ignore letter case. The empty word scores zero.

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/scrabble-score` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
