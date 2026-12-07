---
family: corpus
slot: cf-1154f-python
language: python2
corpus_language: python
revision: 1
base: 346ac65a0b221510e8a8d572b057f12cc2da1d7b
base_files_sha256: bac6c93e00b7a8eeaabec60a609471ed7d79cefdde4176cdceb2a85f9d080915
cases_sha256: c9f02cdd244cff9dbbab7e67667126df90199c072451dd58579330113d5ede94
owned: 1154f.py
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/python2/cf-1154f-python.base/NOTICE.md
---
tier: heavy
PATHS: 1154f.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=codeforces/1154F kind=spec-impl

# Shovels Shop (Python)

## The task

Buy exactly count distinct items at minimum total cost. Every price is a positive integer. Partition the selected items into purchases. A purchase can pay full price or use one offer (size, free): when the purchase has exactly size items, its free cheapest items cost zero. Offers may be reused in different purchases. Duplicate offer sizes and equal prices are allowed. Return the minimum cost. There are at most 200000 items and 200000 offers. The count is between 1 and min(2000, number of items); every offer satisfies 1 ≤ free ≤ size ≤ number of items. Each price is at most 200000000. All totals fit a signed 64-bit integer.

## Interface

Implement these functions in `1154f.py` (Python 3.11 or newer, standard library only):

```python
def checkout(prices: list[int], offers: list[tuple[int, int]], count: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Algorithmic source: Codeforces 1154F, https://codeforces.com/problemset/problem/1154/F (published problem rating 2100).
