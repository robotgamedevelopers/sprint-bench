---
family: corpus
slot: mbpp-770-goose
language: goose2
corpus_language: goose
revision: 1
base: 82ab9df510a1d5d0da53393f0cb48c28b5c87179
base_files_sha256: bc570d54b9dd3f622c735514c74cf38dace29aa6fd16d57e1a32e213f226997a
cases_sha256: 8d710b9de8c01d323c6d666050f2f1e75c097f426f7929e4cca300f4d19dc142
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-770-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/770 kind=spec-impl

# odd num sum (Goose)

## The task

Write a function to find the sum of fourth power of first n odd natural numbers.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_odd_num_sum(arg_n: i64) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/770` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
