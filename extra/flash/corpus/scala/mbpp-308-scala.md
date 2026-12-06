---
family: corpus
slot: mbpp-308-scala
language: scala
corpus_language: scala
revision: 1
base: a2609be55ea3664adf6fc7ceeb0dc56b137a9a0b
base_files_sha256: 05ef2298b520dd5658d07cc93a749d5dd371deb45a62f16a392b7e75da98397f
cases_sha256: 0d9bdd584cee58e20bf49a501a290ed64eeace5a9e919c4bba95c9134e4251d5
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/scala/mbpp-308-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/308 kind=spec-impl

# large product (Scala)

## The task

Write a function to find the specified number of largest products from two given lists, selecting one factor from each list. Return up to `n` products in descending order. Count every pair of positions, one from each list, so equal products can appear more than once.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `large_product`(`nums1`: List[Long], `nums2`: List[Long], `n`: Long): List[Long]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/308` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
