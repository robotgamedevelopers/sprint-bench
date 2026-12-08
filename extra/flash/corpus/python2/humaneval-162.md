---
family: corpus
slot: humaneval-162
language: python2
corpus_language: python
revision: 1
base: e46f1da168b721422b79549fcb99c3ce1eeaf800
base_files_sha256: 5b814ef927c274c199f2c144b2b553bf13ca3372b481fc56aed18edc7e19ea99
cases_sha256: 3de02fd7685dc873e3289a875d5f2a2285ea5415f2eeea0b5397b604f61791d8
owned: 162.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-162.base/NOTICE.md
admission: a3146aa4f78d7d2adfe1bf5f49e9216605d428e396e166a50bb7ca37da09bf59
---
tier: flash
PATHS: 162.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/162 kind=spec-impl

# string to md5 (Python)

## The task

Given a string 'text', return its md5 hash equivalent string.
If 'text' is an empty string, return None.

>>> string_to_md5('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'

## Interface

Implement these functions in `162.py` (Python 3.11 or newer, standard library only):

```python
def string_to_md5(text: str) -> str | None:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/162` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
