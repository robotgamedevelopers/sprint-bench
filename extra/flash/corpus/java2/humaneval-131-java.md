---
family: corpus
slot: humaneval-131-java
language: java2
corpus_language: java
revision: 1
base: c3313622857b0515e954a96be4c537802161bf6e
base_files_sha256: 9b126e1672c41e3ef52d056894a14f564e2a274d86fc121ec1f3ebf16bfddc30
cases_sha256: 2209fc9350aedfc0ab14d52af125426f382e4fdbcc926b32c7c5157827a6e746
owned: Solution.java
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/java2/humaneval-131-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=humaneval/131 kind=spec-impl

# digits (Java)

## The task

Given a positive integer n, return the product of the odd digits.
Return 0 if all digits are even.
For example:
digits(1)  == 1
digits(4)  == 0
digits(235) == 15

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static long solve_digits(long arg_n)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/131` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
