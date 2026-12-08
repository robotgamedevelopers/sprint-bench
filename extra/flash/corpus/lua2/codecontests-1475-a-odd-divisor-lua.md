---
family: corpus
slot: codecontests-1475-a-odd-divisor-lua
language: lua2
corpus_language: lua
revision: 1
base: 607f4b76df52cd3818c48edec4af24979a867c9d
base_files_sha256: daccec32795b664db3d14ce7400978f31c2c6a1535899b8113d0d5733fbdd219
cases_sha256: 23b3fbbc8e811474fd52d162035b3a9ef6657360d660ac7163996074ffed73f5
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-1475-a-odd-divisor-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1475-a-odd-divisor kind=spec-impl

# Odd Divisor (Lua)

You are given an integer n. Check if n has an odd divisor, greater than one (does there exist such a number x (x > 1) that n is divisible by x and x is odd).

For example, if n=6, then there is x=3. If n=4, then such a number does not exist.

Input

The first line contains one integer t (1 ≤ t ≤ 10^4) — the number of test cases. Then t test cases follow.

Each test case contains one integer n (2 ≤ n ≤ 10^{14}).

Please note, that the input for some test cases won't fit into 32-bit integer type, so you should use at least 64-bit integer type in your programming language.

Output

For each test case, output on a separate line: 

  * "YES" if n has an odd divisor, greater than one; 
  * "NO" otherwise. 



You can output "YES" and "NO" in any case (for example, the strings yEs, yes, Yes and YES will be recognized as positive).

Example

Input


6
2
3
4
5
998244353
1099511627776


Output


NO
YES
NO
YES
YES
NO

## Interface

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens, ignoring letter case.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1475/A), via codeforces-or-description2code. See `NOTICE.md`.
