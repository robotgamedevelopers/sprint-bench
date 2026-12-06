---
family: corpus
slot: humaneval-42-goose
language: goose2
corpus_language: goose
revision: 1
base: 40449b7fdf59bcf63b039e2e0b9307564464239e
base_files_sha256: 613233bef73c092bf22652976e9bcfd844d9cbd64ecbfb0fa0c88bbdee820bc9
cases_sha256: 6a3a21eb168d8d62955342be69e770afcd77e0be59ad6cf40028c4ba1b046b73
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/goose2/humaneval-42-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/42 kind=spec-impl

# incr list (Goose)

## The task

Return list with elements incremented by 1.
>>> incr_list([1, 2, 3])
[2, 3, 4]
>>> incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123])
[6, 4, 6, 3, 4, 4, 10, 1, 124]

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_incr_list(arg_l: const i64[]&) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/42` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
