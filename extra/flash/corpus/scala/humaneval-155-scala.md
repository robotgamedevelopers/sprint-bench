---
family: corpus
slot: humaneval-155-scala
language: scala
corpus_language: scala
revision: 1
base: 932caf30cff210981877871f1b251c748b016067
base_files_sha256: 537016d8f1f6ecece92007af59c9ea036eb6bd1ea4d14ddd62cf5e48837bdf1e
cases_sha256: 691ca04cda7e39e9c7451b9695f2a681c3cbf3735a0ed3c9ef3df662f8488d7b
owned: Solution.scala
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/scala/humaneval-155-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=humaneval/155 kind=spec-impl

# even odd count (Scala)

## The task

Given an integer. return a tuple that has the number of even and odd digits respectively.

Example:
   even_odd_count(-12) ==> (1, 1)
   even_odd_count(123) ==> (1, 2)

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `even_odd_count`(`num`: Long): Tuple2[Long, Long]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/155` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
