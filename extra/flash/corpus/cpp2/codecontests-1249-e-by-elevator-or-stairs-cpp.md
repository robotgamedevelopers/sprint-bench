---
family: corpus
slot: codecontests-1249-e-by-elevator-or-stairs-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 07f0e229c192b6fc1ca7f32c815807bce2116bcc
base_files_sha256: 645b6ce34b2c972a65725ebba1215fac21c9b59db742a9066f0fd2acc6ece731
cases_sha256: 4e96ccbd265e359fc9054bd63f906d6c75309e061b5aac6d8d5ca01cd1ce8740
owned: main.cpp
licence: CC-BY-4.0
notice: extra/flash/corpus/cpp2/codecontests-1249-e-by-elevator-or-stairs-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=codecontests/1249-e-by-elevator-or-stairs kind=spec-impl

# By Elevator or Stairs? (C++)

## The task

You are planning to buy an apartment in a n-floor building. The floors are numbered from 1 to n from the bottom to the top. At first for each floor you want to know the minimum total time to reach it from the first (the bottom) floor.

Let:

  * a_i for all i from 1 to n-1 be the time required to go from the i-th floor to the (i+1)-th one (and from the (i+1)-th to the i-th as well) using the stairs; 
  * b_i for all i from 1 to n-1 be the time required to go from the i-th floor to the (i+1)-th one (and from the (i+1)-th to the i-th as well) using the elevator, also there is a value c — time overhead for elevator usage (you need to wait for it, the elevator doors are too slow!). 



In one move, you can go from the floor you are staying at x to any floor y (x ≠ y) in two different ways:

  * If you are using the stairs, just sum up the corresponding values of a_i. Formally, it will take ∑_{i=min(x, y)}^{max(x, y) - 1} a_i time units. 
  * If you are using the elevator, just sum up c and the corresponding values of b_i. Formally, it will take c + ∑_{i=min(x, y)}^{max(x, y) - 1} b_i time units. 



You can perform as many moves as you want (possibly zero).

So your task is for each i to determine the minimum total time it takes to reach the i-th floor from the 1-st (bottom) floor.

Input

The first line of the input contains two integers n and c (2 ≤ n ≤ 2 ⋅ 10^5, 1 ≤ c ≤ 1000) — the number of floors in the building and the time overhead for the elevator rides.

The second line of the input contains n - 1 integers a_1, a_2, ..., a_{n-1} (1 ≤ a_i ≤ 1000), where a_i is the time required to go from the i-th floor to the (i+1)-th one (and from the (i+1)-th to the i-th as well) using the stairs.

The third line of the input contains n - 1 integers b_1, b_2, ..., b_{n-1} (1 ≤ b_i ≤ 1000), where b_i is the time required to go from the i-th floor to the (i+1)-th one (and from the (i+1)-th to the i-th as well) using the elevator.

Output

Print n integers t_1, t_2, ..., t_n, where t_i is the minimum total time to reach the i-th floor from the first floor if you can perform as many moves as you want.

Examples

Input


10 2
7 6 18 6 16 18 1 17 17
6 9 3 10 9 1 10 1 5


Output


0 7 13 18 24 35 36 37 40 45 


Input


10 1
3 2 3 1 3 3 1 4 1
1 2 3 4 4 1 2 1 3


Output


0 2 4 7 8 11 13 14 16 17

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1249_E. By Elevator or Stairs?` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1249/E), via codeforces-or-description2code.); see `NOTICE.md`.
