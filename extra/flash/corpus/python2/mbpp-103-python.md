---
family: corpus
slot: mbpp-103-python
language: python2
corpus_language: python
revision: 1
base: fc707afae985fefcc648eb4c3f27b58c3cc4a792
base_files_sha256: 99a26fe9cda8f2971c8a5d972907c58ab1bb158483bc721bffcd3df3d35896af
cases_sha256: 258a461f06027237bfc29dce071ed899c253dcacde546dbc5a6c51634772dc24
owned: 103.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/python2/mbpp-103-python.base/NOTICE.md
---
tier: flash
PATHS: 103.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/103 kind=spec-impl

# eulerian num (Python)

## The task

Return the Eulerian number A(n,m) for nonnegative integers. Use A(0,m)=0 for all m, including m=0. For positive n, return 1 if m=0 and 0 if m>=n. For 0<m<n, count permutations of n distinct values with exactly m ascents.

## Interface

Implement these functions in `103.py` (Python 3.11 or newer, standard library only):

```python
def eulerian_num(n: int, m: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/103` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
