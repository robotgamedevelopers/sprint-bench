---
family: corpus
slot: mbpp-754-go
language: go2
corpus_language: go
revision: 1
base: 18d2f82c7eae5b005e19100c01fcdfdb2d66e0ee
base_files_sha256: 4059e877e901ed6c74f0b2a5675971e634b4630c293568b97f499504cf08198b
cases_sha256: 51298428d3ff1ad452930c2881d0a584bae807def25db169b1c4366fa953f55e
owned: task754.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-754-go.base/NOTICE.md
---
tier: flash
PATHS: task754.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/754 kind=spec-impl

# extract index list (Go)

## The task

Scan indices in increasing order up to the length of the shortest of the three lists. For each index where all three values agree, append that value to the result. Retain repeated values from different matching indices.

## Interface

Implement these functions in `task754.go`, package `task754` (Go 1.26 or newer, standard library only):

```go
func ExtractIndexList(l1 []int, l2 []int, l3 []int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/754` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
