---
family: corpus
slot: humaneval-89-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 1f67f5d3fbafebf1baf9b81500389fbdcd47d76a
base_files_sha256: 2c6c2943da380bc5577796eb805a3700f2dcf150ed7a287ad140b23e9411a57d
cases_sha256: 15139b707a0ff3b6a6dfcc286235bce305c47952b7f18a91823da0563581e97c
owned: solution.gd
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/gdscript/humaneval-89-gdscript.base/NOTICE.md
---
tier: flash
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=humaneval/89 kind=spec-impl

# encrypt (GDScript)

## The task

Create a function encrypt that takes a string as an argument and
returns a string encrypted with the alphabet being rotated. 
The alphabet should be rotated in a manner such that the letters 
shift forward by four places, wrapping from z to a. Apply this rotation to lowercase ASCII letters and preserve every other character.
For example:
encrypt('hi') returns 'lm'
encrypt('asdfghjkl') returns 'ewhjklnop'
encrypt('gf') returns 'kj'
encrypt('et') returns 'ix'

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_encrypt(arg_s: String) -> String:
```

- `solve_encrypt` returns `string`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/89` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
