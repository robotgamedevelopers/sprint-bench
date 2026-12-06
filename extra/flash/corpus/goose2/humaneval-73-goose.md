---
family: corpus
slot: humaneval-73-goose
language: goose2
corpus_language: goose
revision: 1
base: 7e9edd6118d46b9a211fc81adee88be12f22dd09
base_files_sha256: ff7485fbde5181e51b1ddf85b8f9c6e94058534f030b26c6c1c941f6c617604f
cases_sha256: 84464cbb8aef3f1ea860a09c5243ed25d3f67fdb299e80400d19b2af3d38547b
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/goose2/humaneval-73-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/73 kind=spec-impl

# smallest change (Goose)

## The task

Given an array arr of integers, find the minimum number of elements that
need to be changed to make the array palindromic. A palindromic array is an array that
is read the same backwards and forwards. In one change, you can change one element to any other element.

For example:
smallest_change([1,2,3,5,4,7,9,6]) == 4
smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
smallest_change([1, 2, 3, 2, 1]) == 0

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_smallest_change(arg_arr: const i64[]&) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/73` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
