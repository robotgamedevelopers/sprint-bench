---
family: corpus
slot: mbpp-754-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 3da3b528ee90c1441f84af7e9e7b78d30c03fa57
base_files_sha256: 849c2ce586663b9a94f8880f885cde433912020bf60741eb803a04c6600cb199
cases_sha256: 667d83a7b52ae5ba3bd5b18ec5e9514ee6f90e6fe3ba3a769c6afecff0b3a4e2
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/gdscript/mbpp-754-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/754 kind=spec-impl

# extract index list (GDScript)

## The task

Scan indices in increasing order up to the length of the shortest of the three lists. For each index where all three values agree, append that value to the result. Retain repeated values from different matching indices.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_extract_index_list(arg_l1: Array, arg_l2: Array, arg_l3: Array) -> Array:
```

- `solve_extract_index_list` returns `list<int>`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/754` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
