---
family: corpus
slot: codecontests-167-c-wizards-and-numbers-python
language: python2
corpus_language: python
revision: 2
base: 1cdab0d52d2278ea7c9b02cf873c0a56cda69df4
base_files_sha256: 4a68eca3ad1490cff0e3d9587c9f25d4325556e1c9bdd001a2eb07b17f0a3a09
cases_sha256: 6f2fd0a27faca5425540120c5b7a48a967ac512eb30367debfbd8a6dc01ab094
owned: main.py
licence: CC-BY-4.0
notice: extra/heavy/corpus/python2/codecontests-167-c-wizards-and-numbers-python.base/NOTICE.md
---
tier: pro
PATHS: main.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=codecontests/167-c-wizards-and-numbers kind=spec-impl

# Wizards and Numbers (Python)

## The task

In some country live wizards. They love playing with numbers. 

The blackboard has two numbers written on it — a and b. The order of the numbers is not important. Let's consider a ≤ b for the sake of definiteness. The players can cast one of the two spells in turns:

  * Replace b with b - a^k. Number k can be chosen by the player, considering the limitations that k > 0 and b - a^k ≥ 0. Number k is chosen independently each time an active player casts a spell.
  * Replace b with b mod a. 



If a > b, similar moves are possible.

If at least one of the numbers equals zero, a player can't make a move, because taking a remainder modulo zero is considered somewhat uncivilized, and it is far too boring to subtract a zero. The player who cannot make a move, loses.

To perform well in the magic totalizator, you need to learn to quickly determine which player wins, if both wizards play optimally: the one that moves first or the one that moves second.

Input

The first line contains a single integer t — the number of input data sets (1 ≤ t ≤ 10^4). Each of the next t lines contains two integers a, b (0 ≤ a, b ≤ 10^18). The numbers are separated by a space.

Please do not use the %lld specificator to read or write 64-bit integers in С++. It is preferred to use the cin, cout streams or the %I64d specificator.

Output

For any of the t input sets print "First" (without the quotes) if the player who moves first wins. Print "Second" (without the quotes) if the player who moves second wins. Print the answers to different data sets on different lines in the order in which they are given in the input. 

Examples

Input

4
10 21
31 10
0 1
10 30


Output

First
Second
Second
First

Note

In the first sample, the first player should go to (11,10). Then, after a single move of the second player to (1,10), he will take 10 modulo 1 and win.

In the second sample the first player has two moves to (1,10) and (21,10). After both moves the second player can win.

In the third sample, the first player has no moves.

In the fourth sample, the first player wins in one move, taking 30 modulo 10.

## Interface

Write the whole program in `main.py` (Python 3.11, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 167_C. Wizards and Numbers` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/167/C), via codeforces-or-description2code.); see `NOTICE.md`.
