---
family: corpus
slot: sprint-original-coupled-lift-moo
language: moo2
corpus_language: moo
revision: 1
base: 3074372d65528cd60b8ee8070e59253474b1f24e
base_files_sha256: 945a63267c73a5877723bfd14f6e6109286b880c9ccb3f64d643e3b50a76789c
cases_sha256: 36fbb6cc35b4214a3de6a392cbc7ec5fc243d6411e24136bf54b2a9e90457891
owned: main.moo
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/moo2/sprint-original-coupled-lift-moo.base/NOTICE.md
---
tier: beyond
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=sprint-original/coupled-lift kind=spec-impl

# Coupled Precision (Moo)

A calibration array has one unknown integer coefficient per column. Each row describes a sensor reading: the dot product of that row with the coefficient vector must agree with its recorded reading modulo a common power of two. Check how much precision the measurements jointly support.

For each integer p from 0 through K, coefficients live in the ring of integers modulo 2^p. All rows must hold at the same time. Let P be the greatest such p for which at least one coefficient vector satisfies the system. Count the distinct ordered coefficient vectors at exactly P bits. This count is a power of two. Output P followed by its base-two exponent E, so that there are exactly 2^E solutions. At zero bits the ring has one element and E is zero.

Input

The first line contains the row count R, column count C, and precision bound K (1 <= R,C <= 80, 1 <= K <= 29). Each of the following R lines contains C matrix entries followed by the reading for that row. Each number lies in [0, 2^K - 1]. Different rows may be dependent, and zero rows and columns are allowed.

Output

Print P and E as two decimal integers separated by a space. Count ordered vectors that differ modulo 2^P as distinct.

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

Sprint Bench contributors See `NOTICE.md`.
