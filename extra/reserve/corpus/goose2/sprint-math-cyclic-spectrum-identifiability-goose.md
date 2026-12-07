---
family: corpus
slot: sprint-math-cyclic-spectrum-identifiability-goose
language: goose2
corpus_language: goose
revision: 1
base: 18a89b452370dc1890caecf31fa6877cb339f910
base_files_sha256: fd8a68d24b0abc885742197fe187deeea699555094a4692f6d8034b0cb056f77
cases_sha256: 21cb2843614e3fa826c028c7c55fe93340f898dec3a56d5934a5689d2a1b14d0
owned: solution.goose
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/goose2/sprint-math-cyclic-spectrum-identifiability-goose.base/NOTICE.md
---
tier: beyond
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (Goose)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_cyclic_fibers(arg_k: i64, arg_counts: const i64[]&) -> u8[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `Original cyclic spectrum identifiability` at `df86761500f4` (AGPL-3.0-or-later, Sprint Bench contributors. Original evaluation mathematics problem, archived independent verifier and examples.); see `NOTICE.md`.
