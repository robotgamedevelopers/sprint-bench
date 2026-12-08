---
family: corpus
slot: mbpp-132-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 2d82aeb8525c21c3181caa9ce9b14fcd5bd4ba61
base_files_sha256: ad304219cb0fe53d23aeac24708998cb88a224d557f1d0847a95ffcb695559fc
cases_sha256: e16993b607bd88f1ee31d1002b17b2883f43f16c218ca37a98f4d0c2208c80b0
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/kotlin/mbpp-132-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/132 kind=spec-impl

# tup string (Kotlin)

## The task

Write a function to convert a tuple to a string.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `tupString`(`tup1`: List<String>): String
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/132` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
