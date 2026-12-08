---
family: corpus
slot: mbpp-259-python
language: python2
corpus_language: python
revision: 1
base: 8a902df283e6d873ac8daf78e666ad7ef7a69e5f
base_files_sha256: 5f2a1b5a739723bf22e082fb3173314549b5bcca820ae661c62e92d787be63f8
cases_sha256: c6a129ec7781c4c4c2574ff774d6ead10d1559729bdd18bc4c2021627b03447e
owned: 259.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-259-python.base/NOTICE.md
---
tier: flash
PATHS: 259.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/259 kind=spec-impl

# maximize elements (Python)

## The task

Given two equal-length lists of pairs of integers, return a list of pairs in the original position order. The first and second coordinates of each output pair are the maxima of the corresponding coordinates in the two inputs.

## Interface

Implement these functions in `259.py` (Python 3.11 or newer, standard library only):

```python
def maximize_elements(test_tup1: list[tuple[int, int]], test_tup2: list[tuple[int, int]]) -> list[tuple[int, int]]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/259` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
