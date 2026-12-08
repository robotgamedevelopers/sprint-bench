---
family: corpus
slot: humaneval-18-go
language: go2
corpus_language: go
revision: 1
base: efe83d9a1a392b572c420f54244d14682d76b36b
base_files_sha256: bf31b0a14d5762c547ee7527fe180489718b549781680d67eecd9d6be14c15d5
cases_sha256: efa255f8623fff46ae62c6fb3dd0d42dd43e4f50144e304f9b5f099a69e1eb2c
owned: task18.go
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/go2/humaneval-18-go.base/NOTICE.md
---
tier: flash
PATHS: task18.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/18 kind=spec-impl

# how many times (Go)

## The task

Count overlapping occurrences of substring in string. Return zero if the substring is longer than the string.

## Interface

Implement these functions in `task18.go`, package `task18` (Go 1.26 or newer, standard library only):

```go
func HowManyTimes(string string, substring string) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/18` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
