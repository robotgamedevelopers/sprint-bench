---
family: corpus
slot: humaneval-14-java
language: java2
corpus_language: java
revision: 1
base: 4dca5bb494a4eb9fffaa92fb1cd5b5385e3d7dd3
base_files_sha256: 18643a2e9d9f10ee6abca04870c018e707395fbdcd6ba339f07f18528e1106fb
cases_sha256: caf494b1382595e958fcde550016f23b6b9f8fba39fbf0a6ec1c4d7033b1c93a
owned: Solution.java
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/java2/humaneval-14-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=humaneval/14 kind=spec-impl

# all prefixes (Java)

## The task

Return list of all prefixes from shortest to longest of the input string
>>> all_prefixes('abc')
['a', 'ab', 'abc']

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static List<String> solve_all_prefixes(String arg_string)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/14` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
