---
family: corpus
slot: sprint-math-cyclic-spectrum-identifiability-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 018d62205e7d9836dd4d18de377a6afcd666218b
base_files_sha256: 54df49ccf58b215f0a46dd33ff50b83b5352150c37d6ba213272ba722b3365c5
cases_sha256: a586d79d0dee914e549fa39849a6461cd17e4d9409cfc8ec66ef9b7efd5ea459
owned: Solution.kt
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/kotlin/sprint-math-cyclic-spectrum-identifiability-kotlin.base/NOTICE.md
---
tier: beyond
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (Kotlin)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `cyclicFibers`(`k`: Long, `counts`: List<Long>): String
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `sprint-math/cyclic-spectrum-identifiability` at `df86761500f4` (AGPL-3.0-or-later, Sprint Bench contributors. Original problem, examples, oracle and references.); see `NOTICE.md`.
