---
family: corpus
slot: codecontests-1182-f-maximum-sine-lua
language: lua2
corpus_language: lua
revision: 1
base: 48c1d55e8ea198a80b2b12f73422280d65432eb8
base_files_sha256: 3e8a212c604b4edb5a57230d3ff61e4296dc4da0dde7b39e0d1234527d05540d
cases_sha256: e69b550cb65c5ef3d8bb86f6e05fa9e091fc3b92ff6957ed9867f8e98aafe18a
owned: main.lua
licence: CC-BY-4.0
notice: extra/reserve/corpus/lua2/codecontests-1182-f-maximum-sine-lua.base/NOTICE.md
---
tier: pro
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1182-f-maximum-sine kind=spec-impl

# Maximum Sine (Lua)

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

Write the whole Lua program in `main.lua`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1182/F), via codeforces-or-description2code. See `NOTICE.md`.
