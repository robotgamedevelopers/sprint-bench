---
family: corpus
slot: mbpp-264-goose
language: goose2
corpus_language: goose
revision: 1
base: 4e537a21e28656b8dbcbd66ebb9d5715a23924e8
base_files_sha256: 88c04d71ed6f4d7194ed4f01dc884a0fe67eafc1600b55787814da32afd7aca6
cases_sha256: 10d33c7816462a2bfbce1385da50ad26ca30fc1642d36963248192c6b3e58d91
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-264-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/264 kind=spec-impl

# dog age (Goose)

## The task

Write a function to calculate a dog's age in dog's years.

Inputs are whole human ages of at least 3 years. Counting 10.5 dog years per year for the first two human years gives 21 at age two. Add four dog years for each additional whole human year.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_dog_age(arg_h_age: i64) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/264` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
