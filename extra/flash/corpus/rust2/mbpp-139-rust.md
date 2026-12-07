---
family: corpus
slot: mbpp-139-rust
language: rust2
corpus_language: rust
revision: 1
base: 137a009ea1ae0eca33921fbbdbaf07866b30adee
base_files_sha256: 24f9a7c1f90c0fdb6125bf44f621f0e8d7a3905bda6d67453fc99f0fc2dc3067
cases_sha256: 3c39cc7fbdb97ea23a566257fd101d07213923b99526e094f7f2809d4a500d35
owned: solution.rs
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/rust2/mbpp-139-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=mbpp/139 kind=spec-impl

# circle circumference (Rust)

## The task

Write a function to find the circumference of a circle.

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn circle_circumference(r: i64) -> f64
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/139` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
