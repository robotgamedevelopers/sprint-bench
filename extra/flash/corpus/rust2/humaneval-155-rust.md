---
family: corpus
slot: humaneval-155-rust
language: rust2
corpus_language: rust
revision: 1
base: 4f36a5f8fe3497802ef1addca5fd0cdc1faa6014
base_files_sha256: 9c93e8ef1431903ebd6e32e7ea611d309edd8e88dd5e049a82bdbf9835b381c4
cases_sha256: d4f402bce92da9548332c9f180b660a1a570acd846c8029290a984d7e4baafee
owned: solution.rs
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/rust2/humaneval-155-rust.base/NOTICE.md
---
tier: flash
PATHS: solution.rs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=rust2 source=humaneval/155 kind=spec-impl

# even odd count (Rust)

## The task

Given an integer. return a tuple that has the number of even and odd digits respectively.

Example:
   even_odd_count(-12) ==> (1, 1)
   even_odd_count(123) ==> (1, 2)

## Interface

Implement the following functions in `solution.rs` with Rust 1.98 or newer, edition 2021, using the standard library.

```rust
pub fn even_odd_count(num: i64) -> (i64, i64,)
```

Arguments and results are owned. Sets use `Vec<T>` with one entry per distinct element. Maps use `BTreeMap<String, T>`. For a fallible function, return `Err(String)` for a declared error. A panic fails the case.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.rs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/155` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
