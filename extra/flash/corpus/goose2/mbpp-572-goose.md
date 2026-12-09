---
family: corpus
slot: mbpp-572-goose
language: goose2
corpus_language: goose
revision: 1
base: 53e1d74555cc19727b1ef5b79a72b5a48143acf9
base_files_sha256: b81b75a33c14997fde5eecb50c935d33b40bb6ee0f543702addec548d8553cab
cases_sha256: cca880fecdc72a1c0ce37214ae2997ecefa4ff6f618fa59051d6eefc5ba67048
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-572-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/572 kind=spec-impl

# two unique nums (Goose)

## The task

Return, in input order, the values that occur exactly once.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_two_unique_nums(arg_nums: const i64[]&) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/572` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
