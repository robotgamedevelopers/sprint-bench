---
family: corpus
slot: sprint-math-cyclic-spectrum-identifiability-lua
language: lua2
corpus_language: lua
revision: 1
base: 2e0c4d1afc225397850d25d65cbaa3cc2dac504e
base_files_sha256: 41373b952b59f7fcfda7bb98bab322e2e6d2fcf7007b8e6cbd0e48cf14c438b9
cases_sha256: e273a952f37dba78228f585e282642a8b1d263fdee48c7bdf90120b5060c5cc7
owned: cyclic_spectrum_identifiability.lua
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/lua2/sprint-math-cyclic-spectrum-identifiability-lua.base/NOTICE.md
---
tier: beyond
PATHS: cyclic_spectrum_identifiability.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Return a module table in `cyclic_spectrum_identifiability.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `cyclic_fibers(k: int, counts: list<int>) -> string` 

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

Run python3 tests/check.py. Edit only the file listed in PATHS.

## Source

Stella (Sprint Bench contributor) See NOTICE.md for licence.
