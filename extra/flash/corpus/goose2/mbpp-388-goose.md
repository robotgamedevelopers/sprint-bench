---
family: corpus
slot: mbpp-388-goose
language: goose2
corpus_language: goose
revision: 1
base: f6d5b191353159ed5d752e0443e8d9c65035089b
base_files_sha256: 29a47b69085c39017505a6764c3f50b5820496decc31f72ac919ec3ef5a2227b
cases_sha256: fff17ece4ebdafbf8ea2f4bbb533b6992a91750693beb293695ca554d75a8470
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-388-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/388 kind=spec-impl

# highest Power of 2 (Goose)

## The task

Write a function to find the highest power of 2 that is less than or equal to n.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_highest_power_of_2(arg_n: i64) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/388` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
