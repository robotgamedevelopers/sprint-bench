---
family: corpus
slot: cf-1154f-starlark
language: starlark
corpus_language: starlark
revision: 1
base: a444d44af45f2daccabd999b3c9ef424d34b21c0
base_files_sha256: a78c1173acaf894909a505cfe7bef175c54ea3ca377f02362b6059be6121dc7f
cases_sha256: 58890ab829e56a14a165546db8c924774a2ac7c8669fde5b866b3fd16c2096ce
owned: solution.star
licence: AGPL-3.0-or-later
notice: extra/flash/corpus/starlark/cf-1154f-starlark.base/NOTICE.md
---
tier: heavy
PATHS: solution.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codeforces/1154F kind=spec-impl

# Shovels Shop (Starlark)

## The task

Buy exactly count distinct items at minimum total cost. Every price is a positive integer. Partition the selected items into purchases. A purchase can pay full price or use one offer (size, free): when the purchase has exactly size items, its free cheapest items cost zero. Offers may be reused in different purchases. Duplicate offer sizes and equal prices are allowed. Return the minimum cost. There are at most 200000 items and 200000 offers. The count is between 1 and min(2000, number of items); every offer satisfies 1 ≤ free ≤ size ≤ number of items. Each price is at most 200000000. All totals fit a signed 64-bit integer.

## Interface

Define these functions at the top level of `solution.star` (Starlark, as implemented by go.starlark.net; `while` loops, recursion and sets are enabled, `load` is not available):

- `checkout(prices: list<int>, offers: list<tuple<int,int>>, count: int) -> int`

Each call receives its arguments positionally and returns the result. Types: `int` is a Starlark int and a result must fit in signed 64 bits; `float` is a float (return a float such as `2.0` or `float(n)`, not an int); `string` is UTF-8 text, where `len` and indexing count bytes (use `.codepoints()` for characters); `list<T>` is a list; `tuple<...>` is a tuple of exactly that length; `set<T>` is a `set(...)`; `map<string,T>` is a dict with string keys; `optional<T>` is `None` or the value. A list, tuple, set or dict of the wrong kind is a wrong answer.

Top-level variables are frozen once the file has loaded: functions may read them but not change them. `print` writes to standard error and is not part of the result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate/go.mod, tests/gate/go.sum, tests/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Algorithmic source: Codeforces 1154F, https://codeforces.com/problemset/problem/1154/F (published problem rating 2100).
