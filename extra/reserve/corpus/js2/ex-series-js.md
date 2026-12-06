---
family: corpus
slot: ex-series-js
language: js2
corpus_language: js
revision: 1
base: 2acf23fbc6ea50ca09e3041343b0ebfe23b406d1
base_files_sha256: 2ac9680fcfaef60517b3905cfc42bf32d9bfdefcaec280ec33e1f8e82a5a3a40
cases_sha256: fe0bbff3684dd19df55a60a568ce56a1df1fa5b1fbf24e4023213f6da5e8bd11
owned: solution.js
licence: MIT
notice: extra/reserve/corpus/js2/ex-series-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=exercism/series kind=spec-impl

# Series (JavaScript)

## The task

### Instructions

Given a string of digits, output all the contiguous substrings of length `n` in that string in the order that they appear.

For example, the string "49142" has the following 3-digit series:

- "491"
- "914"
- "142"

And the following 4-digit series:

- "4914"
- "9142"

And if you ask for a 6-digit series from a 5-digit string, you deserve whatever you get.

Note that these series are only required to occupy _adjacent positions_ in the input;
the digits need not be _numerically consecutive_.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `slices(series: string, length: int) -> list<string>` — Return all contiguous substrings of the given ASCII decimal digits in starting-index order, including repeated substrings. Signal a domain error if length is less than one or greater than the number of digits, including for an empty input string.

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Throw RangeError for a specified error. Its message is ignored.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/series` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
