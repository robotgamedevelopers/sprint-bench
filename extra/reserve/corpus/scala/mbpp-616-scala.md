---
family: corpus
slot: mbpp-616-scala
language: scala
corpus_language: scala
revision: 1
base: d9a3b364c9ffebcfc6b3547f9c090b28e1ae5237
base_files_sha256: f9baaa9811621b76b3f17f1726db25edf1cd60f9fafbc676f04d14a9c7bde1aa
cases_sha256: 129ee83330136d90b358c0efdd123b383c3f86020dc797bdc0f48a46a9e0f91d
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/scala/mbpp-616-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/616 kind=spec-impl

# tuple modulo (Scala)

## The task

Write a function which takes two tuples of the same length and performs the element wise modulo.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `tuple_modulo`(`test_tup1`: List[Long], `test_tup2`: List[Long]): List[Long]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/616` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
