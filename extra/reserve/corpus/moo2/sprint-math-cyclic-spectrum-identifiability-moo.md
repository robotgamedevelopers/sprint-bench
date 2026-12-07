---
family: corpus
slot: sprint-math-cyclic-spectrum-identifiability-moo
language: moo2
corpus_language: moo
revision: 1
base: a490eb2a4d9aeb39915c1e8d889377cefa36f394
base_files_sha256: e85b5deb14af59bf6acf73c1e82dfb877821b2dfeb6f6c8e30cd55759d420941
cases_sha256: 48baac9756fafe8a26506f1dea8cd6aea9bfbe6622208fdf6754d69cae2929fd
owned: solution.moo
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/moo2/sprint-math-cyclic-spectrum-identifiability-moo.base/NOTICE.md
---
tier: beyond
PATHS: solution.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement the following functions in the table returned by `solution.moo` (Moo 1.3).

```luau
type Integer = number | string
solution["cyclic_fibers"] = function(arg_k: Integer, arg_counts: {Integer}): string
```

Use a native integral number for magnitudes up to 140737488355327 and a canonical decimal string for larger signed 64-bit magnitudes. Strings are UTF-8 byte strings. Lists and sets are dense one-based arrays; set elements must be unique. Maps use string keys. A tuple uses fields v1, v2, and so on. An optional is {} for absent or {value=x} for present.

## Checking

Run python3 tests/check.py. Edit only the file listed in PATHS.

## Source

Stella (Sprint Bench contributor) See NOTICE.md for licence.
