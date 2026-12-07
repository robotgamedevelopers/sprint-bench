---
family: corpus
slot: humaneval-158-scala
language: scala
corpus_language: scala
revision: 1
base: dd308ce6a402859dee7ea000d1c0e66f2a32bf2f
base_files_sha256: 42fb8d6f0f4f8b25f6533edd6763bdd6292dc2711756ab47bee1e36dfb178b58
cases_sha256: f7739b353ff4a2ba9e331cf18a0ca91ef1f71c89089d506495154278e9ae8528
owned: Solution.scala
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/scala/humaneval-158-scala.base/NOTICE.md
---
tier: flash
PATHS: Solution.scala
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=scala source=humaneval/158 kind=spec-impl

# find max (Scala)

## The task

Write a function that accepts a list of strings.
The list contains different words. Return the word with maximum number
of unique characters. If multiple strings have maximum number of unique
characters, return the one which comes first in lexicographical order.

find_max(["name", "of", "string"]) == "string"
find_max(["name", "enam", "game"]) == "enam"
find_max(["aaaaaaa", "bb" ,"cc"]) == ""aaaaaaa"

## Interface

Implement the following methods in `object Solution` in `Solution.scala` (Scala 3.10.1, standard library). Collections are immutable.

```scala
def `find_max`(`words`: List[String]): String
```

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cases, tests/gate.scala) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/158` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
