---
family: corpus
slot: codecontests-43-a-football-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 1dc1c03bfbe6ca2926039175b1a6d7a4591f886d
base_files_sha256: 357c98b9784eeec990c00b0930e8f9c31f47790ea9c19714e32afc7208a0e8eb
cases_sha256: 8fc4ba1bf8cc2fb8e3d86b8403488d4bcf865f65552150e142bf803e33e6e921
owned: main.cpp
licence: CC-BY-4.0
notice: extra/flash/corpus/cpp2/codecontests-43-a-football-cpp.base/NOTICE.md
---
tier: flash
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=codecontests/43-a-football kind=spec-impl

# Football (C++)

## The task

One day Vasya decided to have a look at the results of Berland 1910 Football Championship’s finals. Unfortunately he didn't find the overall score of the match; however, he got hold of a profound description of the match's process. On the whole there are n lines in that description each of which described one goal. Every goal was marked with the name of the team that had scored it. Help Vasya, learn the name of the team that won the finals. It is guaranteed that the match did not end in a tie.

Input

The first line contains an integer n (1 ≤ n ≤ 100) — the number of lines in the description. Then follow n lines — for each goal the names of the teams that scored it. The names are non-empty lines consisting of uppercase Latin letters whose lengths do not exceed 10 symbols. It is guaranteed that the match did not end in a tie and the description contains no more than two different teams.

Output

Print the name of the winning team. We remind you that in football the team that scores more goals is considered the winner.

Examples

Input

1
ABC


Output

ABC


Input

5
A
ABA
ABA
A
A


Output

A

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 43_A. Football` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/43/A), via codeforces-or-description2code.); see `NOTICE.md`.
