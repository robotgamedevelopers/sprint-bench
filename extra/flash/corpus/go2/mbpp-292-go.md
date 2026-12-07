---
family: corpus
slot: mbpp-292-go
language: go2
corpus_language: go
revision: 1
base: d0be5d9fbab9883df10acfe441b24cf9f3c2e4aa
base_files_sha256: 8e6ef398a67deb7395f01a9b34e98dcd6db56fcb7fb81ace2f9ff8288263f04b
cases_sha256: 74a1ed8d01cb1f3832fdb47c6f16e2729d48c425617acb9448c6f313f31bcffb
owned: task292.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-292-go.base/NOTICE.md
---
tier: flash
PATHS: task292.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/292 kind=spec-impl

# find (Go)

## The task

Write a function to find quotient of two numbers (rounded down to the nearest integer).

## Interface

Implement these functions in `task292.go`, package `task292` (Go 1.26 or newer, standard library only):

```go
func Find(n int, m int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/292` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
