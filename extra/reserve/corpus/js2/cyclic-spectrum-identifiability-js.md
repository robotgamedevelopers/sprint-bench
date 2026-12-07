---
family: corpus
slot: cyclic-spectrum-identifiability-js
language: js2
corpus_language: js
revision: 1
base: 63e6730ed66e30e259f17a88cff3fb90f3a04c26
base_files_sha256: a76d6363a9690fc8c198e719e16212216338452158a849f3541e80c296117273
cases_sha256: bb8f21170165d3d0d6a3f0ae9ec2a91aaf3a0630eeec272b928f83fe447dd211
owned: solution.js
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/js2/cyclic-spectrum-identifiability-js.base/NOTICE.md
---
tier: beyond
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (JavaScript)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `cyclic_fibers(k: int, counts: list<int>) -> string`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Original evaluation-only task, authored by Stella for the Sprint Bench contributors, 2026-12-06. Original wording, examples, oracle and references.
