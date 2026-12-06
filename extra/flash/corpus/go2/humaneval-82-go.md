---
family: corpus
slot: humaneval-82-go
language: go2
corpus_language: go
revision: 1
base: 2c51defc6ad8b185da8f6600a807139919fb6597
base_files_sha256: 59dd226fdb20bc84a0b01c13697ad4a4775b4588b5b7cf6f4625ddb09419ad59
cases_sha256: b99a1ab0628cc5cf4dba1b17901d2474d02a5118642364bb28a20b091f63df4d
owned: task82.go
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/go2/humaneval-82-go.base/NOTICE.md
---
tier: flash
PATHS: task82.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/82 kind=spec-impl

# prime length (Go)

## The task

Write a function that takes a string and returns True if the string
length is a prime number or False otherwise
Examples
prime_length('Hello') == True
prime_length('abcdcba') == True
prime_length('kittens') == True
prime_length('orange') == False

## Interface

Implement these functions in `task82.go`, package `task82` (Go 1.26 or newer, standard library only):

```go
func PrimeLength(string string) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/82` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
