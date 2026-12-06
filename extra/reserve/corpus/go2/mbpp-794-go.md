---
family: corpus
slot: mbpp-794-go
language: go2
corpus_language: go
revision: 1
base: e064023cade51004dbd773eece7ca40e7e015d80
base_files_sha256: 3699380d5eaad6b9b83c86c839df1348f7525b2902c92c57c027dd303bf94f8a
cases_sha256: dac84f467603407c6ef955bad7d50d7b30489b4e50a7cc3425cb24ffdcf89d22
owned: task794.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-794-go.base/NOTICE.md
---
tier: flash
PATHS: task794.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/794 kind=spec-impl

# text starta endb (Go)

## The task

Write a function that matches a string that has an 'a' followed by anything, ending in 'b'.

## Interface

Implement these functions in `task794.go`, package `task794` (Go 1.26 or newer, standard library only):

```go
func TextStartaEndb(text string) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/794` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
