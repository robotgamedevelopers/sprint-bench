---
family: corpus
slot: humaneval-26-scala
language: scala
corpus_language: scala
revision: 1
base: 81202e7d1896889035f36c00aa1396f85a27679b
base_files_sha256: d6520bc432888949754d6aa4e4c14da809ec6351d1ee4c63f6a4d1ffe63859aa
cases_sha256: 21514e7939117b4f50c39de59b996d3b028401496a85a34761ed7c91fc88bf83
owned: Solution.scala
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/scala/humaneval-26-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=humaneval/26 kind=spec-impl

# remove duplicates (Scala)

## The task

From a list of integers, remove all elements that occur more than once.
Keep order of elements left the same as in the input.
>>> remove_duplicates([1, 2, 3, 2, 4])
[1, 3, 4]

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `remove_duplicates`(`numbers`: List[Long]): List[Long]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/26` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
