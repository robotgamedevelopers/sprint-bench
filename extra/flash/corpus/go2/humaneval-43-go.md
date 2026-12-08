---
family: corpus
slot: humaneval-43-go
language: go2
corpus_language: go
revision: 1
base: a53d22f9436e34cdcf2d85d4e176113cb2f7dc2a
base_files_sha256: 3baf0b62a45ab132ea396ea68f2c2209216115f6934d298e483881e1c0978d34
cases_sha256: df28790ac665b9eab4cc8794cd4c7ae6edb90c1d002b0b43ed045e5a64e1d700
owned: task43.go
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/go2/humaneval-43-go.base/NOTICE.md
---
tier: flash
PATHS: task43.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/43 kind=spec-impl

# pairs sum to zero (Go)

## The task

pairs_sum_to_zero takes a list of integers as an input.
it returns True if there are two distinct elements in the list that
sum to zero, and False otherwise.
>>> pairs_sum_to_zero([1, 3, 5, 0])
False
>>> pairs_sum_to_zero([1, 3, -2, 1])
False
>>> pairs_sum_to_zero([1, 2, 3, 7])
False
>>> pairs_sum_to_zero([2, 4, -5, 3, 5, 7])
True
>>> pairs_sum_to_zero([1])
False

## Interface

Implement these functions in `task43.go`, package `task43` (Go 1.26 or newer, standard library only):

```go
func PairsSumToZero(l []int) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/43` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
