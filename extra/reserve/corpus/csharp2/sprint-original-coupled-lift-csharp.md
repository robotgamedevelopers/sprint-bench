---
family: corpus
slot: sprint-original-coupled-lift-csharp
language: csharp2
corpus_language: csharp
revision: 1
base: 19b7a6afca099f3537dfee76d6d62c077db32d3e
base_files_sha256: cc0d5f4da488e039c8b57e83de0174e79019b765e6d599006122ee5bb9f26fa3
cases_sha256: eda242139b36f104ca40c71cc845ddd2c303e71647dcffb9c2be989e2c2b2294
owned: Program.cs
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/csharp2/sprint-original-coupled-lift-csharp.base/NOTICE.md
---
tier: beyond
PATHS: Program.cs
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=csharp2 source=sprint-original/coupled-lift kind=spec-impl

# Coupled Precision (C#)

## The task

A calibration array has one unknown integer coefficient per column. Each row describes a sensor reading: the dot product of that row with the coefficient vector must agree with its recorded reading modulo a common power of two. Check how much precision the measurements jointly support.

For each integer p from 0 through K, coefficients live in the ring of integers modulo 2^p. All rows must hold at the same time. Let P be the greatest such p for which at least one coefficient vector satisfies the system. Count the distinct ordered coefficient vectors at exactly P bits. This count is a power of two. Output P followed by its base-two exponent E, so that there are exactly 2^E solutions. At zero bits the ring has one element and E is zero.

Input

The first line contains the row count R, column count C, and precision bound K (1 <= R,C <= 80, 1 <= K <= 29). Each of the following R lines contains C matrix entries followed by the reading for that row. Each number lies in [0, 2^K - 1]. Different rows may be dependent, and zero rows and columns are allowed.

Output

Print P and E as two decimal integers separated by a space. Count ordered vectors that differ modulo 2^P as distinct.

## Interface

Write the whole program in `Program.cs` (C# (.NET SDK 10, console app, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original `original problem: Coupled Precision` at `aa3c20e877b6` (AGPL-3.0-or-later, Sprint Bench contributors); see `NOTICE.md`.
