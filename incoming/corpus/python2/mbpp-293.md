---
family: corpus
slot: mbpp-293
language: python2
corpus_language: python
revision: 1
base: 2d69dd7e676f925225f8c2be2a5aa4546ede5a22
base_files_sha256: 4575f157c11147d6343de3aad49e279b03f27fbbef6f551a2fa0aebbaa4997a9
cases_sha256: 7b5472aeb0dd2ecb495fbf44361d742b4568390cff4bb6eb0dc77a6f14a16215
owned: 293.py
licence: Apache-2.0 AND CC-BY-4.0
notice: incoming/corpus/python2/mbpp-293.base/NOTICE.md
---
tier: flash
PATHS: 293.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/293 kind=spec-impl

# otherside rightangle (Python)

## The task

Write a function to find the third side of a right angled triangle.

## Interface

Implement these functions in `293.py` (Python 3.11 or newer, standard library only):

```python
def otherside_rightangle(w: int, h: int) -> float:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/293` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
