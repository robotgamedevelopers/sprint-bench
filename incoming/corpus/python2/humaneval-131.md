---
family: corpus
slot: humaneval-131
language: python2
corpus_language: python
revision: 1
base: 7c283b1a4a724fe5ab78a544ec3878df656d5201
base_files_sha256: 7c901e3b85e3ffd78bbb44a70a662c43eee1d16db644a341945b752c2e2a0539
cases_sha256: 23104ee9065494271aba0d0e21cf1bb95fc2830059a9e306cb16b68b1fe25007
owned: 131.py
licence: Apache-2.0 AND MIT
notice: incoming/corpus/python2/humaneval-131.base/NOTICE.md
admission: 4147620a0a40f495a5281703fe84208e136723ea89d86ca411377f93d569d682
---
tier: flash
PATHS: 131.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/131 kind=spec-impl

# digits (Python)

## The task

Given a positive integer n, return the product of the odd digits.
Return 0 if all digits are even.
For example:
digits(1)  == 1
digits(4)  == 0
digits(235) == 15

## Interface

Implement these functions in `131.py` (Python 3.11 or newer, standard library only):

```python
def digits(n: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/131` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
