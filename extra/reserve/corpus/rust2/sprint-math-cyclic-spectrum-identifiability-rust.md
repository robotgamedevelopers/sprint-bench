---
family: corpus
slot: sprint-math-cyclic-spectrum-identifiability-rust
language: rust2
corpus_language: rust
revision: 1
base: 9f8dcea3d1a9e510e44c96bd1c2428899877363a
base_files_sha256: 71520469933267ea4bd5b4e02ea3146b494bf8968626204676248c97a3a63fbd
cases_sha256: f45719281a71338d7de6213f78249463de13afd416bd2f72cb1a6740e2dbc1b6
owned: solution.rs
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/rust2/sprint-math-cyclic-spectrum-identifiability-rust.base/NOTICE.md
---
tier: beyond
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (Rust)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn cyclic_fibers(k: i64, counts: Vec<i64>) -> String
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `sprint-math/cyclic-spectrum-identifiability` at `8b01ef1fbc96` (AGPL-3.0-or-later, Stella (Sprint Bench contributor)); see `NOTICE.md`.
