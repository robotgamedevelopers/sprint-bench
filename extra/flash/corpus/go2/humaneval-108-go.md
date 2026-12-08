---
family: corpus
slot: humaneval-108-go
language: go2
corpus_language: go
revision: 1
base: 588096798ea2390ec9a0bc8e25b0097eb6adab46
base_files_sha256: 00072246aff0275d1cb6195205c2c48b9f6ca00e85039378ede101c494e380f2
cases_sha256: 946e8303713e0a7084d3faae6c37b0d9bdd9598ebb0964e6a7577b8d92bae976
owned: task108.go
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/go2/humaneval-108-go.base/NOTICE.md
---
tier: flash
PATHS: task108.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/108 kind=spec-impl

# count nums (Go)

## The task

Write a function count_nums which takes an array of integers and returns
the number of elements which has a sum of digits > 0.
If a number is negative, then its first signed digit will be negative:
e.g. -123 has signed digits -1, 2, and 3.
>>> count_nums([]) == 0
>>> count_nums([-1, 11, -11]) == 1
>>> count_nums([1, 1, 2]) == 3

## Interface

Implement these functions in `task108.go`, package `task108` (Go 1.26 or newer, standard library only):

```go
func CountNums(arr []int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/108` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
