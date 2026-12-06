---
family: corpus
slot: mbpp-770-go
language: go2
corpus_language: go
revision: 1
base: 63d203803eee242cc1448dc6999e83af969f0b1e
base_files_sha256: 80534bd8045876eb1593ab502fc61a46342ce69bab4023abe1b8646955f98bd9
cases_sha256: ea0389bc727e019bb3e401ecda83dbbabcdf3ef4a9b8340eeb19245ce89b7d39
owned: task770.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-770-go.base/NOTICE.md
---
tier: flash
PATHS: task770.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/770 kind=spec-impl

# odd num sum (Go)

## The task

Write a function to find the sum of fourth power of first n odd natural numbers.

## Interface

Implement these functions in `task770.go`, package `task770` (Go 1.26 or newer, standard library only):

```go
func OddNumSum(n int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/770` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
