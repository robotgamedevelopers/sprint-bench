---
family: corpus
slot: mbpp-644-go
language: go2
corpus_language: go
revision: 1
base: a519b90014404fb518539dba514e4c252f5d60e9
base_files_sha256: e0122a4367f098dcb3cdee095f6494f942ff57d1bf922c5be782fbed50a245a3
cases_sha256: 9bc274931f203bf21dea344aae3cdc62621a0cf810f3200701e22b9da80e1bca
owned: task644.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-644-go.base/NOTICE.md
---
tier: flash
PATHS: task644.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/644 kind=spec-impl

# reverse Array Upto K (Go)

## The task

Write a function to reverse an array upto a given position.

## Interface

Implement these functions in `task644.go`, package `task644` (Go 1.26 or newer, standard library only):

```go
func ReverseArrayUptoK(input []int, k int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/644` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
