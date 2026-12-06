---
family: corpus
slot: mbpp-614-python
language: python2
corpus_language: python
revision: 1
base: 2b445bae631c323a2710dd3e92111b44fdc02bf6
base_files_sha256: 46f838795376db7f82fd339e95f6625858222faeb05a19dd9d38211edb2859c3
cases_sha256: bbf6c01d15b74352c6cbb5116e575e4a004f6712aa495a8afa7efcce4901b5d9
owned: 614.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-614-python.base/NOTICE.md
---
tier: flash
PATHS: 614.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/614 kind=spec-impl

# cummulative sum (Python)

## The task

Write a function to find the cumulative sum of all the values that are present in the given tuple list.

## Interface

Implement these functions in `614.py` (Python 3.11 or newer, standard library only):

```python
def cummulative_sum(test_list: list[list[int]]) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/614` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
