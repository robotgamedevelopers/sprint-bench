---
family: corpus
slot: codecontests-1081-a-definite-game-lua
language: lua2
corpus_language: lua
revision: 1
base: 8c685f3174013c282852503fcbfd9f1d38603d64
base_files_sha256: 3726b96dafbb608b2c3ee460f5dc2aece111a8c7e262dbf24b35547bc879ee66
cases_sha256: 028a54a8e110fb8056546dd8bd121c52c26f06a3bb33086cb3eab1c0685b3eec
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-1081-a-definite-game-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1081-a-definite-game kind=spec-impl

# Definite Game (Lua)

Chouti was doing a competitive programming competition. However, after having all the problems accepted, he got bored and decided to invent some small games.

He came up with the following game. The player has a positive integer n. Initially the value of n equals to v and the player is able to do the following operation as many times as the player want (possibly zero): choose a positive integer x that x<n and x is not a divisor of n, then subtract x from n. The goal of the player is to minimize the value of n in the end.

Soon, Chouti found the game trivial. Can you also beat the game?

Input

The input contains only one integer in the first line: v (1 ≤ v ≤ 10^9), the initial value of n.

Output

Output a single integer, the minimum value of n the player can get.

Examples

Input


8


Output


1


Input


1


Output


1

Note

In the first example, the player can choose x=3 in the first turn, then n becomes 5. He can then choose x=4 in the second turn to get n=1 as the result. There are other ways to get this minimum. However, for example, he cannot choose x=2 in the first turn because 2 is a divisor of 8.

In the second example, since n=1 initially, the player can do nothing.

## Interface

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1081/A), via codeforces-or-description2code. See `NOTICE.md`.
