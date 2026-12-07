---
family: corpus
slot: mbpp-311-go
language: go2
corpus_language: go
revision: 1
base: 870a0483ea6bddc4bed9f79b90ae9dd746ab80bd
base_files_sha256: 61acd0aea0e82fa1d91936353657e7478ad0b24fac8e9ed774a1c3d6be85b161
cases_sha256: 68907893fcbf58ea9384ed903650a55d7e629cade71deb1a139f8db776597a1c
owned: task311.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-311-go.base/NOTICE.md
---
tier: flash
PATHS: task311.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/311 kind=spec-impl

# set left most unset bit (Go)

## The task

For a nonnegative integer, set the highest zero bit below its leading one bit. If no such bit exists, return the original number, including for zero.

## Interface

Implement these functions in `task311.go`, package `task311` (Go 1.26 or newer, standard library only):

```go
func SetLeftMostUnsetBit(n int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/311` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
