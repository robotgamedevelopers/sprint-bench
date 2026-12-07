---
family: corpus
slot: mbpp-787-goose
language: goose2
corpus_language: goose
revision: 1
base: 0e317bcd1a31de8861b32f252f0111e415073b47
base_files_sha256: 2cb02bfc60394ada4dae7d90fbb10b185c9faeb4687dc6fd545c0eba9cc7347e
cases_sha256: a4b7bafd875638d23ffd7883c5ff55a83d1f64e1dbdaea7b8eff4c80d7a73099
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-787-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/787 kind=spec-impl

# text match three (Goose)

## The task

Write a function that matches a string that has an a followed by three 'b'.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_text_match_three(arg_text: const u8[]&) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/787` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
