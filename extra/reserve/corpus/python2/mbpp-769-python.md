---
family: corpus
slot: mbpp-769-python
language: python2
corpus_language: python
revision: 1
base: 50471a79c0d8c6a92fc52733c240d6b90c4c5700
base_files_sha256: 13629e3b6f6a823fbe7b343425aaf6ab4769f8938bb0b123c784aa60e1d78109
cases_sha256: e82236bf346c4036574d74da2cd4702612fe327294c74af01ac19ee66adac4f8
owned: 769.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-769-python.base/NOTICE.md
---
tier: flash
PATHS: 769.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/769 kind=spec-impl

# Diff (Python)

## The task

Return the symmetric difference: the distinct integers present in exactly one of the two lists. The result is compared without regard to order.

## Interface

Implement these functions in `769.py` (Python 3.11 or newer, standard library only):

```python
def diff(li1: list[int], li2: list[int]) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/769` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
