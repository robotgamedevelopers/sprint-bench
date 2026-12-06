---
family: corpus
slot: ex-ledger-go
language: go2
corpus_language: go
revision: 1
base: 491ec861dbf50f24a272f51418e3d045c3cbc787
base_files_sha256: 4f9a306cc761f8200182df32ea87284d4adf8c797c2741f505be5d8bb068c9ba
cases_sha256: 5272b5674f322bddb776e4384fe9bc404c64fee7f3db82ace287adc75bb4c940
owned: ledger.go
licence: MIT
notice: extra/flash/corpus/go2/ex-ledger-go.base/NOTICE.md
---
tier: flash
PATHS: ledger.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/ledger kind=spec-impl

# Ledger (Go)

## The task

### Instructions

Refactor a ledger printer.

The ledger exercise is a refactoring exercise.
There is code that prints a nicely formatted ledger, given a locale (American or Dutch) and a currency (US dollar or euro).
The code however is rather badly written, though (somewhat surprisingly) it consistently passes the test suite.

Rewrite this code.
Remember that in refactoring the trick is to make small steps that keep the tests passing.
That way you can always quickly go back to a working version.
Version control tools like git can help here as well.

Please keep a log of what changes you've made and make a comment on the exercise containing that log, this will help reviewers.

## Interface

Implement these functions in `ledger.go`, package `ledger` (Go 1.26 or newer, standard library only):

```go
// FormatEntries: the ledger table, one string per line. Entry i has date dates[i] (YYYY-MM-DD), description descriptions[i] (ASCII) and change changes[i] in cents; currency is "USD" (symbol $) or "EUR" (symbol €, the euro sign U+20AC, one character, three bytes in UTF-8), locale is "en_US" or "nl_NL". Line 1 is the header and then one line per entry, entries sorted by date, then description, then change (ascending; strings compared by their bytes). Every line is D + " | " + S + " | " + C where D is the date left-justified to 10 characters, S the description left-justified to 25 (a description longer than 25 characters becomes its first 22 characters followed by "...") and C the change right-justified to 13 characters; widths count characters, not bytes. The header uses "Date", "Description", "Change" (en_US) or "Datum", "Omschrijving", "Verandering" (nl_NL), each left-justified to its width (Change too). en_US: date MM/DD/YYYY; change is the symbol then the amount with comma thousands separators and a dot before 2 decimals, followed by one space ("$1,234.56 "), or for a negative change wrapped in parentheses with no trailing space ("($1,234.56)"). nl_NL: date DD-MM-YYYY; change is the symbol, a space, a minus sign when negative, the amount with dot thousands separators and a comma before 2 decimals, then one space ("€ -1.234,56 "). Zero is not negative
func FormatEntries(currency string, locale string, dates []string, descriptions []string, changes []int) []string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/ledger` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
