---
family: corpus
slot: codecontests-214-b-hometask-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 8138b50e4804e9f77615b5f83beaa6513a284daa
base_files_sha256: 4327bec0ee43aa435fd21e14873a8dd51a9ccf66ec9940b8e57ac7c0feea0c01
cases_sha256: 67c47f569001eaf55bc3f35f0356f3bd2f90beca4100a627e38b084672eeff83
owned: main.cpp
licence: CC-BY-4.0
notice: extra/reserve/corpus/cpp2/codecontests-214-b-hometask-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=codecontests/214-b-hometask kind=spec-impl

# Hometask (C++)

## The task

Furik loves math lessons very much, so he doesn't attend them, unlike Rubik. But now Furik wants to get a good mark for math. For that Ms. Ivanova, his math teacher, gave him a new task. Furik solved the task immediately. Can you?

You are given a set of digits, your task is to find the maximum integer that you can make from these digits. The made number must be divisible by 2, 3, 5 without a residue. It is permitted to use not all digits from the set, it is forbidden to use leading zeroes.

Each digit is allowed to occur in the number the same number of times it occurs in the set.

Input

A single line contains a single integer n (1 ≤ n ≤ 100000) — the number of digits in the set. The second line contains n digits, the digits are separated by a single space. 

Output

On a single line print the answer to the problem. If such number does not exist, then you should print -1.

Examples

Input

1
0


Output

0


Input

11
3 4 5 4 5 3 5 3 4 4 0


Output

5554443330


Input

8
3 2 5 1 5 2 2 3


Output

-1

Note

In the first sample there is only one number you can make — 0. In the second sample the sought number is 5554443330. In the third sample it is impossible to make the required number.

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 214_B. Hometask` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/214/B), via codeforces-or-description2code.); see `NOTICE.md`.
