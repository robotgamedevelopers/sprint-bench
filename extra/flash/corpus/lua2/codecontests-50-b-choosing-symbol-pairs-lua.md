---
family: corpus
slot: codecontests-50-b-choosing-symbol-pairs-lua
language: lua2
corpus_language: lua
revision: 1
base: 79402566997cd8f500622e25c44916b8593c8c68
base_files_sha256: 62e96fe22209d837846b39c8fe55a30a2370ee3d513a7d05307fe2c43cba5000
cases_sha256: bebc34a6fec361e2c1f798b530ffd53a35e61a01f5dbd27dcf5c2ed210bdd6d0
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-50-b-choosing-symbol-pairs-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/50-b-choosing-symbol-pairs kind=spec-impl

# Choosing Symbol Pairs (Lua)

There is a given string S consisting of N symbols. Your task is to find the number of ordered pairs of integers i and j such that

1. 1 ≤ i, j ≤ N

2. S[i] = S[j], that is the i-th symbol of string S is equal to the j-th.

Input

The single input line contains S, consisting of lowercase Latin letters and digits. It is guaranteed that string S in not empty and its length does not exceed 10^5.

Output

Print a single number which represents the number of pairs i and j with the needed property. Pairs (x, y) and (y, x) should be considered different, i.e. the ordered pairs count.

Examples

Input

great10


Output

7


Input

aaaaaaaaaa


Output

100

## Interface

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/50/B), via codeforces-or-description2code. See `NOTICE.md`.
