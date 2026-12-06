---
family: corpus
slot: mbpp-477-python
language: python2
corpus_language: python
revision: 1
base: eb6d0a69a54c62e4260ae43eb00e0ba1e9e24ee2
base_files_sha256: e65249e3895ecfe413f4b67843cd9d1cfdb7963f0784959696c9892a7ee45479
cases_sha256: a796e4e73ab026854ce71e06d9e2172d830644a213da53f8824b3bddbbd13c68
owned: 477.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-477-python.base/NOTICE.md
---
tier: flash
PATHS: 477.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/477 kind=spec-impl

# is lower (Python)

## The task

Write a python function to convert the given string to lower case.

## Interface

Implement these functions in `477.py` (Python 3.11 or newer, standard library only):

```python
def is_lower(string: str) -> str:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/477` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
