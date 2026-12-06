---
family: corpus
slot: mbpp-616-python
language: python2
corpus_language: python
revision: 1
base: 1682e1e72f3b10ae703c85e1bda65d413f7b325f
base_files_sha256: 9c826f44f188a638600986ade503f6a3b4bd2c0cd76d016b15424cbb6f255874
cases_sha256: 0db0a61cf1d147a242c2b25dc8af14c88ad2b5932e0f0186421b3bc5bff7ff05
owned: 616.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-616-python.base/NOTICE.md
---
tier: flash
PATHS: 616.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/616 kind=spec-impl

# tuple modulo (Python)

## The task

Write a function which takes two tuples of the same length and performs the element wise modulo.

## Interface

Implement these functions in `616.py` (Python 3.11 or newer, standard library only):

```python
def tuple_modulo(test_tup1: list[int], test_tup2: list[int]) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/616` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
