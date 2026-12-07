---
family: corpus
slot: cf-1154f-js
language: js2
corpus_language: js
revision: 1
base: 53cb5e1963cafbbb2c4e2ebef38a3f07204e4398
base_files_sha256: 0e3963772e1134428e96e3cf25bd3c2415994801910eb74489d589991aac06ce
cases_sha256: d6529f35f2de2d141327e00d17982ce50c723bc3ca3a686df849a91d0d0e17ba
owned: solution.js
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/js2/cf-1154f-js.base/NOTICE.md
---
tier: heavy
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=codeforces/1154F kind=spec-impl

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
