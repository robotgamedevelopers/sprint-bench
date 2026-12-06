---
family: corpus
slot: mbpp-623-python
language: python2
corpus_language: python
revision: 1
base: 27df9b724ab7abd0a533cf9e9aac247c8a6120d8
base_files_sha256: ce32ae0dcced7eb87a78d5829ec3950c7e5a57cd5a9180be9350c088b457ef89
cases_sha256: 52ef04022783301ebd1708acb4f84a971f30fe7c8854f70af7a59d8679a89c3f
owned: 623.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-623-python.base/NOTICE.md
---
tier: flash
PATHS: 623.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/623 kind=spec-impl

# nth nums (Python)

## The task

Write a function to compute the n-th power of each number in a list.

## Interface

Implement these functions in `623.py` (Python 3.11 or newer, standard library only):

```python
def nth_nums(nums: list[int], n: int) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/623` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
