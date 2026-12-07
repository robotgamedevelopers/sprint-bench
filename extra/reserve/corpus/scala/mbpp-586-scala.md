---
family: corpus
slot: mbpp-586-scala
language: scala
corpus_language: scala
revision: 1
base: e4885c547054c6012c5f325f567d6ca25fffecf0
base_files_sha256: 4263d2768910aad8d3bd9e69b98e326aef51ebcf3dd73198d7334d44cf0f3f9b
cases_sha256: 150214c79e3a654d83bb4c2732686d6e7fd93a3fd46bbd99c6a11dab142c8123
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/scala/mbpp-586-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/586 kind=spec-impl

# split Arr (Scala)

## The task

Write a function to split a list at the nth eelment and add the first part to the end.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `split_arr`(`l`: List[Long], `n`: Long): List[Long]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/586` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
