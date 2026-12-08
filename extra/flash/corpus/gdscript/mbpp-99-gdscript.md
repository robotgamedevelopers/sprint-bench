---
family: corpus
slot: mbpp-99-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: a3258552ee38e8634115a94861936288c9981f6d
base_files_sha256: a1dbd34bf7c6f0ca8c52f1050d8458eb95ddd898a8e1e1ca682dcef5cc91b333
cases_sha256: dec996c920f79892d6e86381f17c84bd572ad55a719e29eea2290f8f0359c220
owned: solution.gd
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/gdscript/mbpp-99-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=mbpp/99 kind=spec-impl

# decimal to binary (GDScript)

## The task

Write a function to convert the given decimal number to its binary equivalent, represented as a string with no leading zeros. Use only the binary digits of the magnitude, with a leading minus sign for negative inputs. Return `"0"` for zero and omit the `0b` prefix.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_decimal_to_binary(arg_n: int) -> String:
```

- `solve_decimal_to_binary` returns `string`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/99` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
