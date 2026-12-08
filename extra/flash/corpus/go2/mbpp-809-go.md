---
family: corpus
slot: mbpp-809-go
language: go2
corpus_language: go
revision: 1
base: d8362ba9500e30dbb663e64f8962c54475b09471
base_files_sha256: cf417efad6d53f5c30250a233a88df08865fd36b19652280bc74d3232ddd82c2
cases_sha256: 26e31c7719e2469dcae7992acd6cc28d261ab41a5ddb5b92da6bc293aab048c7
owned: task809.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-809-go.base/NOTICE.md
---
tier: flash
PATHS: task809.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/809 kind=spec-impl

# check smaller (Go)

## The task

Given two equal-length lists, return whether each value of the second list is strictly smaller than the value at the same index in the first. For two empty lists, return True.

## Interface

Implement these functions in `task809.go`, package `task809` (Go 1.26 or newer, standard library only):

```go
func CheckSmaller(testTup1 []int, testTup2 []int) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/809` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
