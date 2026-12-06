---
family: corpus
slot: mbpp-139
language: python2
corpus_language: python
revision: 1
base: 28762421c9b15ce333d1403aee9b244c05253f7e
base_files_sha256: 37de56b79b850df05772c9e7f9d3800e55f027f6decec587f7e06b5bee6a9e98
cases_sha256: e476937ce6ec5eae18eb2a35fa18b9f6937cfde8083334cf54b8acc7da964948
owned: 139.py
licence: Apache-2.0 AND CC-BY-4.0
notice: incoming/corpus/python2/mbpp-139.base/NOTICE.md
admission: 9770bde2c57569ace899828001eeaef17cb5d2f7fbedd691a63e80789d8abb95
---
tier: flash
PATHS: 139.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/139 kind=spec-impl

# circle circumference (Python)

## The task

Write a function to find the circumference of a circle.

## Interface

Implement these functions in `139.py` (Python 3.11 or newer, standard library only):

```python
def circle_circumference(r: int) -> float:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/139` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
