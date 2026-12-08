---
family: corpus
slot: mbpp-293-go
language: go2
corpus_language: go
revision: 1
base: 08477afcff2bbea6b7dc198735f4cd01a8ffd0dc
base_files_sha256: fcef59865a1a818d19db769423a687feff87446e19e67c79b49cc54cae2b9f68
cases_sha256: f231925c11c96e646b665be64e010941885d3bf4b80ce2ae20dcaccdedffd414
owned: task293.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-293-go.base/NOTICE.md
---
tier: flash
PATHS: task293.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/293 kind=spec-impl

# otherside rightangle (Go)

## The task

Write a function to find the third side of a right angled triangle.

The two arguments are the perpendicular legs. Return the length of the hypotenuse.

## Interface

Implement these functions in `task293.go`, package `task293` (Go 1.26 or newer, standard library only):

```go
func OthersideRightangle(w int, h int) float64
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/293` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
