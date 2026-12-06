---
family: corpus
slot: humaneval-126
language: python2
corpus_language: python
revision: 1
base: e4e65258de734592ac78baf9549387839137fc62
base_files_sha256: 46d8af425ec974607262a253bd73aba26fa07fdceb6e06011ed1de28dcd50ac2
cases_sha256: 4742a6795b42096ed61d10231f8e3e0451ae592b2002c5ebef30c52e0d5d276e
owned: 126.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-126.base/NOTICE.md
admission: ca2bd4ae73f802f84626814aa86b3cb02917fb1489a86bf98b0637288636a028
---
tier: flash
PATHS: 126.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/126 kind=spec-impl

# is sorted (Python)

## The task

Given a list of numbers, return whether or not they are sorted
in ascending order. If list has more than 1 duplicate of the same
number, return False. Assume no negative numbers and only integers.

Examples
is_sorted([5]) ➞ True
is_sorted([1, 2, 3, 4, 5]) ➞ True
is_sorted([1, 3, 2, 4, 5]) ➞ False
is_sorted([1, 2, 3, 4, 5, 6]) ➞ True
is_sorted([1, 2, 3, 4, 5, 6, 7]) ➞ True
is_sorted([1, 3, 2, 4, 5, 6, 7]) ➞ False
is_sorted([1, 2, 2, 3, 3, 4]) ➞ True
is_sorted([1, 2, 2, 2, 3, 4]) ➞ False

## Interface

Implement these functions in `126.py` (Python 3.11 or newer, standard library only):

```python
def is_sorted(lst: list[int]) -> bool:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/126` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
