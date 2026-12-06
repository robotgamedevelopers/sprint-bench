---
family: corpus
slot: mbpp-458-python
language: python2
corpus_language: python
revision: 1
base: 87962404f1ef3fe6512bfca6e679996edab5d44b
base_files_sha256: bd90a4ada08ae79bd188ac66d22bd40f90f7e70ce4976b182701325cb0d95deb
cases_sha256: a91b73802b0ff00e89374ea07689d283691eae0662c987c801d046b800605353
owned: 458.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-458-python.base/NOTICE.md
---
tier: flash
PATHS: 458.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/458 kind=spec-impl

# rectangle area (Python)

## The task

Write a function to find the area of a rectangle.

## Interface

Implement these functions in `458.py` (Python 3.11 or newer, standard library only):

```python
def rectangle_area(l: int, b: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/458` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
