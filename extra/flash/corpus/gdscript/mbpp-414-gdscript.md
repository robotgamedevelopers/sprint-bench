---
family: corpus
slot: mbpp-414-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: aeed48d0cc58e3f04b712e70d9197cd2c1506947
base_files_sha256: eeb3930648f7b496a3f8712a0adda4432d87e9d5967887438c6235f8a11ca016
cases_sha256: 2cc3a213a072f7f4285f0e399bc847269e55ef48f2d54256e3679a394f9ab04c
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/gdscript/mbpp-414-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/414 kind=spec-impl

# overlapping (GDScript)

## The task

Write a function to check whether any value in a sequence exists in a sequence or not.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_overlapping(arg_list1: Array, arg_list2: Array) -> bool:
```

- `solve_overlapping` returns `bool`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/414` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
