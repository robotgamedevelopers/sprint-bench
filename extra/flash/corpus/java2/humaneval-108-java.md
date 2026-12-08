---
family: corpus
slot: humaneval-108-java
language: java2
corpus_language: java
revision: 1
base: 219feee3a32e55f46fdbb88a06a87428955bb21e
base_files_sha256: e7af9e862a333f8775eb272f6d1cce0a86e9fea7c1c5976315c719571b5e12b1
cases_sha256: 305a4b70d92396578783faa1a93aad897cf3e7ee6e28fe1fb8f65d79342bb932
owned: Solution.java
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/java2/humaneval-108-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=humaneval/108 kind=spec-impl

# count nums (Java)

## The task

Write a function count_nums which takes an array of integers and returns
the number of elements which has a sum of digits > 0.
If a number is negative, then its first signed digit will be negative:
e.g. -123 has signed digits -1, 2, and 3.
>>> count_nums([]) == 0
>>> count_nums([-1, 11, -11]) == 1
>>> count_nums([1, 1, 2]) == 3

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static long solve_count_nums(List<Long> arg_arr)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/108` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
