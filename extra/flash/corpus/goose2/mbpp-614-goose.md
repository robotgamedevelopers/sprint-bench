---
family: corpus
slot: mbpp-614-goose
language: goose2
corpus_language: goose
revision: 1
base: d1c6c66f01d5285efddae632664255136a7c0da1
base_files_sha256: eb6aa68bc64414f2566aef07b3cff2a46e083e55243fe33b46d37286cb875ece
cases_sha256: bbfc952a52297f7b80855c95872560464f1a3bff1c999b9b25211c351521cbbf
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-614-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/614 kind=spec-impl

# cummulative sum (Goose)

## The task

Write a function to find the cumulative sum of all the values that are present in the given tuple list.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_cummulative_sum(arg_test_list: const i64[][]&) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/614` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
