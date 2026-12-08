---
family: corpus
slot: mbpp-71-go
language: go2
corpus_language: go
revision: 1
base: 088283fdf184a4b25db545fd853da07cf349e05f
base_files_sha256: d4724e771d593b4e9ead4d5d32c694957bd8dbef9caf1d914dd5c8bdaae2b0aa
cases_sha256: 9393b02ae61d428e86a5fa7c15ac9f35ecc1f589de72f409009df769d929aa45
owned: task71.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-71-go.base/NOTICE.md
---
tier: flash
PATHS: task71.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/71 kind=spec-impl

# comb sort (Go)

## The task

Write a function to sort a list of elements.

## Interface

Implement these functions in `task71.go`, package `task71` (Go 1.26 or newer, standard library only):

```go
func CombSort(nums []int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/71` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
