---
family: corpus
slot: humaneval-52-go
language: go2
corpus_language: go
revision: 1
base: bde8ad981422834fa6c71f361781f93d90ff429a
base_files_sha256: f720d81d6bf1731498fe2484317cbfde59f925d7cd696186db1250eca3242e23
cases_sha256: 7351f6864ddef07dc99b6e7f091a233a3a7652d1521136c7844833750f1f0401
owned: task52.go
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/go2/humaneval-52-go.base/NOTICE.md
---
tier: flash
PATHS: task52.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/52 kind=spec-impl

# below threshold (Go)

## The task

Return True if all numbers in the list l are below threshold t.
>>> below_threshold([1, 2, 4, 10], 100)
True
>>> below_threshold([1, 20, 4, 10], 5)
False

## Interface

Implement these functions in `task52.go`, package `task52` (Go 1.26 or newer, standard library only):

```go
func BelowThreshold(l []int, t int) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/52` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
