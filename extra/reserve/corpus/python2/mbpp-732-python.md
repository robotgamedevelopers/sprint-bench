---
family: corpus
slot: mbpp-732-python
language: python2
corpus_language: python
revision: 1
base: aea2a9330be4aa66f7b49d58ef54221e915aad70
base_files_sha256: 0682fb2bf99942188254410fb061b696f84ccd3d345762646e4e85c246d2a4a7
cases_sha256: 25d8edc7f1beac0d4faa7916d3f226be411dd66e7ed5f8c48a8433172bacd7f7
owned: 732.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-732-python.base/NOTICE.md
---
tier: flash
PATHS: 732.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/732 kind=spec-impl

# replace specialchar (Python)

## The task

Write a function to replace all occurrences of spaces, commas, or dots with a colon.

## Interface

Implement these functions in `732.py` (Python 3.11 or newer, standard library only):

```python
def replace_specialchar(text: str) -> str:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/732` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
