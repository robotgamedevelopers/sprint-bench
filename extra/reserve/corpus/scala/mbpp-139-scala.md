---
family: corpus
slot: mbpp-139-scala
language: scala
corpus_language: scala
revision: 1
base: 6925001d9a385e4077f54bae71fe9522ba4c149a
base_files_sha256: 1f2167b776952e7b8ffaea0b877ef568c388b6e1b106dfc25012d48696b46cb6
cases_sha256: ac7438f1394fce0950cb4d19ee6b3e2d76c5c49efe01d96c88b618680cb88dcf
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/scala/mbpp-139-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/139 kind=spec-impl

# circle circumference (Scala)

## The task

Write a function to find the circumference of a circle.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `circle_circumference`(`r`: Long): Double
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/139` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
