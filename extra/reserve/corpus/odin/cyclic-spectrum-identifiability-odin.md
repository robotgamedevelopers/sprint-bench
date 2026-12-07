---
family: corpus
slot: cyclic-spectrum-identifiability-odin
language: odin
corpus_language: odin
revision: 1
base: cfd56118a392d4d1d3c1ef7da6ac009b94bc6c21
base_files_sha256: dea2af0114034013fe2d5870e413731e69c706e656a0019e284fa17543a2a8d5
cases_sha256: 9661733af3c7ac00a7464ba808a64afd88ea46e4357287a380943e86b704d2bb
owned: solution/solution.odin
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/odin/cyclic-spectrum-identifiability-odin.base/NOTICE.md
---
tier: beyond
PATHS: solution/solution.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (Odin)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement these procedures in `solution/solution.odin`, package `solution`,
using Odin dev-2026-11 or newer and its standard library.

```odin
cyclic_fibers :: proc(k: i64, counts: []i64) -> string
```

Integers are signed 64-bit. Lists and sets use slices. Set members must be unique. optional values use the built-in Maybe(T) union (nil means absent).
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (driver_gate/main.odin) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Original evaluation-only task, authored by Stella for the Sprint Bench contributors, 2026-12-06. Original wording, examples, oracle and references.
