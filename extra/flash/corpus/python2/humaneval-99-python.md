---
family: corpus
slot: humaneval-99-python
language: python2
corpus_language: python
revision: 1
base: 314fee2f076cf99e3c4e910a598997cb62a3c508
base_files_sha256: 15e76eae1017e45921029ab298ba0f428d712a9d7cae75372792c6c74fe1b67f
cases_sha256: 4b3b4d0e3d381453113b0fb7c2c5c421c0d7802e4ffa0b24a8f438fc368d49d1
owned: 99.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-99-python.base/NOTICE.md
---
tier: flash
PATHS: 99.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/99 kind=spec-impl

# closest integer (Python)

## The task

Create a function that takes a value (string) representing a number
and returns the closest integer to it. If the number is equidistant
from two integers, round it away from zero.

Examples
>>> closest_integer("10")
10
>>> closest_integer("15.3")
15

Note:
Rounding away from zero means that if the given number is equidistant
from two integers, the one you should return is the one that is the
farthest from zero. For example closest_integer("14.5") should
return 15 and closest_integer("-14.5") should return -15.

## Interface

Implement these functions in `99.py` (Python 3.11 or newer, standard library only):

```python
def closest_integer(value: str) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/99` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
