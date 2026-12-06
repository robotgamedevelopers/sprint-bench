---
family: corpus
slot: mbpp-623-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: c25400b620684d7f07555a40054731f5718b210e
base_files_sha256: 808bbdc02656a8e071142d5671c880289ccf77c21ea8cc29e20ab73749f88cef
cases_sha256: afbab4c61bbb848983d8dd083443c9df55ccd5e80f07d5c127f97f8432039ae7
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/gdscript/mbpp-623-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/623 kind=spec-impl

# nth nums (GDScript)

## The task

Write a function to compute the n-th power of each number in a list.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_nth_nums(arg_nums: Array, arg_n: int) -> Array:
```

- `solve_nth_nums` returns `list<int>`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/623` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
