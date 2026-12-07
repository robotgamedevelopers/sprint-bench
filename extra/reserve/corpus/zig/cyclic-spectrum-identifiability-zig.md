---
family: corpus
slot: cyclic-spectrum-identifiability-zig
language: zig
corpus_language: zig
revision: 1
base: 30bfb5502d93daf90a60254b7f2f28c45ed18327
base_files_sha256: ae83a5774d00347b29359fda02b305e8eef2fbbe3ad69ae39576bd047146efb5
cases_sha256: d97d8b7b641a0ad41e84676167af6e68b132c1edb2e66b7651efe18d0ee1a7f9
owned: solution.zig
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/zig/cyclic-spectrum-identifiability-zig.base/NOTICE.md
---
tier: beyond
PATHS: solution.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (Zig)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement the following public functions in `solution.zig` using Zig 0.17.1.

```zig
pub fn @"cyclic_fibers"(@"k": i64, @"counts": []const i64) []const u8
```

Strings are UTF-8 byte slices. Lists and sets are slices. Set elements must be unique. Maps use UTF-8 string keys. Return an error from an error-union function when requested. Keep returned slices and map storage valid after the call. Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate_driver.zig) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Original evaluation-only task, authored by Stella for the Sprint Bench contributors, 2026-12-06. Original wording, examples, oracle and references.
