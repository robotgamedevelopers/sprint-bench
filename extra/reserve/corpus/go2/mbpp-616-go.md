---
family: corpus
slot: mbpp-616-go
language: go2
corpus_language: go
revision: 1
base: e473645127ee4d8b97a27bb1f78f3234785671b7
base_files_sha256: 74ca23bb2af41cf026e0e8b40c79af6e58b8859ba9bcd3102a9673a48ba81b4d
cases_sha256: 73edb6fca1cf24cc55f1fac2a98410637717442516344d2c59c6a63514f290d0
owned: task616.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-616-go.base/NOTICE.md
---
tier: flash
PATHS: task616.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/616 kind=spec-impl

# tuple modulo (Go)

## The task

Write a function which takes two tuples of the same length and performs the element wise modulo.

## Interface

Implement these functions in `task616.go`, package `task616` (Go 1.26 or newer, standard library only):

```go
func TupleModulo(testTup1 []int, testTup2 []int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/616` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
