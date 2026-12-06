---
family: corpus
slot: humaneval-132-go
language: go2
corpus_language: go
revision: 1
base: 061522beba929eaee3ff718babf849a79e9770ff
base_files_sha256: bb770882d3f7fce67de28cb21a3534dbb92e9e9d281bd1f623d0762e8b8bdaa9
cases_sha256: de36873b29e440307cfeaae3300251d4242cd01a78b40b836e9dde3c016df465
owned: task132.go
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/go2/humaneval-132-go.base/NOTICE.md
---
tier: flash
PATHS: task132.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/132 kind=spec-impl

# is nested (Go)

## The task

Create a function that takes a string as input which contains only square brackets.
The function should return True if and only if there is a valid subsequence of brackets 
where at least one bracket in the subsequence is nested.

is_nested('[[]]') ➞ True
is_nested('[]]]]]]][[[[[]') ➞ False
is_nested('[][]') ➞ False
is_nested('[]') ➞ False
is_nested('[[][]]') ➞ True
is_nested('[[]][[') ➞ True

Equivalently, four distinct indices in increasing order must spell [ [ ] ]. The subsequence may skip other characters.

## Interface

Implement these functions in `task132.go`, package `task132` (Go 1.26 or newer, standard library only):

```go
func IsNested(string string) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/132` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
