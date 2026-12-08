---
language: csharp2
library: reliable
unit: sequence
slot: port-reliable-sequence
base: c6dd135b0d5ba067ec0412c6a139a412cfdb6cad
base_repo: mas-bandwidth/sprint-card-corpus
base_ref: port-bases/reliable
revision: 1
owned: src/SequenceNumber.cs
base_files_sha256: 33c4729eaea2308dfc807f588ec7f669d03791fcf57dfe3317be7a4a2ab1e62e
cases_sha256: 691fd283942068ae23f69cc7d09d0595e3a2ce79205e95fdf7901546299f23da
---
tier: pro
BASE: c6dd135b0d5ba067ec0412c6a139a412cfdb6cad
PATHS: src/SequenceNumber.cs
NEEDS: none
TEST: sh check.sh sequence vectors/sequence.vec
DONE-WHEN: sh check.sh sequence vectors/sequence.vec
TAGS: lang=csharp2 port=reliable unit=sequence surface=port base_sha=c6dd135b0d5ba067ec0412c6a139a412cfdb6cad

# reliable port, unit sequence, in C#

The language is C# (.NET 10). `csharp2` in this card's labels is the benchmark's name for its second C# slot.

## THE REPOSITORY

The tree at BASE is a C# port of `reliable`, a C library (mas-bandwidth/reliable, BSD 3-Clause) that adds packet acknowledgment, fragmentation and reassembly on top of an unreliable datagram transport. The port is built one unit at a time, and this card is one unit: wrapping sequence comparison. It builds on no other unit. Edit only `src/SequenceNumber.cs`.

- `src/SequenceNumber.cs`: the file you write. At BASE every function in it fails.
- `tests/Driver.cs`: the driver that turns each vector line into calls on your code. Do not edit it.
- `Reliable.csproj`, `tests/Run.cs` and `tests/Text.cs`: the console project, the vector runner and the drivers' token helpers. Do not edit them.
- `vectors/sequence.vec`: the public vectors.
- `check.sh`: the gate (`DONE-WHEN`).
- `LICENCE-reliable`: the reference library's licence. Keep the licence header at the top of the file you write.

## THE STANDARD

The operation names below are language-neutral. This port's names, signatures and calling conventions are the ones THE INTERFACE declares (for example `insert_entry` where a language reserves `insert`, or callbacks passed with each call where a language cannot store functions): THE INTERFACE decides names and shapes, THE STANDARD decides behaviour.

Sequence numbers are unsigned 16-bit integers, 0 to 65535, that wrap: the number after 65535 is 0. Two operations compare them in wrapping order.

- `greater_than(s1, s2)` is true exactly when either
  - `s1 > s2` and `s1 - s2 <= 32768`, or
  - `s1 < s2` and `s2 - s1 > 32768`,

  where `>`, `<` and `-` act on the plain non-negative values. Otherwise it is false; in particular it is false when `s1 == s2`.
- `less_than(s1, s2)` is `greater_than(s2, s1)`.

The rule is not symmetric at a distance of exactly 32768: `greater_than(32768, 0)` is true and `greater_than(0, 32768)` is false, so `less_than(0, 32768)` is true and `less_than(32768, 0)` is false. Arguments are always in 0 to 65535.

## THE INTERFACE

This is `src/SequenceNumber.cs` at BASE. Complete it. Keep every name, signature and type it declares: the driver calls exactly these. You may add private helpers in this file. Each declared function is the operation of THE STANDARD that its name or comment gives, in this language's naming (for example `insert_evict`, `insertEvict` or `InsertEvict`).

```csharp
// Port of mas-bandwidth/reliable. Copyright (c) 2017 - 2026, Mas Bandwidth LLC.
// BSD 3-Clause licence: see LICENCE-reliable at the root of this tree.
// Wrapping comparison of 16-bit sequence numbers.
using System;

namespace Reliable;

public static class SequenceNumber
{
    /// <summary>True when s1 is newer than s2 in wrapping order (the standard's greater_than).</summary>
    public static bool GreaterThan(ushort s1, ushort s2) => throw new NotImplementedException();

    /// <summary>GreaterThan(s2, s1) (the standard's less_than).</summary>
    public static bool LessThan(ushort s1, ushort s2) => throw new NotImplementedException();
}
```

- One console project, `Reliable.csproj` (net10.0, `Nullable` enabled, `ImplicitUsings` disabled, so each file has its own `using` lines). Every `.cs` file in the tree compiles into it; all port types live in `namespace Reliable`, so files use each other's types with no imports.
- Sequence numbers are `ushort` and `ackBits` is `uint`. C# promotes `ushort` arithmetic to `int`: cast back with `(ushort)(...)` to wrap mod 65536. Arithmetic is unchecked, so the casts wrap rather than throw.
- At BASE every member of the file throws `NotImplementedException`; the runner counts a line whose driver call throws as a failing line.
- `check.sh` runs `dotnet build Reliable.csproj -c Release -m:1` into `.build/` (the build log goes to `.build.log`) and then `dotnet .build/Reliable.dll <unit> <vector file>` from the root of the tree. A build error is a FAIL.

## PUBLIC VECTORS

`vectors/sequence.vec` holds one case per line: `REQUEST => REPLY`. Lines starting with `#` are comments. Tokens are separated by single spaces and integers are decimal. The driver splits each request, makes the call shown below and compares its reply with the expected one token by token.

| request | calls | reply |
|---|---|---|
| `greater S1 S2` | `greater_than(S1, S2)` | `true` or `false` |
| `less S1 S2` | `less_than(S1, S2)` | `true` or `false` |

Both functions return the language's boolean type (in Python `True` or `False`, never `0` or `1`).

The scorer runs the same driver over a larger private set of vectors in the same format, generated from the reference library: more edge cases and randomized cases. Passing the public vectors does not by itself pass the card; implement the standard above.

## RULES

- Toolchain: .NET 10 SDK, C# with the base class library only, no NuGet packages. Use nothing beyond it.
- The unit uses no real time, sockets, network, threads, files or randomness: the driver supplies every input.
- Never hard-code vector lines or their replies.
- Edit only the file in PATHS.

## PUBLIC TEXT

Describe the technical change only: the unit and the standard it implements. Name no people, hosts or internal tools.

## REPORT

List the file you changed, and the `DONE-WHEN` output and exit status.
