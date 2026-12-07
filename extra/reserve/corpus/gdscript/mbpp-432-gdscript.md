---
family: corpus
slot: mbpp-432-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: c7970a82e2873fbc9164543333dbcec74ace2feb
base_files_sha256: df126056c5cc1ab6534a3ea00687f8600bf5ab30f880611c918e6e42ecd6d1dd
cases_sha256: a8b59b165424b0a1aace53dba0120544da4c172a861a5a4574a37215270cb7f0
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/gdscript/mbpp-432-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/432 kind=spec-impl

# median trapezium (GDScript)

## The task

Write a function to find the median length of a trapezium.

The first two arguments are the bases and the last is the height. Return the length of the midsegment.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_median_trapezium(arg_base1: int, arg_base2: int, arg_height: int) -> float:
```

- `solve_median_trapezium` returns `float`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/432` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
