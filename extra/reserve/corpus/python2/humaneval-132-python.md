---
family: corpus
slot: humaneval-132-python
language: python2
corpus_language: python
revision: 1
base: ceb1be8dffa64bb0743632e2de529122cace7e4a
base_files_sha256: 4aed250f8d7ceca1ab394deddc4fa6091ad863943d7923b5a6c99a48aed60316
cases_sha256: 494a6c2aa617e9cfd5569e8ce8cb2c87b41ef0134b05132b4cb1599650ab0a05
owned: 132.py
licence: Apache-2.0 AND MIT
notice: extra/reserve/corpus/python2/humaneval-132-python.base/NOTICE.md
---
tier: flash
PATHS: 132.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/132 kind=spec-impl

# is nested (Python)

## The task

Create a function that takes a string as input which contains only square brackets.
The function should return True if and only if there is a valid subsequence of brackets 
where at least one bracket in the subsequence is nested. Equivalently, four distinct positions in increasing order must spell [ [ ] ]. A subsequence may skip characters.

is_nested('[[]]') ➞ True
is_nested('[]]]]]]][[[[[]') ➞ False
is_nested('[][]') ➞ False
is_nested('[]') ➞ False
is_nested('[[][]]') ➞ True
is_nested('[[]][[') ➞ True

## Interface

Implement these functions in `132.py` (Python 3.11 or newer, standard library only):

```python
def is_nested(string: str) -> bool:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/132` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
