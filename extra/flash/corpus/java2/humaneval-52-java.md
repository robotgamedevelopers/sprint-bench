---
family: corpus
slot: humaneval-52-java
language: java2
corpus_language: java
revision: 1
base: 5e27054069d006be3fd0816307d6d24bdd3e6e47
base_files_sha256: 6032b86fa6db853d1ba8258b783a4512795e25277a686e4240ce29fcf0895433
cases_sha256: 4bbe3a7ac0da0992a19fb1b50d27c5ab3050982e1ae0a34581d3745ba84d7bda
owned: Solution.java
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/java2/humaneval-52-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=humaneval/52 kind=spec-impl

# below threshold (Java)

## The task

Return True if all numbers in the list l are below threshold t.
>>> below_threshold([1, 2, 4, 10], 100)
True
>>> below_threshold([1, 20, 4, 10], 5)
False

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static boolean solve_below_threshold(List<Long> arg_l, long arg_t)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/52` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
