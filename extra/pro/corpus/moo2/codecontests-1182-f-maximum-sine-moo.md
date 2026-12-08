---
family: corpus
slot: codecontests-1182-f-maximum-sine-moo
language: moo2
corpus_language: moo
revision: 1
base: 1a3e6591d7314b08d141bf492b97f0a5ef790ff8
base_files_sha256: 59f5d8af3fc8698b1dbfec1575efca7920e05ef247a1e0f43ce17539cb90231f
cases_sha256: df8d4ff05f3145dcf67418bcbe3c6910ab2edca83b4a63086ebb3e8e39e353da
owned: main.moo
licence: CC-BY-4.0
notice: extra/pro/corpus/moo2/codecontests-1182-f-maximum-sine-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1182-f-maximum-sine kind=spec-impl

# Maximum Sine (Moo)

You have given integers a, b, p, and q. Let f(x) = abs(sin(p/q π x)).

Find minimum possible integer x that maximizes f(x) where a ≤ x ≤ b.

Input

Each test contains multiple test cases. 

The first line contains the number of test cases t (1 ≤ t ≤ 100) — the number of test cases.

The first line of each test case contains four integers a, b, p, and q (0 ≤ a ≤ b ≤ 10^{9}, 1 ≤ p, q ≤ 10^{9}).

Output

Print the minimum possible integer x for each test cases, separated by newline.

Example

Input


2
0 3 1 3
17 86 389 995


Output


1
55

Note

In the first test case, f(0) = 0, f(1) = f(2) ≈ 0.866, f(3) = 0.

In the second test case, f(55) ≈ 0.999969, which is the largest among all possible values.

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1182/F), via codeforces-or-description2code. See `NOTICE.md`.
