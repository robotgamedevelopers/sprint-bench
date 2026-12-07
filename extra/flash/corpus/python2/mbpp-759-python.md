---
family: corpus
slot: mbpp-759-python
language: python2
corpus_language: python
revision: 1
base: 0d17e35d09efa0cbe1edc9200eb7733a41fff20d
base_files_sha256: c9206313a05735956c19ca65553bad5315fc74f387d3aa95fc0aecf00f3cd138
cases_sha256: 4faf038e01cd15cf256b6df206c16573a1dc7508560f241e463195b9e47300d4
owned: 759.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-759-python.base/NOTICE.md
---
tier: flash
PATHS: 759.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/759 kind=spec-impl

# is decimal (Python)

## The task

Return True if the complete string consists of one or more ASCII digits, optionally followed by a decimal point and one or two ASCII digits. Leading zeros are allowed. Signs, whitespace, exponents, trailing decimal points and more than two fractional digits are invalid.

## Interface

Implement these functions in `759.py` (Python 3.11 or newer, standard library only):

```python
def is_decimal(num: str) -> bool:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/759` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
