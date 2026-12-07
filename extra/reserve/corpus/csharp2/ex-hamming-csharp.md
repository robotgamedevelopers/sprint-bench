---
family: corpus
slot: ex-hamming-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: f192be0b6db8383e6195b5ccbe4eccb89298e940
base_files_sha256: a471bd270e2e2f45a45a292e81155376630e62aec488dfb42fb501f90d8d795c
cases_sha256: 925ad9696a5fa360e70a6ea4ee775161f425a93fdbfe91682c76751765510380
owned: Solution.cs
licence: MIT
notice: extra/reserve/corpus/csharp2/ex-hamming-csharp.base/NOTICE.md
---
tier: flash
PATHS: Solution.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=exercism/hamming kind=spec-impl

# Hamming (C#)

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

Implement these static methods in class `Solution`, in `Solution.cs` (.NET 10, standard library).

```csharp
// the Hamming distance between two DNA strands; an error when their lengths differ
public static long @distance(string @strand1, string @strand2)
```

Lists and sets use arrays. Return each set member once. Maps use ordinal string keys. Integers are signed 64-bit values. The @ prefix escapes C# identifiers.
For a documented error, throw an ArgumentException or a subclass.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CaseRunner.csproj, tests/gate/Driver.cs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
