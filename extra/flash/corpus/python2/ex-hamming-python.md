---
family: corpus
slot: ex-hamming-python
language: python2
corpus_language: python
revision: 1
base: 87436198a184d9d4dd1926ee1d37e4e368d2eaad
base_files_sha256: 4034377d67c0378eeb0e925cdee0c6e8598ff8efddebc9c209f0880ac5430669
cases_sha256: d01651fa38a474fef6f90264d8919cdf5fc5e29705d6fe6d04ba4a2209be6cd1
owned: hamming.py
licence: MIT
notice: extra/flash/corpus/python2/ex-hamming-python.base/NOTICE.md
---
tier: flash
PATHS: hamming.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=exercism/hamming kind=spec-impl

# Hamming (Python)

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

Implement these functions in `hamming.py` (Python 3.11 or newer, standard library only):

```python
def distance(strand1: str, strand2: str) -> int:
    """the Hamming distance between two DNA strands; an error when their lengths differ"""
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Where the description calls for an error, raise `ValueError` (the message is not checked). Raise nothing else.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
