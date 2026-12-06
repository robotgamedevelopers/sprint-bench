---
family: corpus
slot: ex-scrabble-score-go
language: go2
corpus_language: go
revision: 1
base: 3db2dc3cca37bff385bd1ea893c14255b90db8a7
base_files_sha256: 35ad2f902cc744d47a10c137b25a0e84334f44600fbc87860b25aa81dfc189aa
cases_sha256: 70c9591d7562c98d29d7729e0adef2827aff846c510ae1a1a5e949877aabeb54
owned: scrabblescore.go
licence: MIT
notice: extra/reserve/corpus/go2/ex-scrabble-score-go.base/NOTICE.md
---
tier: flash
PATHS: scrabblescore.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/scrabble-score kind=spec-impl

# Scrabble Score (Go)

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

Implement these functions in `scrabblescore.go`, package `scrabblescore` (Go 1.26 or newer, standard library only):

```go
// Score: Score an ASCII word using the table in the instructions. Ignore letter case. The empty word scores zero.
func Score(word string) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/scrabble-score` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
