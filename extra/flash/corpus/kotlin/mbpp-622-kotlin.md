---
family: corpus
slot: mbpp-622-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 1ca1158561362af3cc48fc357b3e3e28149282e2
base_files_sha256: 6c84cf6e81b3fc135466e7be9148348be7fa53ad252d4f0a962fad62e4b18fab
cases_sha256: 691b72f383e61f361fc35290aaa8324b53dae25e57c222894a6a27885cfd1e69
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/kotlin/mbpp-622-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/622 kind=spec-impl

# get median (Kotlin)

## The task

Given two nonempty integer lists of equal length, each sorted in nondecreasing order, return the median of their combined elements. The parameter `n` is the length of each list. Compute the arithmetic mean of the two central elements, including when they are equal.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `getMedian`(`arr1`: List<Long>, `arr2`: List<Long>, `n`: Long): Double
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/622` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
