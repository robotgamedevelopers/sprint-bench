---
family: corpus
slot: humaneval-26-goose
language: goose2
corpus_language: goose
revision: 1
base: 68f948f2465be21b17b6099a6676d345a6681057
base_files_sha256: dd5f59ec38c35ec07eddcfb7b1aa842ddd0b3b1959d8a6163640ebed05bf3db2
cases_sha256: 69354f043c0317fb4e1b4fab23092a05355b89af3165dfe7ce521ad19228b8e1
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/goose2/humaneval-26-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/26 kind=spec-impl

# remove duplicates (Goose)

## The task

From a list of integers, remove all elements that occur more than once.
Keep order of elements left the same as in the input.
>>> remove_duplicates([1, 2, 3, 2, 4])
[1, 3, 4]

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_remove_duplicates(arg_numbers: const i64[]&) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/26` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
