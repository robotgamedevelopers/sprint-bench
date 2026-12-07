---
family: corpus
slot: cf-1371f-python
language: python2
corpus_language: python
revision: 1
base: 0ed94e8f01bb56bdce04db9c3f14db1731e70010
base_files_sha256: 8edb0a6cd9cd67e813c57534db97926220d3d345d9e47e99a34c1e2dd5a5914c
cases_sha256: a61633aec68bca0eb341f8bc699b761b49d04fada4fbdfc610da2a6bfc5709c4
owned: 1371f.py
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/python2/cf-1371f-python.base/NOTICE.md
---
tier: frontier
PATHS: 1371f.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=codeforces/1371F kind=spec-impl

# Raging Thunder (Python)

## The task

A row has n belts, each pointing left (<) or right (>), with a hole between neighbors and at both ends. Process the given one-based inclusive intervals in order. First reverse the direction of every belt in that interval; the changed directions persist. Place one ball on each belt inside the interval only. A ball follows consecutive belts pointing in its direction, even outside the interval, and falls into the first hole where the next belt points back toward it or the row ends. Return, for each query, the greatest number of its balls falling into the same hole. Balls disappear between queries. The row has 1 to 500000 belts; there are 1 to 100000 valid queries. Repeated and overlapping intervals are allowed.

## Interface

Implement these functions in `1371f.py` (Python 3.11 or newer, standard library only):

```python
def peak_holes(initial: str, queries: list[tuple[int, int]]) -> list[int]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Algorithmic source: Codeforces 1371F, https://codeforces.com/problemset/problem/1371/F (published problem rating 2800).
