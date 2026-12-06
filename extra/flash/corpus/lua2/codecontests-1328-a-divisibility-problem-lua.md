---
family: corpus
slot: codecontests-1328-a-divisibility-problem-lua
language: lua2
corpus_language: lua
revision: 1
base: 412e4fc6366e253f6ccf8942b7ab5d83f8438be9
base_files_sha256: 0716e5877a4a72ab97d32763668956718df6117b44098d53521abd013606443b
cases_sha256: 3e30b56e96a308a3714d8543005d2bf9cd218fcd44e759401d6ce5fbf44eeee6
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-1328-a-divisibility-problem-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1328-a-divisibility-problem kind=spec-impl

# Divisibility Problem (Lua)

You are given two positive integers a and b. In one move you can increase a by 1 (replace a with a+1). Your task is to find the minimum number of moves you need to do in order to make a divisible by b. It is possible, that you have to make 0 moves, as a is already divisible by b. You have to answer t independent test cases.

Input

The first line of the input contains one integer t (1 ≤ t ≤ 10^4) — the number of test cases. Then t test cases follow.

The only line of the test case contains two integers a and b (1 ≤ a, b ≤ 10^9).

Output

For each test case print the answer — the minimum number of moves you need to do in order to make a divisible by b.

Example

Input


5
10 4
13 9
100 13
123 456
92 46


Output


2
5
4
333
0

## Interface

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1328/A), via codeforces-or-description2code. See `NOTICE.md`.
