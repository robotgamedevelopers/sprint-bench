---
family: corpus
slot: ex-hamming-odin
language: odin
corpus_language: odin
revision: 1
base: debc61ee269307b9aa4ee782de26aaffe907c254
base_files_sha256: 6d656d40ae99ee3d24f8108221da0d36c4efe55c736ff396bc41962046424b9d
cases_sha256: cf3ee8dae6c65af425210dbac9a743a224f4f77310fae7a7068588a3609900be
owned: solution/solution.odin
licence: MIT
notice: extra/flash/corpus/odin/ex-hamming-odin.base/NOTICE.md
---
tier: flash
PATHS: solution/solution.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=exercism/hamming kind=spec-impl

# Hamming (Odin)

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

Implement these procedures in `solution/solution.odin`, package `solution`,
using Odin dev-2026-11 or newer and its standard library.

```odin
// the Hamming distance between two DNA strands; an error when their lengths differ
distance :: proc(strand1: string, strand2: string) -> (i64, bool)
// Input strings for this procedure are ASCII.
```

Integers are signed 64-bit. Lists and sets use slices. Set members must be unique. optional values use the built-in Maybe(T) union (nil means absent).
For a procedure with a second bool result, return true for a value and false for a declared error. The first result is ignored on error.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (driver_gate/main.odin) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
