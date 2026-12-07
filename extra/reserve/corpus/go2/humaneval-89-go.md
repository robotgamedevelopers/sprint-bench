---
family: corpus
slot: humaneval-89-go
language: go2
corpus_language: go
revision: 1
base: dfd1b74c51fd794aa4800585301b88dba903d754
base_files_sha256: 37bfe42624bffbb2ab56af2a277425ba87b6f9b324dc697a706226e4f3b22cf3
cases_sha256: 3162a6c8e3025ec798a901d28faf2e9d4ba8b640b562c4671fad8c28b5d3db8a
owned: task89.go
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/go2/humaneval-89-go.base/NOTICE.md
---
tier: flash
PATHS: task89.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/89 kind=spec-impl

# encrypt (Go)

## The task

Create a function encrypt that takes a string as an argument and
returns a string encrypted with the alphabet being rotated. 
The alphabet should be rotated in a manner such that the letters 
shift forward by four places, wrapping from z to a. Apply this rotation to lowercase ASCII letters and preserve every other character.
For example:
encrypt('hi') returns 'lm'
encrypt('asdfghjkl') returns 'ewhjklnop'
encrypt('gf') returns 'kj'
encrypt('et') returns 'ix'

## Interface

Implement these functions in `task89.go`, package `task89` (Go 1.26 or newer, standard library only):

```go
func Encrypt(s string) string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/89` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
