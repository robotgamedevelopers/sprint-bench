---
family: corpus
slot: humaneval-157-rust
language: rust2
corpus_language: rust
revision: 1
base: 0460ad1a8b3b426ea5ac2bf258a737fd3db808c8
base_files_sha256: be5d4705741a68486333b9ebccfb57d59bfdbbfbc1b6d963b68ddf51331dfba7
cases_sha256: 68db26da1ece3984ea5f679cabbee04de17953f4b04acd9823cc87df05cf5023
owned: solution.rs
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/rust2/humaneval-157-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=humaneval/157 kind=spec-impl

# right angle triangle (Rust)

## The task

Given the lengths of the three sides of a triangle. Return True if the three
sides form a right-angled triangle, False otherwise.
A right-angled triangle is a triangle in which one angle is right angle or 
90 degree.
Example:
right_angle_triangle(3, 4, 5) == True
right_angle_triangle(1, 2, 3) == False

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn right_angle_triangle(a: i64, b: i64, c: i64) -> bool
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/157` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
