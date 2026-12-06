---
family: corpus
slot: mbpp-737-goose
language: goose2
corpus_language: goose
revision: 1
base: 992010de545d388da902b2dccdb50a27429c19fa
base_files_sha256: 16b0239d81d201822aaf8ca2b3162272ff69456e0f3784ba70af6a880d4d2b1a
cases_sha256: c8ea9f780225ae898cc775ebb7d8dc1af4c72e5cc6487e6418daff4981648de2
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-737-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/737 kind=spec-impl

# check str (Goose)

## The task

Write a function to check whether the given string is starting with a vowel or not using regex.

Return true when the first character is an ASCII vowel, uppercase or lowercase. The rest of the string does not affect the result.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_check_str(arg_string: const u8[]&) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/737` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
