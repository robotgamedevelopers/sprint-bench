---
family: corpus
slot: humaneval-155
language: python2
corpus_language: python
revision: 1
base: b250d8e1801636b7f0fa131baea709f0b4879dd8
base_files_sha256: ec4bcd19ff209787a36aa145d6983eded68fb6b93b51398c5350f906582f396d
cases_sha256: bdd932fcda65cc1cff782c46a97b9fd83092520e152405f31813c8187932904d
owned: 155.py
licence: Apache-2.0 AND MIT
notice: incoming/corpus/python2/humaneval-155.base/NOTICE.md
admission: eb1f9b2948953bc1bf5f1668ff1bff171c7375af447ed94ae5845844d9d3d9b0
---
tier: flash
PATHS: 155.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/155 kind=spec-impl

# even odd count (Python)

## The task

Given an integer. return a tuple that has the number of even and odd digits respectively.

Example:
   even_odd_count(-12) ==> (1, 1)
   even_odd_count(123) ==> (1, 2)

## Interface

Implement these functions in `155.py` (Python 3.11 or newer, standard library only):

```python
def even_odd_count(num: int) -> tuple[int, int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/155` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
