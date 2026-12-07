---
family: corpus
slot: mbpp-586-goose
language: goose2
corpus_language: goose
revision: 1
base: c425d4df9a4e09b6bb28befb70e917209356e636
base_files_sha256: 9a253317b1cd62a1101af1eaaf380118712418f4d26c9e89f9a98a91543e07f4
cases_sha256: 0e8cca9609c0f8b851d917015850ab437cbd64015d9552f5d057ecbd066675d5
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/goose2/mbpp-586-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/586 kind=spec-impl

# split Arr (Goose)

## The task

Write a function to split a list at the nth eelment and add the first part to the end.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_split_arr(arg_l: const i64[]&, arg_n: i64) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/586` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
