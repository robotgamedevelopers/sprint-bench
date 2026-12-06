---
family: corpus
slot: mbpp-99-kotlin
language: kotlin
corpus_language: kotlin
revision: 1
base: 5d1b02dea9c12c29d0e6781f44c2a0e822e4c1bf
base_files_sha256: 8067d93345912a0e4607887c5897027d429d3dd7c43e974df95d36612ab6427f
cases_sha256: dafd23000cf8e0c1a84d844ea79f685347d083ff82c7bfb3eec496e99214c713
owned: Solution.kt
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/kotlin/mbpp-99-kotlin.base/NOTICE.md
---
tier: flash
PATHS: Solution.kt
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=kotlin source=mbpp/99 kind=spec-impl

# decimal to binary (Kotlin)

## The task

Write a function to convert the given decimal number to its binary equivalent, represented as a string with no leading zeros. Use only the binary digits of the magnitude, with a leading minus sign for negative inputs. Return `"0"` for zero and omit the `0b` prefix.

## Interface

Implement the top-level functions in `Solution.kt`, package `solution`, using the Kotlin standard library (Kotlin 2.4+, JVM 21).

```kotlin
fun `decimalToBinary`(`n`: Long): String
```

Integers are signed 64-bit `Long`. Return the result directly.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate.kt) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/99` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
