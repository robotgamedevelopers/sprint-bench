---
family: corpus
slot: mbpp-572-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 70955e9d67ea749ffd3918969d997bf1549089f9
base_files_sha256: f401371119bd0967d137170d6c9808b02029221aabc4c4672acdc99c90bc7da5
cases_sha256: 95f03089e5517d57daddaf3435fbb97b853ae4f79d870789d303de0f8d76f3e1
owned: solution.lobster
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/lobster2/mbpp-572-lobster.base/NOTICE.md
---
tier: flash
PATHS: solution.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=mbpp/572 kind=spec-impl

# two unique nums (Lobster)

## The task

Write a function to remove duplicate numbers from a given number of lists.

Keep only numbers which occur exactly once, in their original order.

## Interface

Implement the following functions in `solution.lobster` using Lobster v2026.8 (compiler acc66d71). Import `card_types.lobster` for the supplied types.

```lobster
def solve_two_unique_nums(arg_nums: [int]) -> [int]
```

Integers are signed 64-bit, floats are binary64 and strings are UTF-8. Lists and sets use vectors. An optional is a vector containing zero or one element. Maps use the standard string-keyed dictionary. Tuple classes in `card_types.lobster` have fields item0, item1 and so on. A two-result function returns a success flag and its value. On a specified domain error, return false with a correctly typed placeholder. Print nothing.
All strings are ASCII.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.lobster) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/572` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
