---
family: corpus
slot: humaneval-134-python
language: python2
corpus_language: python
revision: 1
base: 105fa48e95266ce9a3872bf66e9dc68971bddf7d
base_files_sha256: e897f382829f3f8d36c2fdb0852af1d72ddb2d34ffccd804650dc0dd93491746
cases_sha256: c3d3e2b56438a43c48ae6f24a3c3c4c247d28778cb53db305d3089b306ec9e46
owned: 134.py
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/python2/humaneval-134-python.base/NOTICE.md
---
tier: flash
PATHS: 134.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/134 kind=spec-impl

# check if last char is a letter (Python)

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

Implement these functions in `134.py` (Python 3.11 or newer, standard library only):

```python
def check_if_last_char_is_a_letter(txt: str) -> bool:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/134` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
