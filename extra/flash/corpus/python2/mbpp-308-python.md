---
family: corpus
slot: mbpp-308-python
language: python2
corpus_language: python
revision: 1
base: 70a75054eb12afc306303bd43a10f21982a7695e
base_files_sha256: 65bb69fce8d3e77a81c1fcc255721b899d04d57df3a9f395276892ff127f970d
cases_sha256: f51a7167f095078bf630c53c97dedb7dc0094b6845c20508fa1a2566f070c640
owned: 308.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-308-python.base/NOTICE.md
---
tier: flash
PATHS: 308.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/308 kind=spec-impl

# large product (Python)

## The task

Write a function to find the specified number of largest products from two given lists, selecting one factor from each list.

## Interface

Implement these functions in `308.py` (Python 3.11 or newer, standard library only):

```python
def large_product(nums1: list[int], nums2: list[int], n: int) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/308` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
