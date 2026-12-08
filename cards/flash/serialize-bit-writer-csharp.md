# Pack unsigned bit fields (C#)

## The task

Implement pack_bits(widths, values). Two equal-length lists describe unsigned integer fields in order. Each width is from 1 through 32, and each value is between zero and 2 raised to its width minus one, inclusive. There are at most 256 fields. All supplied inputs meet these constraints.
Starting at bit position zero, append the low bits of each value in order, from its least significant bit to its most significant bit. Fields share bytes and may cross any byte or 64-bit word boundary. In each output byte, the earliest bit occupies bit zero. After the last field, flush once and return the written bytes as integers from 0 through 255. Include exactly the ceiling of the total bit count divided by eight bytes, filling any unused high bits in the final byte with zero. An empty input returns an empty list. For widths [1, 3] and values [1, 6], the result is [13].

## Interface

Implement these static methods in class `Solution`, in `Solution.cs` (.NET 10, standard library).

```csharp
public static long[] @pack_bits(long[] @widths, long[] @values)
```

Lists and sets use arrays. Return each set member once. Maps use ordinal string keys. Integers are signed 64-bit values. The @ prefix escapes C# identifiers.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CaseRunner.csproj, tests/gate/Driver.cs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from mas-bandwidth/serialize.rs `src/bitpacker.rs` at `63e086c5092f` (BSD-3-Clause, Copyright (c) 2016 - 2026, Más Bandwidth LLC.); see `NOTICE.md`.

[Full card](../../extra/flash/corpus/csharp2/serialize-bit-writer-csharp.md) · [Starter files](../../extra/flash/corpus/csharp2/serialize-bit-writer-csharp.base/)
