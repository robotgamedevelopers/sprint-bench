---
family: corpus
slot: ex-hamming-zig
language: zig
corpus_language: zig
revision: 1
base: 27e62bcc845cc6069305c6d08caa887299a85ed5
base_files_sha256: 0373d59f0f79832ada7985ccda2a4520cb6f0a68ea436b15fbe2406a8e9535e0
cases_sha256: 4d1ddf20a8b552f649fd3c80af8201f5702a8dcb3a0bb74e8146a789fdbbd771
owned: solution.zig
licence: MIT
notice: extra/flash/corpus/zig/ex-hamming-zig.base/NOTICE.md
---
tier: flash
PATHS: solution.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=exercism/hamming kind=spec-impl

# Hamming (Zig)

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

Implement the following public functions in `solution.zig` using Zig 0.17.1.

```zig
// the Hamming distance between two DNA strands; an error when their lengths differ
pub fn @"distance"(@"strand1": []const u8, @"strand2": []const u8) anyerror!i64
```

Strings are UTF-8 byte slices. Lists and sets are slices. Set elements must be unique. Maps use UTF-8 string keys. Return an error from an error-union function when requested. Keep returned slices and map storage valid after the call. Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate_driver.zig) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
