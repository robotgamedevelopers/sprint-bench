---
family: corpus
slot: mbpp-414-go
language: go2
corpus_language: go
revision: 1
base: f80f050db904d350edeeb50eaa2a2c4c232f1897
base_files_sha256: 3a04f88640cd916e0355a6f3b506341b277227db6d97934f03bd735e16a905e2
cases_sha256: f262bfb67e2f85d78a7f04b200087a006066538f8cd8879fd9b6d2d4cfaa8f4b
owned: task414.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-414-go.base/NOTICE.md
---
tier: flash
PATHS: task414.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/414 kind=spec-impl

# overlapping (Go)

## The task

Write a function to check whether any value in a sequence exists in a sequence or not.

## Interface

Implement these functions in `task414.go`, package `task414` (Go 1.26 or newer, standard library only):

```go
func Overlapping(list1 []int, list2 []int) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/414` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
