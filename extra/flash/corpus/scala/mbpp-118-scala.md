---
family: corpus
slot: mbpp-118-scala
language: scala
corpus_language: scala
revision: 2
base: 14c0253347db746715f812254d3c5c10ab1116f5
base_files_sha256: 5102c404c6de799739bcfdff851692e4834dd4d1c03d9ed75c30148a72de5aab
cases_sha256: 73926c0d34f0af3e8046317aada6fd6c22272c5c9ae0e98b5636ac9d0f1a796a
owned: Solution.scala
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/scala/mbpp-118-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=mbpp/118 kind=spec-impl

# string to list (Scala)

## The task

Write a function to convert a string to a list of strings split on the space character.

Split at every ASCII space (U+0020). Keep every empty field, including leading, adjacent and trailing empty fields. The empty string yields `[""]`. For example, `" a  "` yields `["", "a", "", ""]`.

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `string_to_list`(`string`: String): List[String]
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/118` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
