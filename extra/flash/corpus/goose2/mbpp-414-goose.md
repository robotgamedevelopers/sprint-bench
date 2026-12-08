---
family: corpus
slot: mbpp-414-goose
language: goose2
corpus_language: goose
revision: 1
base: 3f2e8d94c55087403d7d2eb2d587bdbe5e884059
base_files_sha256: 88453622f6444251c9ce55ef366d394fe29952978df16b9ca4bd3dbdc89e3621
cases_sha256: a794001f6342a7c4663bfb4f9f2c20f67325a367d36c88b9307c82826a8f2036
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-414-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/414 kind=spec-impl

# overlapping (Goose)

## The task

Write a function to check whether any value in a sequence exists in a sequence or not.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_overlapping(arg_list1: const i64[]&, arg_list2: const i64[]&) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/414` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
