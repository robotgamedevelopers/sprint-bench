---
family: corpus
slot: mbpp-310-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 4c84e2d11e03e5cd6620b0f53147bf882a99dd40
base_files_sha256: 72e880e2cb4afb927f49872ab506e2d275704bfb5bd283eb29c934ef1ef0dc9a
cases_sha256: 6d2f13f01e98e059c62bd72cef1694d3fc2ff786e60dc2a84320e6faf56f03c4
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/kotlin/mbpp-310-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/310 kind=spec-impl

# string to tuple (Kotlin)

## The task

Return the individual Unicode characters of the input in their original order after discarding whitespace. Whitespace consists of Unicode White_Space and the separators U+001C through U+001F.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `stringToTuple`(`str1`: String): List<String>
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/310` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
