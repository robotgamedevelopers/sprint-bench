---
family: corpus
slot: mbpp-56-go
language: go2
corpus_language: go
revision: 1
base: a31b821345bf78732ae088690e54147845b74570
base_files_sha256: f7e0a2b6d5531c7761794bf9620f4bf829df947839f7edf8d545ba455124f2c3
cases_sha256: 055975861dcea2c4809bfcb944d356ef68da1a4698707c6cdc6321a5ef1ce137
owned: task56.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-56-go.base/NOTICE.md
---
tier: flash
PATHS: task56.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/56 kind=spec-impl

# check (Go)

## The task

Write a function to check if a given number is one less than twice its reverse.

## Interface

Implement these functions in `task56.go`, package `task56` (Go 1.26 or newer, standard library only):

```go
func Check(n int) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/56` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
