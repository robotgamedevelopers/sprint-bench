---
family: corpus
slot: codecontests-317-d-game-with-powers-python
language: python2
corpus_language: python
revision: 1
base: 1e29a3189f5de3700a555485f78184e2913504d9
base_files_sha256: 8e391353a7a14c94277a274f1e6c79cfaf2f43131ca827de4f8f8d26f162c4d3
cases_sha256: 9527cf01f2c3934b9744e8c39913f9eef038cf29e1ff485bd3c7f3b60d99f4db
owned: main.py
licence: CC-BY-4.0
notice: extra/reserve/corpus/python2/codecontests-317-d-game-with-powers-python.base/NOTICE.md
---
tier: heavy
PATHS: main.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=codecontests/317-d-game-with-powers kind=spec-impl

# Game with Powers (Python)

## The task

Vasya and Petya wrote down all integers from 1 to n to play the "powers" game (n can be quite large; however, Vasya and Petya are not confused by this fact).

Players choose numbers in turn (Vasya chooses first). If some number x is chosen at the current turn, it is forbidden to choose x or all of its other positive integer powers (that is, x2, x3, ...) at the next turns. For instance, if the number 9 is chosen at the first turn, one cannot choose 9 or 81 later, while it is still allowed to choose 3 or 27. The one who cannot make a move loses.

Who wins if both Vasya and Petya play optimally?

Input

Input contains single integer n (1 ≤ n ≤ 10^9).

Output

Print the name of the winner — "Vasya" or "Petya" (without quotes).

Examples

Input

1


Output

Vasya


Input

2


Output

Petya


Input

8


Output

Petya

Note

In the first sample Vasya will choose 1 and win immediately.

In the second sample no matter which number Vasya chooses during his first turn, Petya can choose the remaining number and win.

## Interface

Write the whole program in `main.py` (Python 3.11, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 317_D. Game with Powers` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/317/D), via codeforces-or-description2code.); see `NOTICE.md`.
