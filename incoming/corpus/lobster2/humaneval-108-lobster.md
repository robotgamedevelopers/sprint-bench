---
family: corpus
slot: humaneval-108-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 45cfa2351dadd2fee04083e9775246125f3b9409
base_files_sha256: 13913fe8fdaa52f4788072f7edda16ead82b81ff36fa21f47979ba43b6ed61bb
cases_sha256: 4ab48935e58bc38ebb2ec041e41e6f89ea16625991ab0ae569101282c45cef6f
owned: solution.lobster
licence: Apache-2.0 AND MIT
notice: incoming/corpus/lobster2/humaneval-108-lobster.base/NOTICE.md
---
tier: flash
PATHS: solution.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=humaneval/108 kind=spec-impl

# count nums (Lobster)

## The task

Write a function count_nums which takes an array of integers and returns
the number of elements which has a sum of digits > 0.
If a number is negative, then its first signed digit will be negative:
e.g. -123 has signed digits -1, 2, and 3.
>>> count_nums([]) == 0
>>> count_nums([-1, 11, -11]) == 1
>>> count_nums([1, 1, 2]) == 3

## Interface

Implement the following functions in `solution.lobster` using Lobster v2026.8 (compiler acc66d71). Import `card_types.lobster` for the supplied types.

```lobster
def solve_count_nums(arg_arr: [int]) -> int
```

Integers are signed 64-bit, floats are binary64 and strings are UTF-8. Lists and sets use vectors. An optional is a vector containing zero or one element. Maps use the standard string-keyed dictionary. Tuple classes in `card_types.lobster` have fields item0, item1 and so on. A two-result function returns a success flag and its value. On a specified domain error, return false with a correctly typed placeholder. Print nothing.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.lobster) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/108` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
