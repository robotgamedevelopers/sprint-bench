---
family: corpus
slot: ex-queen-attack-go
language: go2
corpus_language: go
revision: 1
base: 28cc483c12c74bfd085f8487206e4fcb7cfbe91d
base_files_sha256: da0717fb2acf8bff9d104514ab89753d47569d51c9b4e263ff202e4f75243b44
cases_sha256: 918047cba9bb132cb30f34f572a950e2922cb6bb75c9ed7badbc600472351119
owned: queenattack.go
licence: MIT
notice: extra/flash/corpus/go2/ex-queen-attack-go.base/NOTICE.md
---
tier: flash
PATHS: queenattack.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/queen-attack kind=spec-impl

# Queen Attack (Go)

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

Implement these functions in `queenattack.go`, package `queenattack` (Go 1.26 or newer, standard library only):

```go
// Create: validates a queen's position on the 8x8 board (rows and columns numbered 0 to 7): true when row and column are both in 0..7, an error otherwise
func Create(row int, column int) (bool, error)

// CanAttack: white and black are two valid queens on different squares, each given as [row, column]; true when they share a row, a column or a diagonal
func CanAttack(white []int, black []int) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Where the description calls for an error, return a non-nil `error` (its text is not checked) and any value; otherwise return a nil error. Do not panic.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/queen-attack` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
