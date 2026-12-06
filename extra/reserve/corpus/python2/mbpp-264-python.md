---
family: corpus
slot: mbpp-264-python
language: python2
corpus_language: python
revision: 1
base: 29d027768d6b3bc176770882f0d0a25f3afdf844
base_files_sha256: c24e69ed2c26cf0879ed412998dc3b671fb0214dd5c158df1f590ded2e93e97a
cases_sha256: 785dc4bfcee67490ba8e3b82d9aff29083653973c000b666f7409adbb285cd27
owned: 264.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-264-python.base/NOTICE.md
---
tier: flash
PATHS: 264.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/264 kind=spec-impl

# dog age (Python)

## The task

The input is a whole age of at least 3 human years. Two human years correspond to 21 dog years. Each additional whole human year contributes four dog years. Return the age in dog years as an integer.

## Interface

Implement these functions in `264.py` (Python 3.11 or newer, standard library only):

```python
def dog_age(h_age: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/264` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
