---
family: corpus
slot: mbpp-420-rust
language: rust2
corpus_language: rust
revision: 1
base: 0883b558f85e923eaebab892f587190381f45863
base_files_sha256: a64e15e9d6572183029528a338b70d021c8939224de0ad0c53e32d26e050f78a
cases_sha256: a832cacf2eaa452346e0a3b983fce3d8f0890556a197d2a406910ca056cfbff1
owned: solution.rs
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/rust2/mbpp-420-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=mbpp/420 kind=spec-impl

# cube Sum (Rust)

## The task

Write a python function to find the cube sum of first n even natural numbers.

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn cube_sum(n: i64) -> i64
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/420` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
