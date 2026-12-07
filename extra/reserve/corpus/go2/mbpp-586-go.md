---
family: corpus
slot: mbpp-586-go
language: go2
corpus_language: go
revision: 1
base: be769bc30b67330513cf8255695fa906e419bdf0
base_files_sha256: 2beed67693d9f1be3f4532faecee93faee0ce6c5f19dfe6bae49d086e7082137
cases_sha256: e94ada845213c18c3a2f02070a9cea94cfab540c69ac619f98bed6507e2d72f8
owned: task586.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-586-go.base/NOTICE.md
---
tier: flash
PATHS: task586.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/586 kind=spec-impl

# split Arr (Go)

## The task

Write a function to split a list at the nth eelment and add the first part to the end.

## Interface

Implement these functions in `task586.go`, package `task586` (Go 1.26 or newer, standard library only):

```go
func SplitArr(l []int, n int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/586` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
