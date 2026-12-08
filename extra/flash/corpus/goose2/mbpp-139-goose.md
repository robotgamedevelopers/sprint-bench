---
family: corpus
slot: mbpp-139-goose
language: goose2
corpus_language: goose
revision: 1
base: cafc48d8f97731e6c0378d7f550d4550bdc43cf1
base_files_sha256: fe27cd177be075bb6fc346e184787127493f7d46b60436f280f4045c1ab5c29d
cases_sha256: 6114c68d90bd3327878268ef99ad16ba1f97cbffd03cfe6d2939d24907e6b0e3
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-139-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/139 kind=spec-impl

# circle circumference (Goose)

## The task

Write a function to find the circumference of a circle.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_circle_circumference(arg_r: i64) -> f64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/139` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
