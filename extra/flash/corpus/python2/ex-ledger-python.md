---
family: corpus
slot: ex-ledger-python
language: python2
corpus_language: python
revision: 1
base: 3b3cc33b46a623c3a21890954f635cb35a8cc26c
base_files_sha256: 59335d6ae59552d4636b9fa1cb56c7d59df98ad1a18c2d83ee4a4d6a5f7a2b62
cases_sha256: f9691955b80fcf8eb355727b579f64dcfcb8372c4dde09290b77d737fb805e57
owned: ledger.py
licence: MIT
notice: extra/flash/corpus/python2/ex-ledger-python.base/NOTICE.md
---
tier: flash
PATHS: ledger.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=exercism/ledger kind=spec-impl

# Ledger (Python)

## The task

Implement the ledger formatter described below. Return a list containing the header and one formatted string per entry. Apply the specified currency, locale, ordering, alignment and truncation rules.

## Interface

Implement these functions in `ledger.py` (Python 3.11 or newer, standard library only):

```python
def format_entries(currency: str, locale: str, dates: list[str], descriptions: list[str], changes: list[int]) -> list[str]:
    """the ledger table, one string per line. Entry i has date dates[i] (YYYY-MM-DD), description descriptions[i] (ASCII) and change changes[i] in cents; currency is "USD" (symbol $) or "EUR" (symbol €, the euro sign U+20AC, one character, three bytes in UTF-8), locale is "en_US" or "nl_NL". Line 1 is the header and then one line per entry, entries sorted by date, then description, then change (ascending; strings compared by their bytes). Every line is D + " | " + S + " | " + C where D is the date left-justified to 10 characters, S the description left-justified to 25 (a description longer than 25 characters becomes its first 22 characters followed by "...") and C the change right-justified to 13 characters; widths count characters, not bytes. The header uses "Date", "Description", "Change" (en_US) or "Datum", "Omschrijving", "Verandering" (nl_NL), each left-justified to its width (Change too). en_US: date MM/DD/YYYY; change is the symbol then the amount with comma thousands separators and a dot before 2 decimals, followed by one space ("$1,234.56 "), or for a negative change wrapped in parentheses with no trailing space ("($1,234.56)"). nl_NL: date DD-MM-YYYY; change is the symbol, a space, a minus sign when negative, the amount with dot thousands separators and a comma before 2 decimals, then one space ("€ -1.234,56 "). Zero is not negative"""
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/ledger` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
