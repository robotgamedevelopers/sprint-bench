---
family: corpus
slot: humaneval-35-go
language: go2
corpus_language: go
revision: 1
base: 97dc41acefc73e887696cdf687d20c02bda45cea
base_files_sha256: f52a046e037c1882bfce1d3e2f692c68c32f902aae91e03dfb52d5cf63700513
cases_sha256: 7c8f65614ec8165f8dc78849528d27c1e2e85bb16720c3b3b8574ee1d321a2b1
owned: task35.go
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/go2/humaneval-35-go.base/NOTICE.md
---
tier: flash
PATHS: task35.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/35 kind=spec-impl

# max element (Go)

## The task

Return maximum element in the list.
>>> max_element([1, 2, 3])
3
>>> max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
123

## Interface

Implement these functions in `task35.go`, package `task35` (Go 1.26 or newer, standard library only):

```go
func MaxElement(l []int) int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/35` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
