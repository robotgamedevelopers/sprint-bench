---
family: corpus
slot: mbpp-787-go
language: go2
corpus_language: go
revision: 1
base: 81154c3e40381afa6699174751dbb2b2b771dd89
base_files_sha256: afeb3c1c14f275837c030a829a7a187923b37eae8fddb2a78bab01e274debdd3
cases_sha256: 10d88b5c16725aeb7e86efc470386ad6a30e10f9af916f3610a0d8499951c549
owned: task787.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-787-go.base/NOTICE.md
---
tier: flash
PATHS: task787.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/787 kind=spec-impl

# text match three (Go)

## The task

Write a function that matches a string that has an a followed by three 'b'.

## Interface

Implement these functions in `task787.go`, package `task787` (Go 1.26 or newer, standard library only):

```go
func TextMatchThree(text string) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/787` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
