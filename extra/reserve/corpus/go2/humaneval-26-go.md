---
family: corpus
slot: humaneval-26-go
language: go2
corpus_language: go
revision: 1
base: 863b8f2ddee2ffb88e27560a3c7827ed3182d80d
base_files_sha256: d6d785c1c1c4fc1fb3aa5233f5d31e68cece1024e351df42282a1d079bbfc492
cases_sha256: 6c18b398ab323e2a5a2d0355b9077b105f997ea8886ecb67b30ab03a10aa7fbf
owned: task26.go
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/go2/humaneval-26-go.base/NOTICE.md
---
tier: flash
PATHS: task26.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/26 kind=spec-impl

# remove duplicates (Go)

## The task

From a list of integers, remove all elements that occur more than once.
Keep order of elements left the same as in the input.
>>> remove_duplicates([1, 2, 3, 2, 4])
[1, 3, 4]

## Interface

Implement these functions in `task26.go`, package `task26` (Go 1.26 or newer, standard library only):

```go
func RemoveDuplicates(numbers []int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/26` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
