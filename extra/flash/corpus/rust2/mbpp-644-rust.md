---
family: corpus
slot: mbpp-644-rust
language: rust2
corpus_language: rust
revision: 1
base: 5082a7e7f46b0a838a0318fcd19e9660765bdcdb
base_files_sha256: fb635b0f5ebaead660a7f3808112ac0378d1eae2315be70df4355265584d1e22
cases_sha256: 665cf66b96e3693bea803bbe1324398f3753f72635921e867670579ecfde4788
owned: solution.rs
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/rust2/mbpp-644-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=mbpp/644 kind=spec-impl

# reverse Array Upto K (Rust)

## The task

Write a python function to reverse an array upto a given position.

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn reverse_array_upto_k(input: Vec<i64>, k: i64) -> Vec<i64>
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/644` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
