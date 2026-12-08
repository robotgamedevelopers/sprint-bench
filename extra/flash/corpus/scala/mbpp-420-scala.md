---
family: corpus
slot: mbpp-420-scala
language: scala
corpus_language: scala
revision: 1
base: 22189bcf24a5a01e14b12786caff9e4814dcf3c2
base_files_sha256: 8eae90ca06b9c4b5bd9fc0135540c941e18c6f2a736161536ff68b6301542953
cases_sha256: 1d35e7e11e7202fbe147380f12fc6ff90f350b19073e949dcf251ef45d6d79c9
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/scala/mbpp-420-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/420 kind=spec-impl

# cube Sum (Scala)

## The task

Write a function to find the cube sum of first n even natural numbers.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `cube_sum`(`n`: Long): Long
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/420` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
