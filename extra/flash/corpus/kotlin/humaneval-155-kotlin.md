---
family: corpus
slot: humaneval-155-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 1d43b3e8f3d48462339358aa90255326dba7b5f9
base_files_sha256: bcb911e91e145e576e47978dc07bd3a5d26091b1e012a8bbf1193a2d27086a7e
cases_sha256: 9d9a85eafb54b7bc38b70e58131b3f50d7c66b9c187cacd0751d31922e8be8dc
owned: Solution.kt
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/kotlin/humaneval-155-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=humaneval/155 kind=spec-impl

# even odd count (Kotlin)

## The task

Given an integer. return a tuple that has the number of even and odd digits respectively.

Example:
   even_odd_count(-12) ==> (1, 1)
   even_odd_count(123) ==> (1, 2)

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `evenOddCount`(`num`: Long): Pair<Long, Long>
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/155` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
