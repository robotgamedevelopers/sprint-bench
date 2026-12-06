---
family: corpus
slot: humaneval-128-python
language: python2
corpus_language: python
revision: 1
base: 2b72d2bfbe2fb3b2fa4a2f3d998aa3b1055d494b
base_files_sha256: 73e554de116ba117741b9ccb23612887569fa276a945e1b581bcf0019cc88e15
cases_sha256: 6f794cccb04bcd50fef6dd7b4279bf181d416ca68d07ce94ab659adf91f76185
owned: 128.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-128-python.base/NOTICE.md
---
tier: flash
PATHS: 128.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/128 kind=spec-impl

# prod signs (Python)

## The task

You are given an array arr of integers and you need to return
sum of magnitudes of integers multiplied by product of all signs
of each number in the array, represented by 1, -1 or 0.
Note: return None for empty arr.

Example:
>>> prod_signs([1, 2, 2, -4]) == -9
>>> prod_signs([0, 1]) == 0
>>> prod_signs([]) == None

## Interface

Implement these functions in `128.py` (Python 3.11 or newer, standard library only):

```python
def prod_signs(arr: list[int]) -> int | None:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/128` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
