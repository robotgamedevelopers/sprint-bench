---
family: corpus
slot: humaneval-131-go
language: go2
corpus_language: go
revision: 1
base: 498773a663799bea78f9ad4c186595a064ed9aa8
base_files_sha256: 9558defbcaadeb93566a131017dd676265f5c95c679b5bb80f48e19ab795f449
cases_sha256: 2198fadf479910d87301c7ce8f62f0efeee3fbaa78d14344ec1bc2ede5a03ed5
owned: task131.go
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/go2/humaneval-131-go.base/NOTICE.md
---
tier: flash
PATHS: task131.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/131 kind=spec-impl

# digits (Go)

## The task

Given a positive integer n, return the product of the odd digits.
Return 0 if all digits are even.
For example:
digits(1)  == 1
digits(4)  == 0
digits(235) == 15

## Interface

Implement these functions in `task131.go`, package `task131` (Go 1.26 or newer, standard library only):

```go
func Digits(n int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/131` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
