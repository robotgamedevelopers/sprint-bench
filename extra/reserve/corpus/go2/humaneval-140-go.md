---
family: corpus
slot: humaneval-140-go
language: go2
corpus_language: go
revision: 1
base: 53c1d93cfba658ca52779a357366a31b46dcd68d
base_files_sha256: 4af30dac3ee88f76bfe1d243375d26dadaafa99047e920457bc45f580ee8d677
cases_sha256: 7549d27496d6b5b45bd49ab7db48d52d1fbf1fd24e4cb5c6f454078e6751fac3
owned: task140.go
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/go2/humaneval-140-go.base/NOTICE.md
---
tier: flash
PATHS: task140.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=humaneval/140 kind=spec-impl

# fix spaces (Go)

## The task

Given a string text, replace all spaces in it with underscores, 
and if a string has more than 2 consecutive spaces, 
then replace all consecutive spaces with - 

fix_spaces("Example") == "Example"
fix_spaces("Example 1") == "Example_1"
fix_spaces(" Example 2") == "_Example_2"
fix_spaces(" Example   3") == "_Example-3"

## Interface

Implement these functions in `task140.go`, package `task140` (Go 1.26 or newer, standard library only):

```go
func FixSpaces(text string) string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/140` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
