---
family: corpus
slot: mbpp-803-goose
language: goose2
corpus_language: goose
revision: 1
base: a86077b207ed0e2cc5f283a75638b10f6ee6f867
base_files_sha256: 93c7774168287d5442c261bb9d7747f5d16d8c4ccfb05b5339e9b75a4ff88a0d
cases_sha256: 5c548cdb9e41fd72a180c391e799a2b40b6aac7c60666d6108b7792b6edf2d13
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-803-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/803 kind=spec-impl

# is perfect square (Goose)

## The task

Write a function to check whether the given number is a perfect square or not.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_is_perfect_square(arg_n: i64) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/803` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
