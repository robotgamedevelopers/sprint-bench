---
family: corpus
slot: mbpp-557-goose
language: goose2
corpus_language: goose
revision: 1
base: 5590aeac5e5758521ff2ed1e1cc55196ed400be6
base_files_sha256: 99ca842059a70ffcf931224c57136498f9d0b3f20011e0d0a9e187ed6cd1c211
cases_sha256: 2b9868dbaa66853ffbe803588b66e745cbe59c5faac35476871e394c6a37b7c2
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-557-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/557 kind=spec-impl

# toggle string (Goose)

## The task

Write a function to toggle the case of all characters in a string.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_toggle_string(arg_string: const u8[]&) -> u8[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/557` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
