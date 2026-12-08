---
family: corpus
slot: humaneval-134-go
language: go2
corpus_language: go
revision: 1
base: 8b208d985d6e9b1d2f6352364605c396907b0857
base_files_sha256: 194bbdc42f7c6622a442bf8ff7f36186bf485584622f6804da3fc120d4e479e6
cases_sha256: d1483c729fc06293fdcdf598529d965e8104d95e147dbb6c22a05948ac53cf3c
owned: task134.go
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/go2/humaneval-134-go.base/NOTICE.md
---
tier: flash
PATHS: task134.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/134 kind=spec-impl

# check if last char is a letter (Go)

## The task

Create a function that returns True if the last character
of a given string is an alphabetical character and is not
a part of a word, and False otherwise.
Note: "word" is a group of characters separated by space.

Examples:
check_if_last_char_is_a_letter("apple pie") ➞ False
check_if_last_char_is_a_letter("apple pi e") ➞ True
check_if_last_char_is_a_letter("apple pi e ") ➞ False
check_if_last_char_is_a_letter("") ➞ False

## Interface

Implement these functions in `task134.go`, package `task134` (Go 1.26 or newer, standard library only):

```go
func CheckIfLastCharIsALetter(txt string) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/134` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
