---
family: corpus
slot: humaneval-26
language: python2
corpus_language: python
revision: 1
base: 23bf3d244b525b83017857365e56cce4abc683cd
base_files_sha256: a1517510c60802fd137c99a624cd9cbc5a128d4530ec0a6164b259bd3342ebea
cases_sha256: 73d13f9ab1f93631c2f3b2ae08e9bfba03a1545c692b08329286f8cf4a508c57
owned: 26.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-26.base/NOTICE.md
---
tier: flash
PATHS: 26.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/26 kind=spec-impl

# remove duplicates (Python)

## The task

From a list of integers, remove all elements that occur more than once.
Keep order of elements left the same as in the input.
>>> remove_duplicates([1, 2, 3, 2, 4])
[1, 3, 4]

## Interface

Implement these functions in `26.py` (Python 3.11 or newer, standard library only):

```python
def remove_duplicates(numbers: list[int]) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/26` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
