---
family: corpus
slot: mbpp-420-python
language: python2
corpus_language: python
revision: 1
base: 46da772730b685756708040b89900515b179e713
base_files_sha256: cc5fbe2ff7dece54f361808e4fa6cd9c8b77fd8531711d99a9ae3368a2b4d25b
cases_sha256: 5ea992f4b51c49ebeab63f77f5e03d98f8839dbd5832982cb286bbbd3a49d8cf
owned: 420.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-420-python.base/NOTICE.md
---
tier: flash
PATHS: 420.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/420 kind=spec-impl

# cube Sum (Python)

## The task

Write a python function to find the cube sum of first n even natural numbers.

## Interface

Implement these functions in `420.py` (Python 3.11 or newer, standard library only):

```python
def cube_sum(n: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/420` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
