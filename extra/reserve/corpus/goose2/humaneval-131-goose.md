---
family: corpus
slot: humaneval-131-goose
language: goose2
corpus_language: goose
revision: 1
base: 8deaa8ce8c967de8f57378e4cdc09beeb34761e1
base_files_sha256: 7fe8327fce8b1ba81cec8fd9084a51ba452e3c31867ce6993d90abd84e0f55ad
cases_sha256: e5287de697acfb23849a78345407d2696f6f3a1fb908e2d803813a42b38979e2
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/goose2/humaneval-131-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/131 kind=spec-impl

# digits (Goose)

## The task

Given a positive integer n, return the product of the odd digits.
Return 0 if all digits are even.
For example:
digits(1)  == 1
digits(4)  == 0
digits(235) == 15

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_digits(arg_n: i64) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/131` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
