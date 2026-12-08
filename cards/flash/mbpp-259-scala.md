# maximize elements (Scala)

## The task

Given two equal-length lists of pairs of integers, return a list of pairs in the original position order. The first and second coordinates of each output pair are the maxima of the corresponding coordinates in the two inputs.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `maximize_elements`(`test_tup1`: List[Tuple2[Long, Long]], `test_tup2`: List[Tuple2[Long, Long]]): List[Tuple2[Long, Long]]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/259` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.

[Full card](../../extra/flash/corpus/scala/mbpp-259-scala.md) · [Starter files](../../extra/flash/corpus/scala/mbpp-259-scala.base/)
