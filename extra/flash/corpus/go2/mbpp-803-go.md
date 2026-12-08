---
family: corpus
slot: mbpp-803-go
language: go2
corpus_language: go
revision: 1
base: d45aab87d75adb6793ea34a379dc4e66b22adc35
base_files_sha256: d7972dfbd2fd46037d1c066c37c060e2fd83423df68256ddb3dca71fbb61d36b
cases_sha256: 6e569aa4fd98c862ce20a0f1dd5ffa9c87f9ad3e704395bbf6832b3de9beaea2
owned: task803.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-803-go.base/NOTICE.md
---
tier: flash
PATHS: task803.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/803 kind=spec-impl

# is perfect square (Go)

## The task

Write a function to check whether the given number is a perfect square or not.

## Interface

Implement these functions in `task803.go`, package `task803` (Go 1.26 or newer, standard library only):

```go
func IsPerfectSquare(n int) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/803` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
