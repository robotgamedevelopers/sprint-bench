---
family: corpus
slot: mbpp-454-go
language: go2
corpus_language: go
revision: 1
base: 875ee1209024b3d3f148f9bc29828a2ab704757f
base_files_sha256: 8d308ff555e18d78f0d9ba9591c203219cabbf32344a3dea6e1eb481ee129b5a
cases_sha256: c512d12fac932893536958bca42a1f59be51231ef9a374d27eff2c363aa7a284
owned: task454.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-454-go.base/NOTICE.md
---
tier: flash
PATHS: task454.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/454 kind=spec-impl

# text match wordz (Go)

## The task

Write a function that matches a word containing 'z'.

## Interface

Implement these functions in `task454.go`, package `task454` (Go 1.26 or newer, standard library only):

```go
func TextMatchWordz(text string) bool
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/454` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
