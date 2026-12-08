---
family: corpus
slot: humaneval-158-python
language: python2
corpus_language: python
revision: 1
base: 3a384c28862934da3bf474d12f3326dfc450dee8
base_files_sha256: 6dd9d391ef166fb6e2349b620f3815b4c4972d7e0f9525638ddf3d1661b1aa6b
cases_sha256: 713e2fa00fbdafed2d8a63a11c5c8e934b985514b7fdb067c5fba2fb832358ec
owned: 158.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-158-python.base/NOTICE.md
---
tier: flash
PATHS: 158.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/158 kind=spec-impl

# find max (Python)

## The task

Write a function that accepts a list of strings.
The list contains different words. Return the word with maximum number
of unique characters. If multiple strings have maximum number of unique
characters, return the one which comes first in lexicographical order.

find_max(["name", "of", "string"]) == "string"
find_max(["name", "enam", "game"]) == "enam"
find_max(["aaaaaaa", "bb" ,"cc"]) == ""aaaaaaa"

## Interface

Implement these functions in `158.py` (Python 3.11 or newer, standard library only):

```python
def find_max(words: list[str]) -> str:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/158` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
