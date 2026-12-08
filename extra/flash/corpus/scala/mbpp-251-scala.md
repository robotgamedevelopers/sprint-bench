---
family: corpus
slot: mbpp-251-scala
language: scala
corpus_language: scala
revision: 1
base: a48b7fb27aa2c1fcbd5f4ba4f9a7e268be88cced
base_files_sha256: 674f1921490ed9171d6b4744b68faaa7c43519a9f3ca158eb3f4a9017527fe7f
cases_sha256: f63199d58f4b30bc6a2a2c247377670efa1cfdb3f5266c9d769e709c555b55e6
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/scala/mbpp-251-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/251 kind=spec-impl

# insert element (Scala)

## The task

Write a function that takes in a list and an element and inserts the element before each element in the list, and returns the resulting list.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `insert_element`(`list1`: List[String], `element`: String): List[String]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/251` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
