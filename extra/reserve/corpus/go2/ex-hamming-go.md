---
family: corpus
slot: ex-hamming-go
language: go2
corpus_language: go
revision: 1
base: 8d3daa6e34cabfcc66ff294e8617dda394918d28
base_files_sha256: e6b7522ee95b43e5f0d1d504407e7f07ca1a02548db54fcedc0515ef17030a47
cases_sha256: 018f56fda02e887daf4f65466906ca9758cd861f66ef8541d9c597d97c091c77
owned: hamming.go
licence: MIT
notice: extra/reserve/corpus/go2/ex-hamming-go.base/NOTICE.md
---
tier: flash
PATHS: hamming.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/hamming kind=spec-impl

# Hamming (Go)

## The task

### Introduction

Your body is made up of cells that contain DNA.
Those cells regularly wear out and need replacing, which they achieve by dividing into daughter cells.
In fact, the average human body experiences about 10 quadrillion cell divisions in a lifetime!

When cells divide, their DNA replicates too.
Sometimes during this process mistakes happen and single pieces of DNA get encoded with the incorrect information.
If we compare two strands of DNA and count the differences between them, we can see how many mistakes occurred.
This is known as the "Hamming distance".

The Hamming distance is useful in many areas of science, not just biology, so it's a nice phrase to be familiar with :)

### Instructions

Calculate the Hamming distance between two DNA strands.

We read DNA using the letters C, A, G and T.
Two strands might look like this:

    GAGCCTACTAACGGGAT
    CATCGTAATGACGGCCT
    ^ ^ ^  ^ ^    ^^

They have 7 differences, and therefore the Hamming distance is 7.

### Implementation notes

The Hamming distance is only defined for sequences of equal length, so an attempt to calculate it between sequences of different lengths should not work.

## Interface

Implement these functions in `hamming.go`, package `hamming` (Go 1.26 or newer, standard library only):

```go
// Distance: the Hamming distance between two DNA strands; an error when their lengths differ
func Distance(strand1 string, strand2 string) (int, error)
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Where the description calls for an error, return a non-nil `error` (its text is not checked) and any value; otherwise return a nil error. Do not panic.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
