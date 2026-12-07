---
family: corpus
slot: mbpp-606-scala
language: scala
corpus_language: scala
revision: 1
base: 181d2fcb7a3e1743badc7affea738112870c7f4b
base_files_sha256: d4fc956d2bf33f9613ac725524457edc11bfeb5882c3e94069d4adb4b0160b9d
cases_sha256: c63cd6f709f6ffca394e85058f5f9a46a95bb2d8cdc9de75974de0336b419631
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/scala/mbpp-606-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/606 kind=spec-impl

# radian degree (Scala)

## The task

Write a function to convert degrees to radians.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `radian_degree`(`degree`: Long): Double
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/606` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
