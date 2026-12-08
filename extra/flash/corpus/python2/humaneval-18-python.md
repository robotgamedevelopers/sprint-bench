---
family: corpus
slot: humaneval-18-python
language: python2
corpus_language: python
revision: 1
base: 68370588c6a6e9db6330b0990cb733c3339525c9
base_files_sha256: fc100202c4008a684b17c26e3a4c76920e7f1c52fe95bd9e92e9cf53a26c0588
cases_sha256: 0f4703a509368fdb41ae6ca0f7ba1b3229dfd66bbb9603433781b5ad7c1e5900
owned: 18.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-18-python.base/NOTICE.md
---
tier: flash
PATHS: 18.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/18 kind=spec-impl

# how many times (Python)

## The task

Find how many times a given substring can be found in the original string. Count overlaping cases.
>>> how_many_times('', 'a')
0
>>> how_many_times('aaa', 'a')
3
>>> how_many_times('aaaa', 'aa')
3

## Interface

Implement these functions in `18.py` (Python 3.11 or newer, standard library only):

```python
def how_many_times(string: str, substring: str) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/18` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
