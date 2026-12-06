---
family: corpus
slot: ex-hamming-goose
language: goose2
corpus_language: goose
revision: 1
base: 22bf80b5ca9677b1cfbbf1904b707502296edafc
base_files_sha256: 993b4c560ca749c03f19526201fdad8a2a46009b595fdeceb9b806864def5c9b
cases_sha256: 98962e2b7c7599fb636b64df18a9aa831f389a5511aa69e01e046b8542d1b60a
owned: solution.goose
licence: MIT
notice: extra/reserve/corpus/goose2/ex-hamming-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=exercism/hamming kind=spec-impl

# Hamming (Goose)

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

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
// the Hamming distance between two DNA strands; an error when their lengths differ
fn solve_distance(arg_strand1: const u8[]&, arg_strand2: const u8[]&) -> i64, bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.
For functions returning a second result, return true for success or false for a domain error. The first result is ignored on error.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
