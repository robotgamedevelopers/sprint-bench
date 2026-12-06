---
family: corpus
slot: sprint-math-cyclic-spectrum-identifiability-gdscript
language: gdscript
corpus_language: gdscript
revision: 1
base: 1d07dcaf1ac0adb320d2acb55793b3997d79a0a2
base_files_sha256: e609631f937202af252a3ce469191b2bc8b8f64e4043b0453afa13f38ad19d45
cases_sha256: ef01354b499666364164b861aba8d24da7357278d6a38a5b5ed2f4a4651995f7
owned: solution.gd
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/gdscript/sprint-math-cyclic-spectrum-identifiability-gdscript.base/NOTICE.md
---
tier: beyond
PATHS: solution.gd
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=gdscript source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (GDScript)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement the static methods in `solution.gd` using Godot 4.7.2 and its standard library.

```gdscript
static func solve_cyclic_fibers(arg_k: int, arg_counts: Array) -> String:
```

- `solve_cyclic_fibers` returns `string`. 

Use signed 64-bit `int`, double-precision `float`, Unicode `String`, and `bool`. Lists, tuples and sets use Array, maps use Dictionary with String keys, and optional values use null for absence. Functions that can signal an error return a Variant holding the normal result or the StringName `&"card_error"`.


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.gd) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original mathematics `Original cyclic spectrum identifiability` at `df86761500f4` (AGPL-3.0-or-later, Sprint Bench contributors. Original evaluation mathematics problem, archived independent verifier and examples.); see `NOTICE.md`.
