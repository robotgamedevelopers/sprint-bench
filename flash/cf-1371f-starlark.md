# Raging Thunder (Starlark)

## The task

A row has n belts, each pointing left (<) or right (>), with a hole between neighbors and at both ends. Process the given one-based inclusive intervals in order. First reverse the direction of every belt in that interval; the changed directions persist. Place one ball on each belt inside the interval only. A ball follows consecutive belts pointing in its direction, even outside the interval, and falls into the first hole where the next belt points back toward it or the row ends. Return, for each query, the greatest number of its balls falling into the same hole. Balls disappear between queries. The row has 1 to 500000 belts; there are 1 to 100000 valid queries. Repeated and overlapping intervals are allowed.

## Interface

Define these functions at the top level of `solution.star` (Starlark, as implemented by go.starlark.net; `while` loops, recursion and sets are enabled, `load` is not available):

- `peak_holes(initial: string, queries: list<tuple<int,int>>) -> list<int>`

Each call receives its arguments positionally and returns the result. Types: `int` is a Starlark int and a result must fit in signed 64 bits; `float` is a float (return a float such as `2.0` or `float(n)`, not an int); `string` is UTF-8 text, where `len` and indexing count bytes (use `.codepoints()` for characters); `list<T>` is a list; `tuple<...>` is a tuple of exactly that length; `set<T>` is a `set(...)`; `map<string,T>` is a dict with string keys; `optional<T>` is `None` or the value. A list, tuple, set or dict of the wrong kind is a wrong answer.

Top-level variables are frozen once the file has loaded: functions may read them but not change them. `print` writes to standard error and is not part of the result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate/go.mod, tests/gate/go.sum, tests/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Algorithmic source: Codeforces 1371F, https://codeforces.com/problemset/problem/1371/F (published problem rating 2800).

[Full card](../extra/flash/corpus/starlark/cf-1371f-starlark.md) · [Starter files](../extra/flash/corpus/starlark/cf-1371f-starlark.base/)
