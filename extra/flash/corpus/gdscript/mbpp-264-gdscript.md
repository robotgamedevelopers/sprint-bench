---
family: corpus
slot: mbpp-264-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: e53f757feef1bb249ca90f4ba9d7d0c06795c341
base_files_sha256: 5d0f966cbfba8e203a7c12dba8d314fc5c5a5adabc65a7e9968b101c99d82c57
cases_sha256: 88cbc27335a16246680c721906faf8497cf218fe267eef45c42b8f8de165c9ff
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/gdscript/mbpp-264-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/264 kind=spec-impl

# dog age (GDScript)

## The task

Write a function to calculate a dog's age in dog's years.

Inputs are whole human ages of at least 3 years. Counting 10.5 dog years per year for the first two human years gives 21 at age two. Add four dog years for each additional whole human year.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_dog_age(arg_h_age: int) -> int:
```

- `solve_dog_age` returns `int`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/264` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
