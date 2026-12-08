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

[Full card](../../extra/flash/corpus/moo2/codecontests-984-a-game-moo.md) · [Starter files](../../extra/flash/corpus/moo2/codecontests-984-a-game-moo.base/)
