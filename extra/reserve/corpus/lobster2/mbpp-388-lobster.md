---
family: corpus
slot: mbpp-388-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: d30e7091692e8261752b04df5416936e9ab3d166
base_files_sha256: 6fc7eb8ba1c4a20b594b2857ac6b7a062e07344633941b2ac7a9d44bc6134527
cases_sha256: fddfc1b2c33dbd2402016087c36e73a8f935800734d8d80e0ef94d56f082a424
owned: solution.lobster
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/lobster2/mbpp-388-lobster.base/NOTICE.md
---
tier: flash
PATHS: solution.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=mbpp/388 kind=spec-impl

# highest Power of 2 (Lobster)

## The task

Write a function to find the highest power of 2 that is less than or equal to n.

The input `n` is a positive integer.

## Interface

Implement the following functions in `solution.lobster` using Lobster v2026.8 (compiler acc66d71). Import `card_types.lobster` for the supplied types.

```lobster
def solve_highest_power_of_2(arg_n: int) -> int
```

Integers are signed 64-bit, floats are binary64 and strings are UTF-8. Lists and sets use vectors. An optional is a vector containing zero or one element. Maps use the standard string-keyed dictionary. Tuple classes in `card_types.lobster` have fields item0, item1 and so on. A two-result function returns a success flag and its value. On a specified domain error, return false with a correctly typed placeholder. Print nothing.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.lobster) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/388` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
