---
family: corpus
slot: humaneval-89-python
language: python2
corpus_language: python
revision: 1
base: 44b5aed1fdaa3dbc58bc70fdc4e40d7277305783
base_files_sha256: 834fcc5129303401a7c073e6554027cb8380270022d6f27f2cd6509795f57252
cases_sha256: d9cee74939182857c451a0399db11ec810368340484fa573e51515aed5410f1e
owned: 89.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-89-python.base/NOTICE.md
---
tier: flash
PATHS: 89.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/89 kind=spec-impl

# encrypt (Python)

## The task

Create a function encrypt that takes a string as an argument and
returns a string encrypted with the alphabet being rotated. 
The alphabet should be rotated in a manner such that the letters 
shift down by two multiplied to two places.
For example:
encrypt('hi') returns 'lm'
encrypt('asdfghjkl') returns 'ewhjklnop'
encrypt('gf') returns 'kj'
encrypt('et') returns 'ix'

## Interface

Implement these functions in `89.py` (Python 3.11 or newer, standard library only):

```python
def encrypt(s: str) -> str:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/89` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
