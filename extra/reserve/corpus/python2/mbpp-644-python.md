---
family: corpus
slot: mbpp-644-python
language: python2
corpus_language: python
revision: 1
base: 55c1d3efc74862520f9d23ae4a524aac610db2d7
base_files_sha256: ce2807c635b4a65cd763669facc2d874d7d653b713fd55c50035779b77491ab1
cases_sha256: 4469d49cd105e2ec7c0e570d647e2d1ddb41b234d77dbff7d29845d08df3ca8c
owned: 644.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-644-python.base/NOTICE.md
---
tier: flash
PATHS: 644.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/644 kind=spec-impl

# reverse Array Upto K (Python)

## The task

Write a python function to reverse an array upto a given position.

## Interface

Implement these functions in `644.py` (Python 3.11 or newer, standard library only):

```python
def reverse_array_upto_k(input: list[int], k: int) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/644` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
