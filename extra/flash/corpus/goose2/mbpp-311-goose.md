---
family: corpus
slot: mbpp-311-goose
language: goose2
corpus_language: goose
revision: 1
base: 812a9f193a4d242297a1d56d231991152cc3115b
base_files_sha256: 5ec01379e619eb6356c524d36d4a306db2c9bf9075d7482c25bb3da48d2042b3
cases_sha256: b7c96a9dcc10f38bf23b9434f3fedd6d4377e83a25ca14861efa93f187bf1d5d
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-311-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/311 kind=spec-impl

# set left most unset bit (Goose)

## The task

For a nonnegative integer, set the highest zero bit below its leading one bit. If no such bit exists, return the original number, including for zero.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_set_left_most_unset_bit(arg_n: i64) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/311` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
