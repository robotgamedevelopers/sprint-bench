---
family: corpus
slot: mbpp-420-go
language: go2
corpus_language: go
revision: 1
base: 007674451753d76b8ef611c36a009d8a095307ae
base_files_sha256: b88b5520c89dac6927528d16eac0666a39b48d0a8cce3eeeb6975a6ee0294158
cases_sha256: d3bbab6d2da60204df29659155a116378615f314405bca32375a8dce97669470
owned: task420.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-420-go.base/NOTICE.md
---
tier: flash
PATHS: task420.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/420 kind=spec-impl

# cube Sum (Go)

## The task

Write a function to find the cube sum of first n even natural numbers.

## Interface

Implement these functions in `task420.go`, package `task420` (Go 1.26 or newer, standard library only):

```go
func CubeSum(n int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/420` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
