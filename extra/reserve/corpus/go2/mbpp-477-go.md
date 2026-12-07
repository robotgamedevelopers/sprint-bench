---
family: corpus
slot: mbpp-477-go
language: go2
corpus_language: go
revision: 1
base: 55ca8add4ad5f0b9b5352f1aeacbe5a6f9b07a4e
base_files_sha256: 50c156b7455c14ffcaf7ba34964b530a79dc1717d4107e43fce7bc08f07f89ba
cases_sha256: 72d55eca11b7fec2f9847c9c1aa2c986a1dd2707f9f11a323acc9e36917881bf
owned: task477.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/go2/mbpp-477-go.base/NOTICE.md
---
tier: flash
PATHS: task477.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/477 kind=spec-impl

# is lower (Go)

## The task

Write a function to convert the given string to lower case.

## Interface

Implement these functions in `task477.go`, package `task477` (Go 1.26 or newer, standard library only):

```go
func IsLower(string string) string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/477` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
