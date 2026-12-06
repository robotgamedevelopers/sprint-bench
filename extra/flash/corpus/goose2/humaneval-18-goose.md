---
family: corpus
slot: humaneval-18-goose
language: goose2
corpus_language: goose
revision: 1
base: 3b5ab98f1f920d3f3aac7baf4cac06165791258f
base_files_sha256: a501245a357caf4ec37fc32ceacdaa654c3dc92fd3e0102ebe0db2f0fa62d32f
cases_sha256: 08f4da3eebdbedb59733b26e57d8815c483e77550716ea5c61200a48d7a912b7
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/goose2/humaneval-18-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/18 kind=spec-impl

# how many times (Goose)

## The task

Count overlapping occurrences of substring in string. Return zero if the substring is longer than the string.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_how_many_times(arg_string: const u8[]&, arg_substring: const u8[]&) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/18` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
