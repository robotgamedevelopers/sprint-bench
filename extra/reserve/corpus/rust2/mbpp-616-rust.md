---
family: corpus
slot: mbpp-616-rust
language: rust2
corpus_language: rust
revision: 1
base: 2a42dc1f579884beadb5b62a584aa1bcfd007148
base_files_sha256: e1c5506a932a40298b76bf0c6e7b5b6ed1556eeb4a7113a5edd032bcef0cafb3
cases_sha256: 752743fb1589f0871885d9707dddd8a1830b77f677a72902f87a4d1a90f73521
owned: solution.rs
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/rust2/mbpp-616-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=mbpp/616 kind=spec-impl

# tuple modulo (Rust)

## The task

Write a function which takes two tuples of the same length and performs the element wise modulo.

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn tuple_modulo(test_tup1: Vec<i64>, test_tup2: Vec<i64>) -> Vec<i64>
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/616` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
