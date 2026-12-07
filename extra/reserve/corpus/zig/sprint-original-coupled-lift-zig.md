---
family: corpus
slot: sprint-original-coupled-lift-zig
language: zig
corpus_language: zig
revision: 1
base: 18b62034b3cfb1ac1359c4d8cf77a11ff4847e1b
base_files_sha256: a27d5063320e28c35717fd93c64aa20ed2f06c6e45364a382806cd6467366c74
cases_sha256: 18b94d5eddde233412dcd25c5a4971c59ff551720a4c8bbc05204095457c6ba6
owned: main.zig
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/zig/sprint-original-coupled-lift-zig.base/NOTICE.md
---
tier: beyond
PATHS: main.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=sprint-original/coupled-lift kind=spec-impl

# Coupled Precision (Zig)

## The task

A calibration array has one unknown integer coefficient per column. Each row describes a sensor reading: the dot product of that row with the coefficient vector must agree with its recorded reading modulo a common power of two. Check how much precision the measurements jointly support.

For each integer p from 0 through K, coefficients live in the ring of integers modulo 2^p. All rows must hold at the same time. Let P be the greatest such p for which at least one coefficient vector satisfies the system. Count the distinct ordered coefficient vectors at exactly P bits. This count is a power of two. Output P followed by its base-two exponent E, so that there are exactly 2^E solutions. At zero bits the ring has one element and E is zero.

Input

The first line contains the row count R, column count C, and precision bound K (1 <= R,C <= 80, 1 <= K <= 29). Each of the following R lines contains C matrix entries followed by the reading for that row. Each number lies in [0, 2^K - 1]. Different rows may be dependent, and zero rows and columns are allowed.

Output

Print P and E as two decimal integers separated by a space. Count ordered vectors that differ modulo 2^P as distinct.

## Interface

Write the whole program in `main.zig` (Zig 0.17.1, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original `original problem: Coupled Precision` at `aa3c20e877b6` (AGPL-3.0-or-later, Sprint Bench contributors); see `NOTICE.md`.
