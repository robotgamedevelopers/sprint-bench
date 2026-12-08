---
family: corpus
slot: mbpp-614-go
language: go2
corpus_language: go
revision: 1
base: 22919c66998c3cf8236abef870de824d759a73ab
base_files_sha256: 41deb58695aa3da7bf0a42fa0e06787d2fcc9ea4bf332c4a492dae8beb1d621c
cases_sha256: 80c5b9eaf2f732d12e4da08d7ca60ef58c16963af39a5e3dc585cba93ed4f93c
owned: task614.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-614-go.base/NOTICE.md
---
tier: flash
PATHS: task614.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/614 kind=spec-impl

# cummulative sum (Go)

## The task

Write a function to find the cumulative sum of all the values that are present in the given tuple list.

## Interface

Implement these functions in `task614.go`, package `task614` (Go 1.26 or newer, standard library only):

```go
func CummulativeSum(testList [][]int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/614` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
