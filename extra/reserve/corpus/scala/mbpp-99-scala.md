---
family: corpus
slot: mbpp-99-scala
language: scala
corpus_language: scala
revision: 1
base: 64ce23984de7e4f0369f28f37527ad113fbeca30
base_files_sha256: 705147905cb26a7e7828f8094c16b08192f49996ded045589c16f9f9f72734b2
cases_sha256: 8c79f8905cea512b3fff0a6757ea6b020536f6e2126c8c60f3322d1033b4458f
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/scala/mbpp-99-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/99 kind=spec-impl

# decimal to binary (Scala)

## The task

Write a function to convert the given decimal number to its binary equivalent, represented as a string with no leading zeros. Use only the binary digits of the magnitude, with a leading minus sign for negative inputs. Return `"0"` for zero and omit the `0b` prefix.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `decimal_to_binary`(`n`: Long): String
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/99` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
