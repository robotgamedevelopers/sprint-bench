---
family: corpus
slot: codecontests-883-a-automatic-door-starlark
language: starlark
corpus_language: starlark
revision: 1
base: f57f211d70218050c7c932ebb6912edb7a5a3dd0
base_files_sha256: 57a65151012761da8a1849375cbab8effe6dabd8e24fe493538f0803a2476f85
cases_sha256: 74008c82dc56b1719a6c6332f2962226610f0d69874db880485fdf224de00370
owned: main.star
licence: CC-BY-4.0
notice: extra/reserve/corpus/starlark/codecontests-883-a-automatic-door-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/883-a-automatic-door kind=spec-impl

# Automatic Door (Starlark)

## The task

There is an automatic door at the entrance of a factory. The door works in the following way:

  * when one or several people come to the door and it is closed, the door immediately opens automatically and all people immediately come inside, 
  * when one or several people come to the door and it is open, all people immediately come inside, 
  * opened door immediately closes in d seconds after its opening, 
  * if the door is closing and one or several people are coming to the door at the same moment, then all of them will have enough time to enter and only after that the door will close. 



For example, if d = 3 and four people are coming at four different moments of time t1 = 4, t2 = 7, t3 = 9 and t4 = 13 then the door will open three times: at moments 4, 9 and 13. It will close at moments 7 and 12.

It is known that n employees will enter at moments a, 2·a, 3·a, ..., n·a (the value a is positive integer). Also m clients will enter at moments t1, t2, ..., tm.

Write program to find the number of times the automatic door will open. Assume that the door is initially closed.

Input

The first line contains four integers n, m, a and d (1 ≤ n, a ≤ 10^9, 1 ≤ m ≤ 10^5, 1 ≤ d ≤ 10^18) — the number of the employees, the number of the clients, the moment of time when the first employee will come and the period of time in which the door closes.

The second line contains integer sequence t1, t2, ..., tm (1 ≤ ti ≤ 10^18) — moments of time when clients will come. The values ti are given in non-decreasing order.

Output

Print the number of times the door will open.

Examples

Input

1 1 3 4
7


Output

1


Input

4 3 4 2
7 9 11


Output

4

Note

In the first example the only employee will come at moment 3. At this moment the door will open and will stay open until the moment 7. At the same moment of time the client will come, so at first he will enter and only after it the door will close. Thus the door will open one time.

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 883_A. Automatic Door` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/883/A), via codeforces-or-description2code.); see `NOTICE.md`.
