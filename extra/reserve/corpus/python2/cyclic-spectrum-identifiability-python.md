---
family: corpus
slot: cyclic-spectrum-identifiability-python
language: python2
corpus_language: python
revision: 1
base: 6ef8fa7bbe6e2c08bc45c97a7ee0f16df096203b
base_files_sha256: c374b0d4ead10f2615f0898da61f5612aa0b49a2e113f1142a7c99ebb01c8601
cases_sha256: 4d2aa451db83b09655c147dde4b20f7d0b5a4b5a911e092ca4f87a52639e3a2c
owned: cyclic_spectrum_identifiability.py
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/python2/cyclic-spectrum-identifiability-python.base/NOTICE.md
---
tier: beyond
PATHS: cyclic_spectrum_identifiability.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (Python)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement these functions in `cyclic_spectrum_identifiability.py` (Python 3.11 or newer, standard library only):

```python
def cyclic_fibers(k: int, counts: list[int]) -> str:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Original evaluation-only task, authored by Stella for the Sprint Bench contributors, 2026-12-06. Original wording, examples, oracle and references.
