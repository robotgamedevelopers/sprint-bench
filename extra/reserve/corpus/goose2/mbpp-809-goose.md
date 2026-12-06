---
family: corpus
slot: mbpp-809-goose
language: goose2
corpus_language: goose
revision: 1
base: 342db0f71621050365883eb4be45b1d32c3232a8
base_files_sha256: 1d78846079700b69fc742179b7e44b2712302a348be8cebe86ab55e15bcb42d6
cases_sha256: e7d73eea61c7a33730d1c0e582a16a1ecc860ef35dca5d0fbbc262d48c2e7214
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/goose2/mbpp-809-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/809 kind=spec-impl

# check smaller (Goose)

## The task

Given two equal-length lists, return whether each value of the second list is strictly smaller than the value at the same index in the first. For two empty lists, return True.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_check_smaller(arg_test_tup1: const i64[]&, arg_test_tup2: const i64[]&) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/809` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
