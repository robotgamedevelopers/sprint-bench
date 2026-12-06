---
family: corpus
slot: mbpp-586-python
language: python2
corpus_language: python
revision: 1
base: 746e83474a6852a0cae943791d900c7208b8a8e7
base_files_sha256: 8a9d39713c825ff8941a6c6e8b2e799197b4d2587c9ad6c2149bd80959516b44
cases_sha256: 347470a7e3d3ca7bd209aadce3fa3be3e30b3c4b4ce653dac8662fc2af050d69
owned: 586.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-586-python.base/NOTICE.md
---
tier: flash
PATHS: 586.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/586 kind=spec-impl

# split Arr (Python)

## The task

Write a python function to split a list at the nth eelment and add the first part to the end.

## Interface

Implement these functions in `586.py` (Python 3.11 or newer, standard library only):

```python
def split_arr(l: list[int], n: int) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/586` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
