---
family: corpus
slot: mbpp-170-python
language: python2
corpus_language: python
revision: 1
base: 05c285f50410f78d7f9913c312d421001b07f34c
base_files_sha256: cbf7e7650a9691fb355f3dcf29f76df67e6ce5dd3fb080dc3a6d391e8fbbfbe8
cases_sha256: 4e1e558ddc591053a4cbcafac6fca5e9ef3ac6118156bd28223379bb0f9201a6
owned: 170.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-170-python.base/NOTICE.md
---
tier: flash
PATHS: 170.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/170 kind=spec-impl

# sum range list (Python)

## The task

Write a function to find the sum of numbers in a list within a range specified by two indices.

## Interface

Implement these functions in `170.py` (Python 3.11 or newer, standard library only):

```python
def sum_range_list(list1: list[int], m: int, n: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/170` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
