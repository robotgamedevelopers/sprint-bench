---
family: corpus
slot: mbpp-616-goose
language: goose2
corpus_language: goose
revision: 1
base: 9560cf49c475f661467aaea2ea476477de911f79
base_files_sha256: d94c7292b0aeb1bfe8ab5b1a7aa387b72e6106dced652ee65bcf0ae93dd1f13e
cases_sha256: ec043fb6d0e4283539b1895df0d4fe479936322865692b2fb211c76ffe1153b3
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/goose2/mbpp-616-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/616 kind=spec-impl

# tuple modulo (Goose)

## The task

Write a function which takes two tuples of the same length and performs the element wise modulo.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_tuple_modulo(arg_test_tup1: const i64[]&, arg_test_tup2: const i64[]&) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/616` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
