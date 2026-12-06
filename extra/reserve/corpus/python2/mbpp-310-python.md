---
family: corpus
slot: mbpp-310-python
language: python2
corpus_language: python
revision: 1
base: 0a03dd8eade720ed1781319e1a75d3528c5bb973
base_files_sha256: dc5d2faf97e3f8cf920a8f74e79cd23899c65f39eff1ac66bf4ef0a5cb51a7b7
cases_sha256: ca1b2232c1fe2128af76c33396df4f84abb0ae1eb626b739270d2c8a9420f290
owned: 310.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-310-python.base/NOTICE.md
---
tier: flash
PATHS: 310.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/310 kind=spec-impl

# string to tuple (Python)

## The task

Return the individual Unicode characters of the input in their original order after discarding whitespace. Whitespace consists of Unicode White_Space and the separators U+001C through U+001F.

## Interface

Implement these functions in `310.py` (Python 3.11 or newer, standard library only):

```python
def string_to_tuple(str1: str) -> list[str]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/310` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
