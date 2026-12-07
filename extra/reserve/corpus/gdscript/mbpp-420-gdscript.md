---
family: corpus
slot: mbpp-420-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 9ed8501a237de6b746bfd5a4219cf9b6e0af8342
base_files_sha256: b8e8fda8a128c3322bc0220c56538c2c69322c4340b20151b5747869366171af
cases_sha256: 63ba37b879e4cd4e436709919084a4ef2c26df5595a380fbd44b210fd7bca291
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/gdscript/mbpp-420-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/420 kind=spec-impl

# cube Sum (GDScript)

## The task

Write a python function to find the cube sum of first n even natural numbers.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_cube_sum(arg_n: int) -> int:
```

- `solve_cube_sum` returns `int`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/420` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
