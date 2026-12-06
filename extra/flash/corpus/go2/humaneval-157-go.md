---
family: corpus
slot: humaneval-157-go
language: go2
corpus_language: go
revision: 1
base: cb88019ddf631e0bd1ae5b771ff0714b8cd03a91
base_files_sha256: 93a3d7cffcab3823072f3f8e8880f8b3bb6b639cb833a8a3ce9c26b3b228cec6
cases_sha256: 605946caf79e8403382c93f76a1846df7e688146c244df16aee3bc9a128ef35e
owned: task157.go
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/go2/humaneval-157-go.base/NOTICE.md
---
tier: flash
PATHS: task157.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/157 kind=spec-impl

# right angle triangle (Go)

## The task

Given the lengths of the three sides of a triangle. Return True if the three
sides form a right-angled triangle, False otherwise.
A right-angled triangle is a triangle in which one angle is right angle or 
90 degree.
Example:
right_angle_triangle(3, 4, 5) == True
right_angle_triangle(1, 2, 3) == False

## Interface

Implement these functions in `task157.go`, package `task157` (Go 1.26 or newer, standard library only):

```go
func RightAngleTriangle(a int, b int, c int) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/157` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
