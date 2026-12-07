---
family: corpus
slot: humaneval-35-python
language: python2
corpus_language: python
revision: 1
base: 8c40ac079bda13d7c872d8e95f870b5e509b72ea
base_files_sha256: ed12d4f0a5f8ef1d4aa73038c1e3d5c5a96ea230d535d5025bfe63f68bb49565
cases_sha256: f11924ad2376a8d5d5735240654b3d5e421b69a69addf3a7e7d53ba59ccd3e20
owned: 35.py
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/python2/humaneval-35-python.base/NOTICE.md
---
tier: flash
PATHS: 35.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/35 kind=spec-impl

# max element (Python)

## The task

Return maximum element in the list.
>>> max_element([1, 2, 3])
3
>>> max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
123

## Interface

Implement these functions in `35.py` (Python 3.11 or newer, standard library only):

```python
def max_element(l: list[int]) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/35` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
