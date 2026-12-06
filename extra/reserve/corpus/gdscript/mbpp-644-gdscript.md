---
family: corpus
slot: mbpp-644-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: cac49cf86a33edff75202a2b3ea4936fa5e90d44
base_files_sha256: 386d0d7870e613e8daac1fbc45b0c5d463c06f0a6ab7aa337d78e93fb6f9d7e4
cases_sha256: 5ef5eb38d240dbb28336b42d86db1bcf6b4405fe6764a39d7ce698e82be31d99
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/gdscript/mbpp-644-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/644 kind=spec-impl

# reverse Array Upto K (GDScript)

## The task

Write a function to reverse an array upto a given position.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_reverse_array_upto_k(arg_input: Array, arg_k: int) -> Array:
```

- `solve_reverse_array_upto_k` returns `list<int>`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/644` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
