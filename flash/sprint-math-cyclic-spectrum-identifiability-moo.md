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

[Full card](../extra/flash/corpus/moo2/sprint-math-cyclic-spectrum-identifiability-moo.md) · [Starter files](../extra/flash/corpus/moo2/sprint-math-cyclic-spectrum-identifiability-moo.base/)
