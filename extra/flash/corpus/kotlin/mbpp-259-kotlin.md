---
family: corpus
slot: mbpp-259-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: deb1ff7adaa8accb5944e4a26d3e6489432e9905
base_files_sha256: 27f10357347d62c9f289e4cd6e637c088034d62a779d468ae5e50ec14ea965cb
cases_sha256: a25051131d92e4bd428b0080b19105a5909a60506769d95afdd0fb58210ad54e
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/kotlin/mbpp-259-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/259 kind=spec-impl

# maximize elements (Kotlin)

## The task

Given two equal-length lists of pairs of integers, return a list of pairs in the original position order. The first and second coordinates of each output pair are the maxima of the corresponding coordinates in the two inputs.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `maximizeElements`(`testTup1`: List<Pair<Long, Long>>, `testTup2`: List<Pair<Long, Long>>): List<Pair<Long, Long>>
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/259` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
