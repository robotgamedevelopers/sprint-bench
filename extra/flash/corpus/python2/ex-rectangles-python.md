---
family: corpus
slot: ex-rectangles-python
language: python2
corpus_language: python
revision: 1
base: c8baef364846775f977c8dcc48d4d8e9bc10fb8d
base_files_sha256: 503035273cec8994b68e80b5feee1f1e45fbf23c349f6d94f298ab369a24fc3d
cases_sha256: f38a680a6c73005ee6dbc603d550dca13f04c6b75072ad9bf688c34b27620384
owned: rectangles.py
licence: MIT
notice: extra/flash/corpus/python2/ex-rectangles-python.base/NOTICE.md
---
tier: flash
PATHS: rectangles.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=exercism/rectangles kind=spec-impl

# Rectangles (Python)

## The task

### Instructions

Count the rectangles in an ASCII diagram like the one below.

```text
   +--+
  ++  |
+-++--+
|  |  |
+--+--+
```

The above diagram contains these 6 rectangles:

```text


+-----+
|     |
+-----+
```

```text
   +--+
   |  |
   |  |
   |  |
   +--+
```

```text
   +--+
   |  |
   +--+


```

```text


   +--+
   |  |
   +--+
```

```text


+--+
|  |
+--+
```

```text

  ++
  ++


```

You may assume that the input is always a proper rectangle (i.e. the length of every line equals the length of the first line).

## Interface

Implement these functions in `rectangles.py` (Python 3.11 or newer, standard library only):

```python
def rectangles(strings: list[str]) -> int:
    """the number of rectangles in the diagram (rows of equal length, of ' ', '+', '-' and '|'): a rectangle has a '+' at each of its four corners, its top and bottom sides consist only of '+' and '-', and its left and right sides only of '+' and '|'. Height or width 1 counts"""
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/rectangles` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
