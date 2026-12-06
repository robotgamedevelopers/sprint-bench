---
family: corpus
slot: humaneval-155-java
language: java2
corpus_language: java
revision: 1
base: 97821c27bfe5bbc74b693f5827e3cb0670628a21
base_files_sha256: b834b0cb3e4553a26562547169bb551472c6bbc6b89468b045854db5c521790f
cases_sha256: 40de86b7afee53d297fa6295064782fee0ff93aea6a4c85f16669a4bb1ecaa7e
owned: Solution.java
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/java2/humaneval-155-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=humaneval/155 kind=spec-impl

# even odd count (Java)

## The task

Given an integer. return a tuple that has the number of even and odd digits respectively.

Example:
   even_odd_count(-12) ==> (1, 1)
   even_odd_count(123) ==> (1, 2)

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static CardTuple2<Long, Long> solve_even_odd_count(long arg_num)
```

Supplied records use item1(), item2(), … in declaration order.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/155` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
