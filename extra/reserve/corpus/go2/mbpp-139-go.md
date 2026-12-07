---
family: corpus
slot: mbpp-139-go
language: go2
corpus_language: go
revision: 1
base: e650d3287833cdf990209892069be9af16595062
base_files_sha256: 573d35adfe83af6564d82c7d94752426e7b5d043bf34ad61f292085202ffee0c
cases_sha256: ac772f6ae4efd9cbed22284a2a4bbf6ca09af17c8c055d08bf782a9a3754f798
owned: task139.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-139-go.base/NOTICE.md
---
tier: flash
PATHS: task139.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/139 kind=spec-impl

# circle circumference (Go)

## The task

Write a function to find the circumference of a circle.

## Interface

Implement these functions in `task139.go`, package `task139` (Go 1.26 or newer, standard library only):

```go
func CircleCircumference(r int) float64
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/139` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
