---
family: corpus
slot: mbpp-644-goose
language: goose2
corpus_language: goose
revision: 1
base: 846d78775915b328a474531fcd8b2aea2c1effc9
base_files_sha256: 08902dd652a877960ba741ba66389edcfa6adf6bc99fd806f35834188071daf8
cases_sha256: bf742952b3b8746232ccacc3bebcba683b77fd20c9970f1cb1fa299719b1016d
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/goose2/mbpp-644-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/644 kind=spec-impl

# reverse Array Upto K (Goose)

## The task

Write a function to reverse an array upto a given position.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_reverse_array_upto_k(arg_input: const i64[]&, arg_k: i64) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/644` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
