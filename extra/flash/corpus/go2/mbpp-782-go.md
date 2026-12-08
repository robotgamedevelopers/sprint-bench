---
family: corpus
slot: mbpp-782-go
language: go2
corpus_language: go
revision: 1
base: c1cbc9ec3787f50b923c553370e165fb65fe805a
base_files_sha256: 1b089f9b88168e05d77af2a075496446962327773f6b3c64bc4310e2a332e9da
cases_sha256: 08545a7344c23bdf32768574390c4fb8fba387d1a5f7008baadc7250a8305caf
owned: task782.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-782-go.base/NOTICE.md
---
tier: flash
PATHS: task782.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/782 kind=spec-impl

# odd length sum (Go)

## The task

Write a function to find the sum of all odd length subarrays.

## Interface

Implement these functions in `task782.go`, package `task782` (Go 1.26 or newer, standard library only):

```go
func OddLengthSum(arr []int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/782` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
