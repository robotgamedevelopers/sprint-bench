---
family: corpus
slot: mbpp-439-go
language: go2
corpus_language: go
revision: 1
base: 2eb05b476d62e05285a3e869956c226a11debee6
base_files_sha256: c9c2cf4fb756c7954fa303103d5d4a010edc2be1e7ecb33a940b87a3cf2d5aa6
cases_sha256: f72404ece6641fc96d467c612953875a85115a982bff7523ee7974e0f809ab2f
owned: task439.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-439-go.base/NOTICE.md
---
tier: flash
PATHS: task439.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/439 kind=spec-impl

# multiple to single (Go)

## The task

Write a function to join a list of multiple integers into a single integer.

Concatenate decimal integers in input order. Only the leading integer may be negative, providing the sign of the concatenated result. The result fits signed 64-bit arithmetic.

## Interface

Implement these functions in `task439.go`, package `task439` (Go 1.26 or newer, standard library only):

```go
func MultipleToSingle(l []int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/439` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
