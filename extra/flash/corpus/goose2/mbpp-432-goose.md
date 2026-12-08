---
family: corpus
slot: mbpp-432-goose
language: goose2
corpus_language: goose
revision: 2
base: 07e65fa25b5f5cab944881eb6751e8e77a7a9ffe
base_files_sha256: ba09554f375998c6662f3e992a57e7464a9ce4d67e26f326c1304de7235f459d
cases_sha256: 59721a9253f4df3b126222a8179ab22cde577b7a6bbef994f08191e99f97b63e
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-432-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/432 kind=spec-impl

# median trapezium (Goose)

## The task

Write a function to find the median length of a trapezium.

The first two arguments are the bases and the last is the height. Return the length of the midsegment.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_median_trapezium(arg_base1: i64, arg_base2: i64, arg_height: i64) -> f64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/432` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
