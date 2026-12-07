---
family: corpus
slot: mbpp-71-goose
language: goose2
corpus_language: goose
revision: 1
base: 739e49266ebd275c09eb1df1ba0a25704ba9c5a3
base_files_sha256: 0713cd50af2e16d7ebe3754e3b98d0da1a65b205a588c86ffab9e225c9281786
cases_sha256: daeb40bc94822cd12bab864c200ac03b539662b68db065112e5f8922fac54787
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/goose2/mbpp-71-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/71 kind=spec-impl

# comb sort (Goose)

## The task

Write a function to sort a list of elements.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_comb_sort(arg_nums: const i64[]&) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/71` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
