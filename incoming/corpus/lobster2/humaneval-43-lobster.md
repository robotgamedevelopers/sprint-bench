---
family: corpus
slot: humaneval-43-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 262f325482dd1dcca993583f6fec9ecf094eac5c
base_files_sha256: 702c7a16265a2f5636f587cd73a5863d9936da131f11997e314a4743e61edc9b
cases_sha256: a1920b1c3b4c6900784a6ac84c043ea2f753bafa11e6b65da77b1ebc17d7cd5f
owned: solution.lobster
licence: Apache-2.0 AND MIT
notice: incoming/corpus/lobster2/humaneval-43-lobster.base/NOTICE.md
---
tier: flash
PATHS: solution.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=humaneval/43 kind=spec-impl

# pairs sum to zero (Lobster)

## The task

pairs_sum_to_zero takes a list of integers as an input.
it returns True if there are two distinct elements in the list that
sum to zero, and False otherwise.
>>> pairs_sum_to_zero([1, 3, 5, 0])
False
>>> pairs_sum_to_zero([1, 3, -2, 1])
False
>>> pairs_sum_to_zero([1, 2, 3, 7])
False
>>> pairs_sum_to_zero([2, 4, -5, 3, 5, 7])
True
>>> pairs_sum_to_zero([1])
False

## Interface

Implement the following functions in `solution.lobster` using Lobster v2026.8 (compiler acc66d71). Import `card_types.lobster` for the supplied types.

```lobster
def solve_pairs_sum_to_zero(arg_l: [int]) -> bool
```

Integers are signed 64-bit, floats are binary64 and strings are UTF-8. Lists and sets use vectors. An optional is a vector containing zero or one element. Maps use the standard string-keyed dictionary. Tuple classes in `card_types.lobster` have fields item0, item1 and so on. A two-result function returns a success flag and its value. On a specified domain error, return false with a correctly typed placeholder. Print nothing.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.lobster) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/43` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
