---
family: corpus
slot: ex-hamming-rust
language: rust2
corpus_language: rust
revision: 1
base: 06c24ff8019df469f7a652c1cfbd5b59c929d695
base_files_sha256: 1ab373210bc57f1bee744bbab08dab7e96380ec5f77a80e02f6e5992a8bc8ad6
cases_sha256: 9629bfca0b5fbe57f5bd90364a46e04850d9617b0ef7d032dc0faea61d69a5e3
owned: solution.rs
licence: MIT
notice: panels/v0.1.0-inputs/corpus/rust2/ex-hamming-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=exercism/hamming kind=spec-impl

# Hamming (Rust)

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

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
// the Hamming distance between two DNA strands; an error when their lengths differ
pub fn distance(strand1: String, strand2: String) -> Result<i64, String>
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/hamming` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism (MIT)); see `NOTICE.md`.
