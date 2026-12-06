---
family: corpus
slot: humaneval-108
language: python2
corpus_language: python
revision: 1
base: 3755b6b14844e2c947c95070b93f642df11cfcac
base_files_sha256: 331c1fe65d396dbb5c41dd90201a274da8adce63ba6534c253ad11ec332de22f
cases_sha256: 474a76450e67cb7b443969f5e70be3eb6b2644fb96fc97b56a2e4e19b69fa634
owned: 108.py
licence: Apache-2.0 AND MIT
notice: incoming/corpus/python2/humaneval-108.base/NOTICE.md
admission: b435c433811e649d98227e7547d513b17223df0a98b3736b0c27c94f19bf2881
---
tier: flash
PATHS: 108.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/108 kind=spec-impl

# count nums (Python)

## The task

Write a function count_nums which takes an array of integers and returns
the number of elements which has a sum of digits > 0.
If a number is negative, then its first signed digit will be negative:
e.g. -123 has signed digits -1, 2, and 3.
>>> count_nums([]) == 0
>>> count_nums([-1, 11, -11]) == 1
>>> count_nums([1, 1, 2]) == 3

## Interface

Implement these functions in `108.py` (Python 3.11 or newer, standard library only):

```python
def count_nums(arr: list[int]) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/108` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
