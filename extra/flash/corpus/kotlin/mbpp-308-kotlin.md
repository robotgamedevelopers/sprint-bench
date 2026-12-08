---
family: corpus
slot: mbpp-308-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: bd2f20c22204bb2953add6efd21d48b72228e876
base_files_sha256: f20dd0872fc65cec942d77d7c68ae07e67edc807e4b693925d469baa1fabefac
cases_sha256: 01263661ca2e387621540494bd5dd359c9e1f80aebb950e3b50782fcc9cb1717
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/kotlin/mbpp-308-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/308 kind=spec-impl

# large product (Kotlin)

## The task

Write a function to find the specified number of largest products from two given lists, selecting one factor from each list. Return up to `n` products in descending order. Count every pair of positions, one from each list, so equal products can appear more than once.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `largeProduct`(`nums1`: List<Long>, `nums2`: List<Long>, `n`: Long): List<Long>
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/308` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
