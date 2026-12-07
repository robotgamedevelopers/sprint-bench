---
family: corpus
slot: codecontests-381-a-sereja-and-dima-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: a1dc7d39cba7b34ddcf8905040af852dafb296f5
base_files_sha256: a4d59c3653ccc76f92549b032098fc145d092445c65462283b4e28c27b4b9d37
cases_sha256: 812fbe9ac9d0764648e45d2542cee46a9d318385b8d139c19c622c6a6d6bf0df
owned: main.lobster
licence: CC-BY-4.0
notice: extra/reserve/corpus/lobster2/codecontests-381-a-sereja-and-dima-lobster.base/NOTICE.md
---
tier: flash
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/381-a-sereja-and-dima kind=spec-impl

# Sereja and Dima (Lobster)

Sereja and Dima play a game. The rules of the game are very simple. The players have n cards in a row. Each card contains a number, all numbers on the cards are distinct. The players take turns, Sereja moves first. During his turn a player can take one card: either the leftmost card in a row, or the rightmost one. The game ends when there is no more cards. The player who has the maximum sum of numbers on his cards by the end of the game, wins.

Sereja and Dima are being greedy. Each of them chooses the card with the larger number during his move.

Inna is a friend of Sereja and Dima. She knows which strategy the guys are using, so she wants to determine the final score, given the initial state of the game. Help her.

Input

The first line contains integer n (1 ≤ n ≤ 1000) — the number of cards on the table. The second line contains space-separated numbers on the cards from left to right. The numbers on the cards are distinct integers from 1 to 1000.

Output

On a single line, print two integers. The first number is the number of Sereja's points at the end of the game, the second number is the number of Dima's points at the end of the game.

Examples

Input

4
4 1 2 10


Output

12 5


Input

7
1 2 3 4 5 6 7


Output

16 12

Note

In the first sample Sereja will take cards with numbers 10 and 2, so Sereja's sum is 12. Dima will take cards with numbers 4 and 1, so Dima's sum is 5.

## Interface

Write the whole program in `main.lobster` (Lobster v2026.8, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.lobster`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/381/A), via codeforces-or-description2code. See `NOTICE.md`.
