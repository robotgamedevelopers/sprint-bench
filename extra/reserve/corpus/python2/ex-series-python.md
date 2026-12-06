---
family: corpus
slot: ex-series-python
language: python2
corpus_language: python
revision: 1
base: 68799c56e7b5cbdd7dd7ebedac668bbd1ee7972e
base_files_sha256: 6f30fca93f8ae8f3f5ad7b680088ed94842c0ee125fc16ebf1b94c4eb8449e47
cases_sha256: cb460e43ef673f40cc32aac9dfe3ae6721bc32404b55ca4d2db4dba4b3c831c9
owned: series.py
licence: MIT
notice: extra/reserve/corpus/python2/ex-series-python.base/NOTICE.md
---
tier: flash
PATHS: series.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=exercism/series kind=spec-impl

# Series (Python)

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

Implement these functions in `series.py` (Python 3.11 or newer, standard library only):

```python
def slices(series: str, length: int) -> list[str]:
    """Return all contiguous substrings of the given ASCII decimal digits in starting-index order, including repeated substrings. Signal a domain error if length is less than one or greater than the number of digits, including for an empty input string."""
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Where the description calls for an error, raise `ValueError` (the message is not checked). Raise nothing else.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/series` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
