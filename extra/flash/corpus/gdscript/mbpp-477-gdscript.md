---
family: corpus
slot: mbpp-477-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 8c374a88c7d17e99c8dd9f16e9b9149161f10139
base_files_sha256: 56ccf499ac9cab7fdad957d9bb9c246cfb0dc3958ab1d418ccdc21943c959059
cases_sha256: 4e919f74532c15430ac744ad0e5b84ba4c1b1be04eccee7263635b384f960152
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/gdscript/mbpp-477-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/477 kind=spec-impl

# is lower (GDScript)

## The task

Write a function to convert the given string to lower case.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_is_lower(arg_string: String) -> String:
```

- `solve_is_lower` returns `string`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/477` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
