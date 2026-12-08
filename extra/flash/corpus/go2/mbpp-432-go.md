---
family: corpus
slot: mbpp-432-go
language: go2
corpus_language: go
revision: 2
base: ac8955ae0f01d8c99ba48ce574f9c186d4d55e5d
base_files_sha256: add2d3e1232e811e21004d58d9f8c7e98305a5e2f2ffddd08c23ac3fef22b38f
cases_sha256: e28785bb6a7aac0bebec4582062c39bc35440d0a0febe3e088a5717cf2c5f9be
owned: task432.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-432-go.base/NOTICE.md
---
tier: flash
PATHS: task432.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/432 kind=spec-impl

# median trapezium (Go)

## The task

Write a function to find the median length of a trapezium.

The first two arguments are the bases and the last is the height. Return the length of the midsegment.

## Interface

Implement these functions in `task432.go`, package `task432` (Go 1.26 or newer, standard library only):

```go
func MedianTrapezium(base1 int, base2 int, height int) float64
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/432` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
