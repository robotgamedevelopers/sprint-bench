---
family: corpus
slot: mbpp-616-kotlin
language: kotlin
corpus_language: kotlin
revision: 2
base: 5533a5e2e60b4d108200dfa0f087a6b27ad771b6
base_files_sha256: a7b5e01212660aa475df2ca862f0e20d5d782877b76881395c526ad2fa34ad7d
cases_sha256: 55f2737f13d64c3cb8f04c2bc52ad271de77e87137fe21bc4a3e78a30029d61f
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/kotlin/mbpp-616-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/616 kind=spec-impl

# tuple modulo (Kotlin)

## The task

Write a function which takes two tuples of the same length and performs the element wise modulo.

For each pair of integers `a` and `b`, return `a − b × floor(a / b)`. Every divisor is nonzero. A nonzero result has the same sign as the divisor. For example, `[-2, 2]` and `[5, -5]` yield `[3, -3]`.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `tupleModulo`(`testTup1`: List<Long>, `testTup2`: List<Long>): List<Long>
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/616` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
