---
family: corpus
slot: mbpp-71-scala
language: scala
corpus_language: scala
revision: 1
base: dfa314547eefcb8d4f69e3312c724a2d0000a88f
base_files_sha256: b4a3f378b54b524dd2e500e4b6c3f9a09c3014094dd358d8a90008c84a9fe1cd
cases_sha256: 5d907eb0778d89eb795aa1ea149d53a275c488080bbe95f8819cf7b7b574f812
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/scala/mbpp-71-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/71 kind=spec-impl

# comb sort (Scala)

## The task

Write a function to sort a list of elements.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `comb_sort`(`nums`: List[Long]): List[Long]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/71` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
