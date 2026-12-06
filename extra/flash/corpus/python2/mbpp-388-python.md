---
family: corpus
slot: mbpp-388-python
language: python2
corpus_language: python
revision: 1
base: 13c54260ef3e5d1273b8ff0a381976c3cae40c8c
base_files_sha256: 308c73679548a46e562a8b4b8b687e82c7154cfc4f6baa9dc379dc285b2bad76
cases_sha256: cfa5869a84581bd3e1390e3f31c440313672c5d3c7c00f459dac943cf4606130
owned: 388.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-388-python.base/NOTICE.md
---
tier: flash
PATHS: 388.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/388 kind=spec-impl

# highest Power of 2 (Python)

## The task

Write a python function to find the highest power of 2 that is less than or equal to n.

## Interface

Implement these functions in `388.py` (Python 3.11 or newer, standard library only):

```python
def highest_power_of_2(n: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/388` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
