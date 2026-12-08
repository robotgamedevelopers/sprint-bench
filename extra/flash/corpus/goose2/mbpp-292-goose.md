---
family: corpus
slot: mbpp-292-goose
language: goose2
corpus_language: goose
revision: 1
base: b32a7fdd2ce8e0ab5636a945ad52333d0b3ec15d
base_files_sha256: 0730b9af167dc15966f95ef8c58144248263e8c4f0629d6534998ead82f29c64
cases_sha256: 459d86a5b0c0ba280b47d5929ef3437a591be4922609faf5238029a94af7ec18
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-292-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/292 kind=spec-impl

# find (Goose)

## The task

Write a function to find quotient of two numbers (rounded down to the nearest integer).

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_find(arg_n: i64, arg_m: i64) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/292` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
