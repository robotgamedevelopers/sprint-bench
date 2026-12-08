---
family: corpus
slot: mbpp-432-python
language: python2
corpus_language: python
revision: 2
base: f27de15400d5dca89ee9df287b80f9fcd95fbe77
base_files_sha256: 9b734997643d8021e87a3d164ffc9e86e5bd73254ab4eff1ba2d6b5958aa5899
cases_sha256: 63ff131e9bc793bb68037833c4baa4a9c26506f5d7f741430c89396c7842fc6a
owned: 432.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-432-python.base/NOTICE.md
---
tier: flash
PATHS: 432.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/432 kind=spec-impl

# median trapezium (Python)

## The task

Write a function to find the median length of a trapezium.

## Interface

Implement these functions in `432.py` (Python 3.11 or newer, standard library only):

```python
def median_trapezium(base1: int, base2: int, height: int) -> float:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/432` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
