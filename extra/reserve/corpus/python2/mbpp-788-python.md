---
family: corpus
slot: mbpp-788-python
language: python2
corpus_language: python
revision: 1
base: 0a12fd4e9cdfca721ac6fa5d6ced765b56c130a2
base_files_sha256: 70192af37825cf955f06f02fba2c823a5f8721ba6fa4377cdd6fc2399201e743
cases_sha256: c88c89de5d57092a372f0c951e7d4fe048df97d5743ea42af3ce53f6218339f9
owned: 788.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-788-python.base/NOTICE.md
---
tier: flash
PATHS: 788.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/788 kind=spec-impl

# new tuple (Python)

## The task

Return a new list containing all original strings in their original order, followed by test_str as a single final element.

## Interface

Implement these functions in `788.py` (Python 3.11 or newer, standard library only):

```python
def new_tuple(test_list: list[str], test_str: str) -> list[str]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/788` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
