---
family: corpus
slot: mbpp-458-goose
language: goose2
corpus_language: goose
revision: 1
base: d05941547dac6e129242fd2cfdef7d8cb38f9a93
base_files_sha256: f3f48ddf5ef68b875cf07283d7f64aa3d7e72fde13c953934928e4a3b93dbd23
cases_sha256: 1d96159278c4e443d4f76a98cdfebc153ec3219fa00e70375c06f8a71bb00212
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/goose2/mbpp-458-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/458 kind=spec-impl

# rectangle area (Goose)

## The task

Write a function to find the area of a rectangle.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_rectangle_area(arg_l: i64, arg_b: i64) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/458` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
