---
family: corpus
slot: ex-majority-element-python
language: python2
corpus_language: python
revision: 1
base: 81c833781f4da592e5b9d9b8956b3d54aa50c347
base_files_sha256: 9c64213dda3531aaf2f6e28c4b4c1df9b9d92a4e0f664a0aa753f156c56dfa8d
cases_sha256: c31c2cb838c3b1e17aec84780dadb43edb6c2f1c4fb8590e335ae3653cf9b982
owned: majority_element.py
licence: MIT
notice: extra/reserve/corpus/python2/ex-majority-element-python.base/NOTICE.md
---
tier: flash
PATHS: majority_element.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=exercism/majority-element kind=spec-impl

# Majority Element (Python)

## The task

### Majority Element

You've been tasked with identifying if there's a color of candy in a bag that represents the
majority share of the bag. The majority element is one which takes up over half of the space in a
collection. Given a list of elements representing the colors, return the color found as the
majority, otherwise indicate that no majority has been found.

Write `majority_finder(colors)`. `colors` is a list of color names, each one of `"Red"`,
`"Orange"`, `"Yellow"`, `"Green"`, `"Blue"` and `"Purple"`. Return the color that occurs more than
`len(colors) / 2` times, or the empty string `""` when no color does.

For a simple list, `["Red", "Red", "Blue", "Red", "Green"]`, the returned value should be `"Red"`
because Red occurs 3 times out of a list of 5. But for a list `["Red", "Red", "Blue", "Green"]`,
there is no majority despite Red being the most common element, because 2/4 is not greater than
half of the elements.

Bonus: can your implementation stay fast (linear time, constant extra space) when the list is long?

## Interface

Implement these functions in `majority_element.py` (Python 3.11 or newer, standard library only):

```python
def majority_finder(colors: list[str]) -> str:
    """the color occurring more than half the time, or "" when there is none"""
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/unison `exercises/practice/majority-element` at `5a9fe660f0ee` (MIT, Copyright (c) 2021 Exercism (MIT)); see `NOTICE.md`.
