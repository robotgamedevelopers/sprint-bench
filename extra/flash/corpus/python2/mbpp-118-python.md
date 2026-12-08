---
family: corpus
slot: mbpp-118-python
language: python2
corpus_language: python
revision: 1
base: d1be6ec08458379c5bc1d5b2d9fba594fa039972
base_files_sha256: edbb991c8ea38e49de2e1c3c835404f2651a4f9b5fa91584361c3629251dd532
cases_sha256: 17ab4720a9124f502155adb640acb0a38e63bef3121d1b059cf8079d5c03a6ba
owned: 118.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-118-python.base/NOTICE.md
---
tier: flash
PATHS: 118.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/118 kind=spec-impl

# string to list (Python)

## The task

Write a function to convert a string to a list of strings split on the space character.

## Interface

Implement these functions in `118.py` (Python 3.11 or newer, standard library only):

```python
def string_to_list(string: str) -> list[str]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/118` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
