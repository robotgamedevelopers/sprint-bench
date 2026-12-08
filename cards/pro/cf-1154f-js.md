# Shovels Shop (JavaScript)

## The task

Buy exactly count distinct items at minimum total cost. Every price is a positive integer. Partition the selected items into purchases. A purchase can pay full price or use one offer (size, free): when the purchase has exactly size items, its free cheapest items cost zero. Offers may be reused in different purchases. Duplicate offer sizes and equal prices are allowed. Return the minimum cost. There are at most 200000 items and 200000 offers. The count is between 1 and min(2000, number of items); every offer satisfies 1 ≤ free ≤ size ≤ number of items. Each price is at most 200000000. All totals fit a signed 64-bit integer.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `checkout(prices: list<int>, offers: list<tuple<int,int>>, count: int) -> int`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Algorithmic source: Codeforces 1154F, https://codeforces.com/problemset/problem/1154/F (published problem rating 2100).

[Full card](../../extra/pro/corpus/js2/cf-1154f-js.md) · [Starter files](../../extra/pro/corpus/js2/cf-1154f-js.base/)
