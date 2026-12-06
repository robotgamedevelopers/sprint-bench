---
family: corpus
slot: mbpp-292-python
language: python2
corpus_language: python
revision: 1
base: 0befaccf4323ba7a8a7852bcc3f1a71d2128f824
base_files_sha256: 66b6be8c1a9ba0969337eb6c7a1d406b6487225f27d3631ef111ed24ea1ce4cf
cases_sha256: d647ae6610d000daea85bee00914b3496b7689ade3c2eb8d5e25ecb6960a4f80
owned: 292.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-292-python.base/NOTICE.md
---
tier: flash
PATHS: 292.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/292 kind=spec-impl

# find (Python)

## The task

Write a python function to find quotient of two numbers (rounded down to the nearest integer).

## Interface

Implement these functions in `292.py` (Python 3.11 or newer, standard library only):

```python
def find(n: int, m: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/292` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
