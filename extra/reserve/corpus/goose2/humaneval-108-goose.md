---
family: corpus
slot: humaneval-108-goose
language: goose2
corpus_language: goose
revision: 1
base: 598600d85b7b14a666a183bab53404bab9ba9a41
base_files_sha256: b7181d9574188047eeebc33062682b362dc954f8ec868a9329cbadd1af6de0d9
cases_sha256: c857dbebcf6c174686fa451ac40c4d600dfe2df3060c16cd03fe02191f219a93
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/goose2/humaneval-108-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/108 kind=spec-impl

# count nums (Goose)

## The task

Write a function count_nums which takes an array of integers and returns
the number of elements which has a sum of digits > 0.
If a number is negative, then its first signed digit will be negative:
e.g. -123 has signed digits -1, 2, and 3.
>>> count_nums([]) == 0
>>> count_nums([-1, 11, -11]) == 1
>>> count_nums([1, 1, 2]) == 3

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_count_nums(arg_arr: const i64[]&) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/108` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
