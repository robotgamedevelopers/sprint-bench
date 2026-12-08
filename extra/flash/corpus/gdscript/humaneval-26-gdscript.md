---
family: corpus
slot: humaneval-26-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 349c163d7d3a3746b4ff0266cd8e7f230fb714ea
base_files_sha256: 0c98b5b0ffd025043d0db21e536009027d0c0d1127db97d4a965750fceaf75d7
cases_sha256: 2bf3296c1ef2a5045bc44e72c043a67747d87eb9544ad2521bae794edec111a3
owned: solution.gd
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/gdscript/humaneval-26-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=humaneval/26 kind=spec-impl

# remove duplicates (GDScript)

## The task

From a list of integers, remove all elements that occur more than once.
Keep order of elements left the same as in the input.
>>> remove_duplicates([1, 2, 3, 2, 4])
[1, 3, 4]

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_remove_duplicates(arg_numbers: Array) -> Array:
```

- `solve_remove_duplicates` returns `list<int>`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/26` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
