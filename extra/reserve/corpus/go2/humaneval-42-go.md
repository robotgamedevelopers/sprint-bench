---
family: corpus
slot: humaneval-42-go
language: go2
corpus_language: go
revision: 1
base: 7268236413322dc00d003b7e0d9a3fbe0c36a328
base_files_sha256: fcfd1dcacbf7de175456897dc49b45c26628f3e82a812d55abdfb8eda37244fe
cases_sha256: 97212ee20b025cfa3ffb796c5fe6e686cfb7c34a786476b231382f5515734d3a
owned: task42.go
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/go2/humaneval-42-go.base/NOTICE.md
---
tier: flash
PATHS: task42.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/42 kind=spec-impl

# incr list (Go)

## The task

Return list with elements incremented by 1.
>>> incr_list([1, 2, 3])
[2, 3, 4]
>>> incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123])
[6, 4, 6, 3, 4, 4, 10, 1, 124]

## Interface

Implement these functions in `task42.go`, package `task42` (Go 1.26 or newer, standard library only):

```go
func IncrList(l []int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/42` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
