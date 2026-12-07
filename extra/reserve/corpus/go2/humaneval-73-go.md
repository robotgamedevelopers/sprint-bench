---
family: corpus
slot: humaneval-73-go
language: go2
corpus_language: go
revision: 1
base: e11f360f3b6d890b7c0b2c5a43ef957ba19289b1
base_files_sha256: 1870d222760ba37baa12abe2af62259002aae11eaecfa747b070463dd4df9f6a
cases_sha256: 27af384000b8f65711a0401c7df1652ebb356d92eddee13b5122c10dce72ffd3
owned: task73.go
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/go2/humaneval-73-go.base/NOTICE.md
---
tier: flash
PATHS: task73.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/73 kind=spec-impl

# smallest change (Go)

## The task

Given an array arr of integers, find the minimum number of elements that
need to be changed to make the array palindromic. A palindromic array is an array that
is read the same backwards and forwards. In one change, you can change one element to any other element.

For example:
smallest_change([1,2,3,5,4,7,9,6]) == 4
smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
smallest_change([1, 2, 3, 2, 1]) == 0

## Interface

Implement these functions in `task73.go`, package `task73` (Go 1.26 or newer, standard library only):

```go
func SmallestChange(arr []int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/73` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
