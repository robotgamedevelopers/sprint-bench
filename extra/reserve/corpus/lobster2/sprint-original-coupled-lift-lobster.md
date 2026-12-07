---
family: corpus
slot: sprint-original-coupled-lift-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 3867a48c15ca00a123ac06af76f526288f75b423
base_files_sha256: 81c36a77a7de560427f205d5df3be4af182aede48f5bbc3302bb2a145a9b4d3a
cases_sha256: 919eba790b15b6f69cc3866d021e88eb714ad00cf985d3fa7a8b3576a644c8a9
owned: main.lobster
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/lobster2/sprint-original-coupled-lift-lobster.base/NOTICE.md
---
tier: beyond
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=sprint-original/coupled-lift kind=spec-impl

# Coupled Precision (Lobster)

A calibration array has one unknown integer coefficient per column. Each row describes a sensor reading: the dot product of that row with the coefficient vector must agree with its recorded reading modulo a common power of two. Check how much precision the measurements jointly support.

For each integer p from 0 through K, coefficients live in the ring of integers modulo 2^p. All rows must hold at the same time. Let P be the greatest such p for which at least one coefficient vector satisfies the system. Count the distinct ordered coefficient vectors at exactly P bits. This count is a power of two. Output P followed by its base-two exponent E, so that there are exactly 2^E solutions. At zero bits the ring has one element and E is zero.

Input

The first line contains the row count R, column count C, and precision bound K (1 <= R,C <= 80, 1 <= K <= 29). Each of the following R lines contains C matrix entries followed by the reading for that row. Each number lies in [0, 2^K - 1]. Different rows may be dependent, and zero rows and columns are allowed.

Output

Print P and E as two decimal integers separated by a space. Count ordered vectors that differ modulo 2^P as distinct.

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

Sprint Bench contributors See `NOTICE.md`.
