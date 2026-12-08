---
family: corpus
slot: humaneval-26-java
language: java2
corpus_language: java
revision: 1
base: 78027a82ed55daeef465952f66d208c6c3e0e5a5
base_files_sha256: a72011fb7bb552418e9702184c053f7c7880ebfde7fab9cc609fd46f4540f02a
cases_sha256: 8e0525c1732f612aec39bc91a17c0424bc91e147bfc420c070b164484c41a48b
owned: Solution.java
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/java2/humaneval-26-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=humaneval/26 kind=spec-impl

# remove duplicates (Java)

## The task

From a list of integers, remove all elements that occur more than once.
Keep order of elements left the same as in the input.
>>> remove_duplicates([1, 2, 3, 2, 4])
[1, 3, 4]

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static List<Long> solve_remove_duplicates(List<Long> arg_numbers)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/26` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
