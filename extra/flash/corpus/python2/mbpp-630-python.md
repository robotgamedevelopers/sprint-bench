---
family: corpus
slot: mbpp-630-python
language: python2
corpus_language: python
revision: 1
base: b06492723da3d1baddc1f997199ff08d8af77827
base_files_sha256: aab7b130251ebd9cf6fcb2e10628d19013a5c33d73c4d1b384886ad0e0722d38
cases_sha256: 614992c9a769ba6515f60b1c04feb3b8dc29913edcad0d450f04f2386be5916c
owned: 630.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-630-python.base/NOTICE.md
---
tier: flash
PATHS: 630.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/630 kind=spec-impl

# get coordinates (Python)

## The task

Given a coordinate as a list of integers, return all coordinates obtained by subtracting 1, keeping the original value, or adding 1 independently on each axis. Include the center itself. Return the coordinates in lexicographic ascending order, so the last axis varies fastest.

## Interface

Implement these functions in `630.py` (Python 3.11 or newer, standard library only):

```python
def get_coordinates(test_tup: list[int]) -> list[list[int]]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/630` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
