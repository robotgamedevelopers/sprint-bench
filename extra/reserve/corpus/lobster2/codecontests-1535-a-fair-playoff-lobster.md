---
family: corpus
slot: codecontests-1535-a-fair-playoff-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 0f07bde9073df86ef3a39f50d871effa406fc748
base_files_sha256: 63c0675d02bd716a93a9c307618a1a4cf03847a6359798658528c958216ecb58
cases_sha256: a5c709a7d6eeb2b9f6bf78a4b7f78349fffc40eae6eec01134d214327e04a066
owned: main.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-1535-a-fair-playoff-lobster.base/NOTICE.md
---
tier: flash
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1535-a-fair-playoff kind=spec-impl

# Fair Playoff (Lobster)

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

Write the whole program in `main.lobster` (Lobster v2026.8, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lobster`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1535/A), via codeforces-or-description2code. See `NOTICE.md`.
