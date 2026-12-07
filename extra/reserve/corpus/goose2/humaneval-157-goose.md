---
family: corpus
slot: humaneval-157-goose
language: goose2
corpus_language: goose
revision: 1
base: 05df76ba193ef05c2f0f3e747a93fd1fa00f3dc7
base_files_sha256: a2767b6a69aa8cacee2c1965c5ffe73fdf9d785153de7ffa44717dc6fa3e82f3
cases_sha256: f41a27ccf28d49adf1e5417faa41502c861d858485314de5b3d88e0f6c5f756d
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/goose2/humaneval-157-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/157 kind=spec-impl

# right angle triangle (Goose)

## The task

Given the lengths of the three sides of a triangle. Return True if the three
sides form a right-angled triangle, False otherwise.
A right-angled triangle is a triangle in which one angle is right angle or 
90 degree.
Example:
right_angle_triangle(3, 4, 5) == True
right_angle_triangle(1, 2, 3) == False

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_right_angle_triangle(arg_a: i64, arg_b: i64, arg_c: i64) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/157` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
