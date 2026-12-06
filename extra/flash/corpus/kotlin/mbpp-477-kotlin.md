---
family: corpus
slot: mbpp-477-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: fc4ff0152616e2c1d946cc7d977bdcfdd265bc63
base_files_sha256: dbb0803a1213ab814d46a20267bac43bad335e38ee46b7b6cd2d69884de3739b
cases_sha256: 18c5cff28d15ed199cf9e81c5e454f92dc81eac579d5d2c492df39bb8313268e
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/kotlin/mbpp-477-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/477 kind=spec-impl

# is lower (Kotlin)

## The task

Write a function to convert the given string to lower case.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `isLower`(`string`: String): String
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/477` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
