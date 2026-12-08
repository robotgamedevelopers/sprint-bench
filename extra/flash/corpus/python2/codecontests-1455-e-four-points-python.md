---
family: corpus
slot: codecontests-1455-e-four-points-python
language: python2
corpus_language: python
revision: 1
base: f89d24851f34ddc78a0800514028495c04cad7f4
base_files_sha256: 55f01db3354cf3184bb0031f4f3c579ac2d5060061a6a7b2866cb88e5a6a091a
cases_sha256: 0abefef24b2ae63d21eb99b430704a7789a37fa5a1d64c7507f3c4716f66e8c8
owned: main.py
licence: CC-BY-4.0
notice: extra/flash/corpus/python2/codecontests-1455-e-four-points-python.base/NOTICE.md
---
tier: heavy
PATHS: main.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=codecontests/1455-e-four-points kind=spec-impl

# Four Points (Python)

## The task

You are given four different integer points p_1, p_2, p_3 and p_4 on XY grid.

In one step you can choose one of the points p_i and move it in one of four directions by one. In other words, if you have chosen point p_i = (x, y) you can move it to (x, y + 1), (x, y - 1), (x + 1, y) or (x - 1, y).

Your goal to move points in such a way that they will form a square with sides parallel to OX and OY axes (a square with side 0 is allowed).

What is the minimum number of steps you need to make such a square?

Input

The first line contains a single integer t (1 ≤ t ≤ 10^4) — the number of test cases.

Each test case consists of four lines. Each line contains two integers x and y (0 ≤ x, y ≤ 10^9) — coordinates of one of the points p_i = (x, y).

All points are different in one test case.

Output

For each test case, print the single integer — the minimum number of steps to make a square.

Example

Input


3
0 2
4 2
2 0
2 4
1 0
2 0
4 0
6 0
1 6
2 2
2 5
4 1


Output


8
7
5

Note

In the first test case, one of the optimal solutions is shown below: 

<image> Each point was moved two times, so the answer 2 + 2 + 2 + 2 = 8.

In the second test case, one of the optimal solutions is shown below: 

<image> The answer is 3 + 1 + 0 + 3 = 7.

In the third test case, one of the optimal solutions is shown below: 

<image> The answer is 1 + 1 + 2 + 1 = 5.

## Interface

Write the whole program in `main.py` (Python 3.11, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1455_E. Four Points` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1455/E), via codeforces-or-description2code.); see `NOTICE.md`.
