---
family: corpus
slot: mbpp-458-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 8e4db670255de291431adf395d71c12d437a4617
base_files_sha256: 72eafa86083589fa12b7e2529aa048fe9bf4a3b5c38933935cf8d979c520f5f7
cases_sha256: 66878bbf6a2f7c350902a227cfbde9f9479815e9ac96e02db414947b5c0c787f
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/kotlin/mbpp-458-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/458 kind=spec-impl

# rectangle area (Kotlin)

## The task

Write a function to find the area of a rectangle.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `rectangleArea`(`l`: Long, `b`: Long): Long
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/458` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
