---
family: corpus
slot: mbpp-644-scala
language: scala
corpus_language: scala
revision: 1
base: 98fe334db57b62d694e0632d96419519ce19ce81
base_files_sha256: 9f61b93827418545b700889ffc1f6ffb23a4c9b24c5ce5cc1620661d3dde211a
cases_sha256: b05e6c77c13e05fd9515f1230f57dbd943e5efdba7f771f4c542b0f0d98ac8db
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/scala/mbpp-644-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/644 kind=spec-impl

# reverse Array Upto K (Scala)

## The task

Write a function to reverse an array upto a given position.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `reverse_array_upto_k`(`input`: List[Long], `k`: Long): List[Long]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/644` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
