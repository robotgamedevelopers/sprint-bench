---
family: corpus
slot: humaneval-73-python
language: python2
corpus_language: python
revision: 1
base: 6ba0aca61857b9242c7082cf420498c59800f0a0
base_files_sha256: 5a6a7230218d9eb245ed464bdae4d84ea843271ce85b9c52a1bbeaf1e748934c
cases_sha256: 8daede7e8deff1402d98ae6d7e9848d27ee4a0a96e06609e1d5b0ec0f2072540
owned: 73.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-73-python.base/NOTICE.md
---
tier: flash
PATHS: 73.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/73 kind=spec-impl

# smallest change (Python)

## The task

Given an array arr of integers, find the minimum number of elements that
need to be changed to make the array palindromic. A palindromic array is an array that
is read the same backwards and forwards. In one change, you can change one element to any other element.

For example:
smallest_change([1,2,3,5,4,7,9,6]) == 4
smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1
smallest_change([1, 2, 3, 2, 1]) == 0

## Interface

Implement these functions in `73.py` (Python 3.11 or newer, standard library only):

```python
def smallest_change(arr: list[int]) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/73` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
