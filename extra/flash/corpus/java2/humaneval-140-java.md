---
family: corpus
slot: humaneval-140-java
language: java2
corpus_language: java
revision: 1
base: 863303a0512b8d49c67191ada3081de6db7dd469
base_files_sha256: 5790448d23f53461802fec02f52e1bf78a6d80720662a5fbe35d31183cdad77d
cases_sha256: 1d55a62d65cb96a3a56a810fc3d130c0ea25e3c4be90c96ba2f4a2dadc41eaca
owned: Solution.java
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/java2/humaneval-140-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=humaneval/140 kind=spec-impl

# fix spaces (Java)

## The task

Given a string text, replace all spaces in it with underscores, 
and if a string has more than 2 consecutive spaces, 
then replace all consecutive spaces with - 

fix_spaces("Example") == "Example"
fix_spaces("Example 1") == "Example_1"
fix_spaces(" Example 2") == "_Example_2"
fix_spaces(" Example   3") == "_Example-3"

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static String solve_fix_spaces(String arg_text)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/140` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
