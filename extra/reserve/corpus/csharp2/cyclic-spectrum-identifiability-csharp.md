---
family: corpus
slot: cyclic-spectrum-identifiability-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: b8853b99a5221b4fcd17fcfdb1b318492db975f0
base_files_sha256: f2fb5bede4a6f97b0def4c134885035bc885cb41b3fe58d6f3e7e705486c8fa2
cases_sha256: d4b7eb4e3984153122216cbe7116fba3255030f12ca608f2833613810d4e0d89
owned: Solution.cs
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/csharp2/cyclic-spectrum-identifiability-csharp.base/NOTICE.md
---
tier: beyond
PATHS: Solution.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=sprint-math/cyclic-spectrum-identifiability kind=spec-impl

# Identifiability from cyclic local measurements (C#)

## The task

An unknown cyclic binary signal has n positions. For every start position an instrument reads k successive bits clockwise, wrapping around as often as necessary. It discards position and returns only the number of readings of each possible k-bit word. counts[j] is the measured multiplicity of the k-bit big-endian binary representation of j, with leading zeros included. Two signals describe the same possibility precisely when one is a rotation of the other. Reversal and interchange of the symbols are separate operations and do not by themselves identify signals. Return, as an unsigned decimal string without leading zeros, the exact number of compatible possibilities. Return "0" if the measurements are inconsistent. A result of "1" certifies unique reconstruction up to rotation; any larger count is an unavoidable ambiguity even with perfect computation. Inputs have 1 ≤ k ≤ 6, exactly 2^k nonnegative counts, and 1 ≤ n = sum(counts) ≤ 1024. For k=2 the index order is 00, 01, 10, 11.

## Interface

Implement these static methods in class `Solution`, in `Solution.cs` (.NET 10, standard library).

```csharp
public static string @cyclic_fibers(long @k, long[] @counts)
```

Lists and sets use arrays. Return each set member once. Maps use ordinal string keys. Integers are signed 64-bit values. The @ prefix escapes C# identifiers.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CaseRunner.csproj, tests/gate/Driver.cs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Original evaluation-only task, authored by Stella for the Sprint Bench contributors, 2026-12-06. Original wording, examples, oracle and references.
