---
family: corpus
slot: mbpp-139-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: f696d29b4ba6991a300b9bc236cffd8e9ed37d93
base_files_sha256: d610880d463bbc7efe13aa2f09dde2e86c5b09e84624de23b7d94a6031c1f1ab
cases_sha256: 61809d9004265ab28f862be336ca789d77d0f8ab173ad1a07df032dceb05ce07
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/gdscript/mbpp-139-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/139 kind=spec-impl

# circle circumference (GDScript)

## The task

Write a function to find the circumference of a circle.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_circle_circumference(arg_r: int) -> float:
```

- `solve_circle_circumference` returns `float`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/139` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
