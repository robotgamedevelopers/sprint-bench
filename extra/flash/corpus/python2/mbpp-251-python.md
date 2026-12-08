---
family: corpus
slot: mbpp-251-python
language: python2
corpus_language: python
revision: 1
base: df97adf4076ac0c8c6f58d7ab7fa4b58765c57ba
base_files_sha256: 42a52d2411d1a7e8c0e6757c4936106d431a2de1fa5d44c0dcb85dde4bfd1388
cases_sha256: eb97d459cfc27773d792e55fe0da33bee813c28af610fe20c74cad564b1b49d5
owned: 251.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-251-python.base/NOTICE.md
---
tier: flash
PATHS: 251.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/251 kind=spec-impl

# insert element (Python)

## The task

Write a function that takes in a list and an element and inserts the element before each element in the list, and returns the resulting list.

## Interface

Implement these functions in `251.py` (Python 3.11 or newer, standard library only):

```python
def insert_element(list1: list[str], element: str) -> list[str]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/251` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
