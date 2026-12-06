---
family: corpus
slot: ex-hamming-lua
language: lua2
corpus_language: lua
revision: 1
base: 9422988f6648fd4ee0acdd50f71aced1a5bc9fce
base_files_sha256: 1b8a6f5cb403e90c1c43f764e7b4e3ac175dbe16826373b924a5dbfd59d6c2b1
cases_sha256: 8aa241512a6efac600379ddfdab64e591bb5b702f1752d65bc51a9f15ae6f709
owned: hamming.lua
licence: MIT
notice: extra/reserve/corpus/lua2/ex-hamming-lua.base/NOTICE.md
---
tier: flash
PATHS: hamming.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=exercism/hamming kind=spec-impl

# Hamming (Lua)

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

Return a module table in `hamming.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `distance(strand1: string, strand2: string) -> int` the Hamming distance between two DNA strands; an error when their lengths differ

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.
For a specified domain error, return nil and a message string as the second result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.lua) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism (MIT)); see `NOTICE.md`.
