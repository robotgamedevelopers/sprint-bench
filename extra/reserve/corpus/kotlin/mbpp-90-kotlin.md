---
family: corpus
slot: mbpp-90-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 20674994cc4df6b8601b82fb8021efb4f2a7a26f
base_files_sha256: df8714169dbd8b7fe44373dad655d6864319b88f044f5188f0178f47a4b1012c
cases_sha256: 0b17916086150d1df12939d8aef9ef8a7f33cedcaaa58049c8a3dec9e36b2b91
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/kotlin/mbpp-90-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/90 kind=spec-impl

# len log (Kotlin)

## The task

Write a function to find the length of the longest word.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `lenLog`(`list1`: List<String>): Long
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/90` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
