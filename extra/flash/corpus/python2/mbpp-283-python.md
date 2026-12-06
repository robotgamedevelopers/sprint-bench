---
family: corpus
slot: mbpp-283-python
language: python2
corpus_language: python
revision: 1
base: 2b7ad359a37986d1ed4e3bb9449ddceec102aa6c
base_files_sha256: 1cc20aedfd747e6b7011c9142f796157fd62cb072d06bab8836fff27e1c046ec
cases_sha256: 0347fbe46028fbafe14dd84a730079a29265aac2ffcdba94cb60bc7f3cad2153
owned: 283.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-283-python.base/NOTICE.md
---
tier: flash
PATHS: 283.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/283 kind=spec-impl

# validate (Python)

## The task

Write a python function takes in an integer and check whether the frequency of each digit in the integer is less than or equal to the digit itself.

## Interface

Implement these functions in `283.py` (Python 3.11 or newer, standard library only):

```python
def validate(n: int) -> bool:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/283` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
