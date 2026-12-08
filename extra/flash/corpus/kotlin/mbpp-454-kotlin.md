---
family: corpus
slot: mbpp-454-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: cf49b68e23e840e9f66803254535ffde7e1a8179
base_files_sha256: 18b47dbdaa85d1bccbbb8822ef4ff449e70a19fdc87aba80e8facf0e154780e1
cases_sha256: 3262a602464b70bfccf230d96be83cb9f96bbce2512bdac6e1f538b248ee0e02
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/kotlin/mbpp-454-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/454 kind=spec-impl

# text match wordz (Kotlin)

## The task

Write a function that matches a word containing 'z'.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `textMatchWordz`(`text`: String): Boolean
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/454` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
