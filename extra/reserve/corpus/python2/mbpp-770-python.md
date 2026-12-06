---
family: corpus
slot: mbpp-770-python
language: python2
corpus_language: python
revision: 1
base: b6f36db825ac3c6fa30f0b176910860feda7202f
base_files_sha256: 5ea470096f243f9fafb6eff8ab6dd8dc66974d08f6ae2c30271d1ef520b78b71
cases_sha256: 77627edf798c934342cb658bbbb6b69886f7726557a324130bbca68dcfa40e14
owned: 770.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-770-python.base/NOTICE.md
---
tier: flash
PATHS: 770.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/770 kind=spec-impl

# odd num sum (Python)

## The task

Write a python function to find the sum of fourth power of first n odd natural numbers.

## Interface

Implement these functions in `770.py` (Python 3.11 or newer, standard library only):

```python
def odd_num_sum(n: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/770` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
