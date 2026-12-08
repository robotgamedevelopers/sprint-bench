---
family: corpus
slot: humaneval-42-python
language: python2
corpus_language: python
revision: 1
base: 9ff55145f539f57401de2ce197fd34c9b7ae4ceb
base_files_sha256: 9f1684f926854f2580b1879cf365702f6b818f0746faf0a5e1ae4cfb5d61b1d0
cases_sha256: 3b7e6b0e111b2da489822d1433a2f1b13c9150c1c07e1ab387219d55d165ccd7
owned: 42.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-42-python.base/NOTICE.md
---
tier: flash
PATHS: 42.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/42 kind=spec-impl

# incr list (Python)

## The task

Return list with elements incremented by 1.
>>> incr_list([1, 2, 3])
[2, 3, 4]
>>> incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123])
[6, 4, 6, 3, 4, 4, 10, 1, 124]

## Interface

Implement these functions in `42.py` (Python 3.11 or newer, standard library only):

```python
def incr_list(l: list[int]) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/42` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
