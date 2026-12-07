---
family: corpus
slot: humaneval-134-java
language: java2
corpus_language: java
revision: 1
base: 5cbf5ad221152723f32e0750f3cfa685510d34a0
base_files_sha256: ee29fffda0fd02bf33ec5c261cbc9244ad41c48562fcb46c7e5dd941b35a908e
cases_sha256: d25d953f92cdb79bfa52e7fb4a4649c58e3c8f6998282756c51d2aeeaeb4712d
owned: Solution.java
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/java2/humaneval-134-java.base/NOTICE.md
---
tier: flash
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=humaneval/134 kind=spec-impl

# check if last char is a letter (Java)

## The task

Create a function that returns True if the last character
of a given string is an alphabetical character and is not
a part of a word, and False otherwise.
Note: "word" is a group of characters separated by space.

Examples:
check_if_last_char_is_a_letter("apple pie") ➞ False
check_if_last_char_is_a_letter("apple pi e") ➞ True
check_if_last_char_is_a_letter("apple pi e ") ➞ False
check_if_last_char_is_a_letter("") ➞ False

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static boolean solve_check_if_last_char_is_a_letter(String arg_txt)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/134` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
