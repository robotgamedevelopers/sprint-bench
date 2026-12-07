---
family: corpus
slot: mbpp-139-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 65ffcc44835d220a617cb46ceb496558779a2289
base_files_sha256: 0c3add0596ac33533adb5e2ba5a75470945f204e1b3b3f10692a6a7aabfc32a7
cases_sha256: ec7c46a44104ceeef6d97b4e0ad4f15d4606e98f9c502546c0fad4cd49848560
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/kotlin/mbpp-139-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/139 kind=spec-impl

# circle circumference (Kotlin)

## The task

Write a function to find the circumference of a circle.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `circleCircumference`(`r`: Long): Double
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/139` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
