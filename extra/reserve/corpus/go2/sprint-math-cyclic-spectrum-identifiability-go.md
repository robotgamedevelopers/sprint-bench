---
family: corpus
slot: sprint-math-cyclic-spectrum-identifiability-go
language: go2
corpus_language: go
revision: 1
base: 6f45590a8a94b614d55323477e9ca7f312909dcb
base_files_sha256: 02bbb253aba35b196cb2897529754d3bf8eb8678243621ab90339c8b11f9a76d
cases_sha256: b954566507c25d790895fa30f5098c1ecde7994987b8c105b7029420f266e2d7
owned: cyclicspectrumidentifiability.go
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/go2/sprint-math-cyclic-spectrum-identifiability-go.base/NOTICE.md
---
tier: beyond
PATHS: cyclicspectrumidentifiability.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (Go)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement these functions in `cyclicspectrumidentifiability.go`, package `cyclicspectrumidentifiability` (Go 1.26 or newer, standard library only):

```go
func CyclicFibers(k int, counts []int) string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `Original cyclic spectrum identifiability` at `df86761500f4` (AGPL-3.0-or-later, Sprint Bench contributors. Original evaluation mathematics problem, archived independent verifier and examples.); see `NOTICE.md`.
