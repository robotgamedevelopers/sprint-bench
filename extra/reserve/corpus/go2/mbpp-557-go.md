---
family: corpus
slot: mbpp-557-go
language: go2
corpus_language: go
revision: 1
base: 0c6fcd1336ea9b916295750b4a5fc9c27835189f
base_files_sha256: d3c332f05dad7514b786fbc2846b82f0d3b4c1bc9c7fc3089d77c2d333494c2e
cases_sha256: f6b48b9e2bbfd66f221f60fa2880ac4c1d08e4c2c1571a393dac97e430d6578b
owned: task557.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-557-go.base/NOTICE.md
---
tier: flash
PATHS: task557.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/557 kind=spec-impl

# toggle string (Go)

## The task

Write a function to toggle the case of all characters in a string.

## Interface

Implement these functions in `task557.go`, package `task557` (Go 1.26 or newer, standard library only):

```go
func ToggleString(string string) string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/557` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
