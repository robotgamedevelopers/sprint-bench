---
family: corpus
slot: mbpp-794-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 1ff84de2e5e272698b3bde647f3e671eff00956a
base_files_sha256: fbaa72020d4c91dd6a8bf22b993ac9390a0bcc8ffad428bffe9836b9426ae83a
cases_sha256: 2b7b97a46d486217b5b295b7bf34b8c6f8088b011bd984993657dc1cbc3b83c9
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/kotlin/mbpp-794-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/794 kind=spec-impl

# text starta endb (Kotlin)

## The task

Write a function that matches a string that has an 'a' followed by anything, ending in 'b'.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `textStartaEndb`(`text`: String): Boolean
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/794` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
