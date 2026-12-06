---
family: corpus
slot: mbpp-794-goose
language: goose2
corpus_language: goose
revision: 1
base: 1fb400f043fb5f5adc98782334f763dba6554bdd
base_files_sha256: 7edeb85155b704813e88ffb2fde89119fc8906fe2b89c364f7310f9dfb7248b3
cases_sha256: d4dfaccffa5cb84fb5836c520f3e8283a0ed5bed9ce93ce0298ea02a9e115ddb
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/goose2/mbpp-794-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/794 kind=spec-impl

# text starta endb (Goose)

## The task

Write a function that matches a string that has an 'a' followed by anything, ending in 'b'.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_text_starta_endb(arg_text: const u8[]&) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/794` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
