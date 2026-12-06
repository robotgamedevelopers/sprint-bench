---
family: corpus
slot: ex-series-lua
language: lua2
corpus_language: lua
revision: 1
base: c824f3c3873dd8ff9f7ff2aec2e42c27e7a01305
base_files_sha256: 436497b722c7f175d8798554b5535cda325f8b4881b85a9d2027e4f671bca84f
cases_sha256: d6b2aacd4edc7ed18ff445611b1b915dae12b78ebabebbd78e46ebc830ff0c62
owned: series.lua
licence: MIT
notice: extra/flash/corpus/lua2/ex-series-lua.base/NOTICE.md
---
tier: flash
PATHS: series.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=exercism/series kind=spec-impl

# Series (Lua)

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

Return a module table in `series.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `slices(series: string, length: int) -> list<string>` Return all contiguous substrings of the given ASCII decimal digits in starting-index order, including repeated substrings. Signal a domain error if length is less than one or greater than the number of digits, including for an empty input string.

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.
For a specified domain error, return nil and a message string as the second result.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.lua) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/series` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
