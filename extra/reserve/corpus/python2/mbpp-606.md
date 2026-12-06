---
family: corpus
slot: mbpp-606
language: python2
corpus_language: python
revision: 1
base: f4fff4656c935b1789a783ac663f5ce0d349ac21
base_files_sha256: dd5c9d5147ec1232b040ee2e28a4b6d437b778eb985e2fe9fd49db0759260a8e
cases_sha256: 1c3da3457278da0564f7fd7215bffc22c1f40b2124cb51094330e3f4cc613395
owned: 606.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-606.base/NOTICE.md
admission: a26eca3ec7f35e0cc81c11303535f121e86229e17bb822093ff37eec682d4ae9
---
tier: flash
PATHS: 606.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/606 kind=spec-impl

# radian degree (Python)

## The task

Write a function to convert degrees to radians.

## Interface

Implement these functions in `606.py` (Python 3.11 or newer, standard library only):

```python
def radian_degree(degree: int) -> float:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/606` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
