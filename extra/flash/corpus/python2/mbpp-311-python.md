---
family: corpus
slot: mbpp-311-python
language: python2
corpus_language: python
revision: 1
base: b8cb68b724704b697799a9bce8721b0de07b02f7
base_files_sha256: 4231ae7cb89aea34834c0f0f17b3acf17bf1515571718bb5d3a634d13e026894
cases_sha256: 6a5a2130721ad898137658de21404c5713635ecebdf6a8b05620444b2f405a5d
owned: 311.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-311-python.base/NOTICE.md
---
tier: flash
PATHS: 311.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/311 kind=spec-impl

# set left most unset bit (Python)

## The task

Write a python function to set the left most unset bit.

## Interface

Implement these functions in `311.py` (Python 3.11 or newer, standard library only):

```python
def set_left_most_unset_bit(n: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/311` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
