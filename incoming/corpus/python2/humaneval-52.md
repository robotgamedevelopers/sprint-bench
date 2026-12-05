---
family: corpus
slot: humaneval-52
language: python2
corpus_language: python
revision: 1
base: 94e4db2b0da405c361ca2474bf17495904498dee
base_files_sha256: 6cd22f81fa83b4d524074f0c9855b019528c63d54c456f7bd8e0f44f3b2edb0b
cases_sha256: ab6e219e5c75be81dce9e4195b528dc4ad4d8ff48d5bc07393fc372b6e397e44
owned: 52.py
licence: Apache-2.0 AND MIT
notice: incoming/corpus/python2/humaneval-52.base/NOTICE.md
admission: 16399fa84a194e5f764d723b4ec0a6fd18397381363622f90e7f2b8a4e6522f5
---
tier: flash
PATHS: 52.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/52 kind=spec-impl

# below threshold (Python)

## The task

Return True if all numbers in the list l are below threshold t.
>>> below_threshold([1, 2, 4, 10], 100)
True
>>> below_threshold([1, 20, 4, 10], 5)
False

## Interface

Implement these functions in `52.py` (Python 3.11 or newer, standard library only):

```python
def below_threshold(l: list[int], t: int) -> bool:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/52` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
