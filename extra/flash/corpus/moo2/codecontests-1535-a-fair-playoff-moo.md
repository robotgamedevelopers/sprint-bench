---
family: corpus
slot: codecontests-1535-a-fair-playoff-moo
language: moo2
corpus_language: moo
revision: 1
base: b775d5cb4aef91f935dcd2c932da90c9b47e4752
base_files_sha256: 19b18a74e73117f714eddccb02e9dfcc26fb30c73df6f62d55349b207a170b10
cases_sha256: 106cc59902ed27c3ff88e19b4fb367e9f946fc546861e4a8fcf5165a7744c18d
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-1535-a-fair-playoff-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1535-a-fair-playoff kind=spec-impl

# Fair Playoff (Moo)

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

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1535/A), via codeforces-or-description2code. See `NOTICE.md`.
