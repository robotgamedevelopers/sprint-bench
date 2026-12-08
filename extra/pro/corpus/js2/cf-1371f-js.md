---
family: corpus
slot: cf-1371f-js
language: js2
corpus_language: js
revision: 2
base: b465cb44ab91b06df7c57cdcbbf5cdd4da56e93c
base_files_sha256: 3112f3731836990b1e0edcf79e485ddbe264a75e45f9dfbc52398ab4a10d20ce
cases_sha256: 4072ade528e7118b30441a05750105e143b09059483df8a79bf46ef66f46c171
owned: solution.js
licence: AGPL-3.0-or-later
notice: extra/pro/corpus/js2/cf-1371f-js.base/NOTICE.md
---
tier: frontier
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=codeforces/1371F kind=spec-impl

# Raging Thunder (JavaScript)

## The task

A row has n belts, each pointing left (<) or right (>), with a hole between neighbors and at both ends. Process the given one-based inclusive intervals in order. First reverse the direction of every belt in that interval; the changed directions persist. Place one ball on each belt inside the interval only. A ball follows consecutive belts pointing in its direction, even outside the interval, and falls into the first hole where the next belt points back toward it or the row ends. Return, for each query, the greatest number of its balls falling into the same hole. Balls disappear between queries. The row has 1 to 500000 belts; there are 1 to 100000 valid queries. Repeated and overlapping intervals are allowed.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `peak_holes(initial: string, queries: list<tuple<int,int>>) -> list<int>`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

Both the public and held-out checks allow 120 seconds for the complete Node.js driver process, including startup and all function calls. A build is timed separately.

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Algorithmic source: Codeforces 1371F, https://codeforces.com/problemset/problem/1371/F (published problem rating 2800).
