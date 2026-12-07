---
family: corpus
slot: mbpp-753-python
language: python2
corpus_language: python
revision: 1
base: d247bf152a300f741ed23e08693be1c033d50de9
base_files_sha256: cb1d1fe244e74abc0790b0b860c7afd6961c5b4d4887ddb4d3806d3881c2c2c2
cases_sha256: a1aa36d3cd3e87a9f8f2923c382c29c2d96a2723217a2c4b6c9c2307348b8390
owned: 753.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-753-python.base/NOTICE.md
---
tier: flash
PATHS: 753.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/753 kind=spec-impl

# min k (Python)

## The task

Stably sort the records in ascending order by the integer second field, then return the slice up to index k. Preserve the input order of records tied on the second field. The slice for k < 0 omits the last -k records.

## Interface

Implement these functions in `753.py` (Python 3.11 or newer, standard library only):

```python
def min_k(test_list: list[tuple[str, int]], k: int) -> list[tuple[str, int]]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/753` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
