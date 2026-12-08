---
family: corpus
slot: mbpp-264-go
language: go2
corpus_language: go
revision: 1
base: 07a9d7a3f844545836336e168b3380d886d58c40
base_files_sha256: 39f5d2398a4580ac37794ced835716edf35473d2fbcab032f2a7ff9d5ba21153
cases_sha256: b7daa40ee169972c15b1c1ac4f8f43b93c0bd00ba90cfb47e9574df8ab264277
owned: task264.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-264-go.base/NOTICE.md
---
tier: flash
PATHS: task264.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/264 kind=spec-impl

# dog age (Go)

## The task

Write a function to calculate a dog's age in dog's years.

Inputs are whole human ages of at least 3 years. Counting 10.5 dog years per year for the first two human years gives 21 at age two. Add four dog years for each additional whole human year.

## Interface

Implement these functions in `task264.go`, package `task264` (Go 1.26 or newer, standard library only):

```go
func DogAge(hAge int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/264` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
