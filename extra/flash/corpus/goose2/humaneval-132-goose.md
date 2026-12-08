---
family: corpus
slot: humaneval-132-goose
language: goose2
corpus_language: goose
revision: 1
base: 9fc5dfaabbb2ce9ee84fc07e561e7ddb022ff361
base_files_sha256: e23e096cb566c8228fe0d66a1987a706332b838dc1eab46e41fcd9c9e880a872
cases_sha256: 5040ccec9671ef1c9e1aac0edcaaa5707bde8073a210b271aef52625ab8f0521
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/goose2/humaneval-132-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/132 kind=spec-impl

# is nested (Goose)

## The task

Create a function that takes a string as input which contains only square brackets.
The function should return True if and only if there is a valid subsequence of brackets 
where at least one bracket in the subsequence is nested.

is_nested('[[]]') ➞ True
is_nested('[]]]]]]][[[[[]') ➞ False
is_nested('[][]') ➞ False
is_nested('[]') ➞ False
is_nested('[[][]]') ➞ True
is_nested('[[]][[') ➞ True

Equivalently, four distinct indices in increasing order must spell [ [ ] ]. The subsequence may skip other characters.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_is_nested(arg_string: const u8[]&) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/132` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
