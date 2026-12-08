---
family: corpus
slot: codecontests-1167-a-telephone-number-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: a2d90b1259bdf5e0574fc26003bfe30246272604
base_files_sha256: e4c96569c8e0f705ee7521e609446106a2fc0aeb26f66990309d822bc7571ebe
cases_sha256: 812de43f1532da29538010530be4ec91365e69f940843064a090fe0bf0b5e495
owned: main.lobster
licence: CC-BY-4.0
notice: extra/flash/corpus/lobster2/codecontests-1167-a-telephone-number-lobster.base/NOTICE.md
---
tier: flash
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1167-a-telephone-number kind=spec-impl

# Telephone Number (Lobster)

A telephone number is a sequence of exactly 11 digits, where the first digit is 8. For example, the sequence 80011223388 is a telephone number, but the sequences 70011223388 and 80000011223388 are not.

You are given a string s of length n, consisting of digits.

In one operation you can delete any character from string s. For example, it is possible to obtain strings 112, 111 or 121 from string 1121.

You need to determine whether there is such a sequence of operations (possibly empty), after which the string s becomes a telephone number.

Input

The first line contains one integer t (1 ≤ t ≤ 100) — the number of test cases.

The first line of each test case contains one integer n (1 ≤ n ≤ 100) — the length of string s.

The second line of each test case contains the string s (|s| = n) consisting of digits.

Output

For each test print one line.

If there is a sequence of operations, after which s becomes a telephone number, print YES.

Otherwise, print NO.

Example

Input


2
13
7818005553535
11
31415926535


Output


YES
NO

Note

In the first test case you need to delete the first and the third digits. Then the string 7818005553535 becomes 88005553535.

## Interface

Write the whole program in `main.lobster` (Lobster v2026.8, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lobster`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1167/A), via codeforces-or-description2code. See `NOTICE.md`.
