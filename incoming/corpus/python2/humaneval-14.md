---
family: corpus
slot: humaneval-14
language: python2
corpus_language: python
revision: 1
base: 816bd13a561fac84758ab59f87da961655391b48
base_files_sha256: a8782ee126c0e9e3c0ef1fcab3a1aa42c78dcf77b7aad96737fa00001ee19fc4
cases_sha256: 100a84ac4c3ca5344c053c63fb593e5ce5ac0dd70f4c10e7ca3ab846ac0ccf33
owned: 14.py
licence: Apache-2.0 AND MIT
notice: incoming/corpus/python2/humaneval-14.base/NOTICE.md
admission: 9306bcd463a907807bdecf9698300e6c3503d45924fcbcfafb84e59c315089e6
---
tier: flash
PATHS: 14.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/14 kind=spec-impl

# all prefixes (Python)

## The task

Return list of all prefixes from shortest to longest of the input string
>>> all_prefixes('abc')
['a', 'ab', 'abc']

## Interface

Implement these functions in `14.py` (Python 3.11 or newer, standard library only):

```python
def all_prefixes(string: str) -> list[str]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/14` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
