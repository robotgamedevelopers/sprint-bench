---
family: corpus
slot: codecontests-984-a-game-moo
language: moo2
corpus_language: moo
revision: 1
base: 459be6c9941fc8cc0735a7082e2704105df82378
base_files_sha256: cfb7cea739bdaf5dad4096444da1c8a2035d64a73c72e8086d2ce0523582ab45
cases_sha256: 996b183dc06c73a2196e37d0f29aaa2c6c550d7508804ee800db6c0b42671e74
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-984-a-game-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/984-a-game kind=spec-impl

# Game (Moo)

Two players play a game.

Initially there are n integers a_1, a_2, …, a_n written on the board. Each turn a player selects one number and erases it from the board. This continues until there is only one number left on the board, i. e. n - 1 turns are made. The first player makes the first move, then players alternate turns.

The first player wants to minimize the last number that would be left on the board, while the second player wants to maximize it.

You want to know what number will be left on the board after n - 1 turns if both players make optimal moves.

Input

The first line contains one integer n (1 ≤ n ≤ 1000) — the number of numbers on the board.

The second line contains n integers a_1, a_2, …, a_n (1 ≤ a_i ≤ 10^6).

Output

Print one number that will be left on the board.

Examples

Input

3
2 1 3


Output

2

Input

3
2 2 2


Output

2

Note

In the first sample, the first player erases 3 and the second erases 1. 2 is left on the board.

In the second sample, 2 is left on the board regardless of the actions of the players.

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/984/A), via codeforces-or-description2code. See `NOTICE.md`.
