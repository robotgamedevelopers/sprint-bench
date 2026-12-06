---
family: corpus
slot: ex-flower-field-python
language: python2
corpus_language: python
revision: 1
base: b10f580eafa2c17572f32708c8f8c67d54399def
base_files_sha256: 0d0677610712ef9b22070f690f7f7c22029793fe0f68f2595deb8dbecfdd3479
cases_sha256: 5aeecf269592db3b16af282be7ea069e74f5d53a72ca532275c37daf3400b70f
owned: flower_field.py
licence: MIT
notice: extra/flash/corpus/python2/ex-flower-field-python.base/NOTICE.md
---
tier: flash
PATHS: flower_field.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=exercism/flower-field kind=spec-impl

# Flower Field (Python)

## The task

### Introduction

[Flower Field][history] is a compassionate reimagining of the popular game Minesweeper.
The object of the game is to find all the flowers in the garden using numeric hints that indicate how many flowers are directly adjacent (horizontally, vertically, diagonally) to a square.
"Flower Field" shipped in regional versions of Microsoft Windows in Italy, Germany, South Korea, Japan and Taiwan.

[history]: https://web.archive.org/web/20020409051321fw_/http://rcm.usr.dsi.unimi.it/rcmweb/fnm/

### Instructions

Your task is to add flower counts to empty squares in a completed Flower Field garden.
The garden itself is a rectangle board composed of squares that are either empty (`' '`) or a flower (`'*'`).

For each empty square, count the number of flowers adjacent to it (horizontally, vertically, diagonally).
If the empty square has no adjacent flowers, leave it empty.
Otherwise replace it with the count of adjacent flowers.

For example, you may receive a 5 x 4 board like this (empty spaces are represented here with the '·' character for display on screen):

```text
·*·*·
··*··
··*··
·····
```

Which your code should transform into this:

```text
1*3*1
13*31
·2*2·
·111·
```

## Interface

Implement these functions in `flower_field.py` (Python 3.11 or newer, standard library only):

```python
def annotate(garden: list[str]) -> list[str]:
    """garden is rows of equal length of ' ' (empty) and '*' (flower); return it with each empty square that touches (horizontally, vertically or diagonally) at least one flower replaced by that count as a digit 1..8; flowers and squares touching no flower are unchanged"""
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/flower-field` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
