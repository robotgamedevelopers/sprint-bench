---
family: corpus
slot: ex-hamming-java
language: java2
corpus_language: java
revision: 1
base: 4829347384931faf63f34f2fd6b88cc59c87d79a
base_files_sha256: 036037196acb1bd793f928f24ff7144d22b91a6e4ad1e8172599a1486dab8461
cases_sha256: 0622c345c0d14c5095f7739d4f4c0ec5bf226df62974da2667dbfbd329fa0c6d
owned: Solution.java
licence: MIT
notice: extra/reserve/corpus/java2/ex-hamming-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=exercism/hamming kind=spec-impl

# Hamming (Java)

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

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static long solve_distance(String arg_strand1, String arg_strand2)
```

Signal a declared input error with IllegalArgumentException. Its message is ignored.

solve_distance: the Hamming distance between two DNA strands; an error when their lengths differ

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism (MIT)); see `NOTICE.md`.
