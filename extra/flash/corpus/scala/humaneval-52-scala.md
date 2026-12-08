---
family: corpus
slot: humaneval-52-scala
language: scala
corpus_language: scala
revision: 1
base: 70368e1035e54dd3b0ccfdccdc3babe3b848d613
base_files_sha256: 9420d52da17aa3e94a064bea4816d40ce6b07e2a569a43fcdcc6edd91943807c
cases_sha256: d7b250a7189ebc382acfb9a333263a355805fd9af240417c3a6da1028d9f1dda
owned: Solution.scala
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/scala/humaneval-52-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=humaneval/52 kind=spec-impl

# below threshold (Scala)

## The task

Return True if all numbers in the list l are below threshold t.
>>> below_threshold([1, 2, 4, 10], 100)
True
>>> below_threshold([1, 20, 4, 10], 5)
False

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `below_threshold`(`l`: List[Long], `t`: Long): Boolean
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/52` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
