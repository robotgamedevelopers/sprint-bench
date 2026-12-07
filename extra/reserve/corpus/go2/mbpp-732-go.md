---
family: corpus
slot: mbpp-732-go
language: go2
corpus_language: go
revision: 1
base: e278466fcf72a2601bf477a64c570b5892d401b5
base_files_sha256: c695de13eae6410b962a8d94e99a0dd6dadb244f886b70b6ba7a441a154af184
cases_sha256: 785aa7569ebdf20cf4a81c28dfe697416435e337d8a7ff523322f30fbe8acb79
owned: task732.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-732-go.base/NOTICE.md
---
tier: flash
PATHS: task732.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/732 kind=spec-impl

# replace specialchar (Go)

## The task

Write a function to replace all occurrences of spaces, commas, or dots with a colon.

## Interface

Implement these functions in `task732.go`, package `task732` (Go 1.26 or newer, standard library only):

```go
func ReplaceSpecialchar(text string) string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/732` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
