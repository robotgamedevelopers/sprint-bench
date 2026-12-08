---
family: corpus
slot: mbpp-622-scala
language: scala
corpus_language: scala
revision: 1
base: 03b23a67c4872bb9528320911a9c7baa0c2f3e27
base_files_sha256: 220dadeca90f6d0749d7e0af11aad45ad9f70443d181028ff17b5244bfe4bf02
cases_sha256: 5f05c022fae3cedfe1a8f428c8975218e3f339eca73ba967bf1425660120bd90
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/scala/mbpp-622-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/622 kind=spec-impl

# get median (Scala)

## The task

Given two nonempty integer lists of equal length, each sorted in nondecreasing order, return the median of their combined elements. The parameter `n` is the length of each list. Compute the arithmetic mean of the two central elements, including when they are equal.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `get_median`(`arr1`: List[Long], `arr2`: List[Long], `n`: Long): Double
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/622` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
