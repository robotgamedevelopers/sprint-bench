---
family: corpus
slot: mbpp-414-rust
language: rust2
corpus_language: rust
revision: 1
base: 4e85719d756b857ca708e1148b4fb731a1070bce
base_files_sha256: d15ac08cfb77794d3f3e843e1b157d7092163abfe8876eea11ac3b6a0f9e1837
cases_sha256: 69d198263c8a97f5e5517a9278b2d6a4f83ded5c81053c82408881021a350495
owned: solution.rs
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/rust2/mbpp-414-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=mbpp/414 kind=spec-impl

# overlapping (Rust)

## The task

Write a function to check whether any value in a sequence exists in a sequence or not.

Return true exactly when the lists have a common integer. Both lists may be empty.

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn overlapping(list1: Vec<i64>, list2: Vec<i64>) -> bool
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/414` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
