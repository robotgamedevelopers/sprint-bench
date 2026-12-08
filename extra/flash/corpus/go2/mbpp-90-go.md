---
family: corpus
slot: mbpp-90-go
language: go2
corpus_language: go
revision: 1
base: 89344e82fe14929f1395efb1e06f7e2e876cbb66
base_files_sha256: 6755f7f2d9849a57a77d880aaa17266b0c89523922a950487c481fbc85db1e57
cases_sha256: a4443332a07ad5a2ebcf035bd7ba41be6215e8294720dfd6b07f3389a5df6084
owned: task90.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-90-go.base/NOTICE.md
---
tier: flash
PATHS: task90.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/90 kind=spec-impl

# len log (Go)

## The task

Write a function to find the length of the longest word.

## Interface

Implement these functions in `task90.go`, package `task90` (Go 1.26 or newer, standard library only):

```go
func LenLog(list1 []string) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/90` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
