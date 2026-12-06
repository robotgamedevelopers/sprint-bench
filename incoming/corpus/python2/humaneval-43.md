---
family: corpus
slot: humaneval-43
language: python2
corpus_language: python
revision: 1
base: 69c959c748ec62f989ef59c764756126b9bda6a1
base_files_sha256: 1d82a35c75845355ea63dca1c8515f06f508a818cbf65ba171190261beda7d42
cases_sha256: 47e0e5d31553b7ef262b045b60e6e997b7a50aab39d6f7ab1a340ad3f88186b0
owned: 43.py
licence: Apache-2.0 AND MIT
notice: incoming/corpus/python2/humaneval-43.base/NOTICE.md
admission: d47cf46343c8c7a8caaa65923b0b66c4d2581ebb6f2fbc884e151ebc5532dd99
---
tier: flash
PATHS: 43.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/43 kind=spec-impl

# pairs sum to zero (Python)

## The task

pairs_sum_to_zero takes a list of integers as an input.
it returns True if there are two distinct elements in the list that
sum to zero, and False otherwise.
>>> pairs_sum_to_zero([1, 3, 5, 0])
False
>>> pairs_sum_to_zero([1, 3, -2, 1])
False
>>> pairs_sum_to_zero([1, 2, 3, 7])
False
>>> pairs_sum_to_zero([2, 4, -5, 3, 5, 7])
True
>>> pairs_sum_to_zero([1])
False

## Interface

Implement these functions in `43.py` (Python 3.11 or newer, standard library only):

```python
def pairs_sum_to_zero(l: list[int]) -> bool:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/43` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
