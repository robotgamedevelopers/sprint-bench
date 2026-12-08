---
family: corpus
slot: mbpp-388-go
language: go2
corpus_language: go
revision: 1
base: 3920fb457a92c2263696eb6d7b2ffb4df1bf4aab
base_files_sha256: 26432460a9d2fc0afa68759bb013c8bc8329bcbc4131aa88e3a9fd0af7c7d69c
cases_sha256: 034bab0541462ca6275c77b4fc1df1fcea0ca0dedfa9c6ddd9e259f940ea819f
owned: task388.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-388-go.base/NOTICE.md
---
tier: flash
PATHS: task388.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/388 kind=spec-impl

# highest Power of 2 (Go)

## The task

Write a function to find the highest power of 2 that is less than or equal to n.

## Interface

Implement these functions in `task388.go`, package `task388` (Go 1.26 or newer, standard library only):

```go
func HighestPowerOf2(n int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/388` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
