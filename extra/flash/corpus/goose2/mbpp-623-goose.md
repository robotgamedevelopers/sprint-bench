---
family: corpus
slot: mbpp-623-goose
language: goose2
corpus_language: goose
revision: 1
base: 8c5e29e8088ac1495e93f1ab21ce8e76c875040b
base_files_sha256: b31f153bc8b14fef52f18e085f90453a06bbf74fda6a2840f61c73f210140219
cases_sha256: 7df81d07961ee0e2e76f815a034054ae1d18d565354d3b622d430656491b72d8
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-623-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/623 kind=spec-impl

# nth nums (Goose)

## The task

Write a function to compute the n-th power of each number in a list.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_nth_nums(arg_nums: const i64[]&, arg_n: i64) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/623` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
