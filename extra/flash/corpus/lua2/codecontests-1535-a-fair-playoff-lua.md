---
family: corpus
slot: codecontests-1535-a-fair-playoff-lua
language: lua2
corpus_language: lua
revision: 1
base: 078009a02002a2b7cc1898bfdd5082647ca6b926
base_files_sha256: ec7a7746d8692ba59b181dc4247ea7231d0d6cef38fb8aad46c8f6450b2de40e
cases_sha256: 970a9f4b9e62672b2df0832b22d5b9989456ad05d06ce3cff25f06d9807f2df0
owned: main.lua
licence: CC-BY-4.0
notice: extra/flash/corpus/lua2/codecontests-1535-a-fair-playoff-lua.base/NOTICE.md
---
tier: flash
PATHS: main.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=codecontests/1535-a-fair-playoff kind=spec-impl

# Fair Playoff (Lua)

Four players participate in the playoff tournament. The tournament is held according to the following scheme: the first player will play with the second, and the third player with the fourth, then the winners of the pairs will play in the finals of the tournament.

It is known that in a match between two players, the one whose skill is greater will win. The skill of the i-th player is equal to s_i and all skill levels are pairwise different (i. e. there are no two identical values in the array s).

The tournament is called fair if the two players with the highest skills meet in the finals.

Determine whether the given tournament is fair.

Input

The first line contains a single integer t (1 ≤ t ≤ 10^4) — the number of test cases.

A single line of test case contains four integers s_1, s_2, s_3, s_4 (1 ≤ s_i ≤ 100) — skill of the players. It is guaranteed that all the numbers in the array are different.

Output

For each testcase, output YES if the tournament is fair, or NO otherwise.

Example

Input


4
3 7 9 5
4 5 6 9
5 3 8 1
6 5 3 2


Output


YES
NO
YES
NO

Note

Consider the example:

  1. in the first test case, players 2 and 3 with skills 7 and 9 advance to the finals; 
  2. in the second test case, players 2 and 4 with skills 5 and 9 advance to the finals. The player with skill 6 does not advance, but the player with skill 5 advances to the finals, so the tournament is not fair; 
  3. in the third test case, players 1 and 3 with skills 5 and 8 advance to the finals; 
  4. in the fourth test case, players 1 and 3 with skills 6 and 3 advance to the finals. The player with skill 5 does not advance, but the player with skill 3 advances to the finals, so the tournament is not fair.

## Interface

Write the whole program in `main.lua` (Lua 5.4, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lua`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1535/A), via codeforces-or-description2code. See `NOTICE.md`.
