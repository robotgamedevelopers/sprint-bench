---
family: corpus
slot: codecontests-1107-b-digital-root-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 2118defd36976e4c7fe94e6a4e3371501752dcd0
base_files_sha256: e9344d74aa4807179eb895c3d1c3cdaa67131094edb1bb512c0722d4608dfce1
cases_sha256: c9b4b3043bff6d028ce13b20484f474fffb10e70046f998f16d78e84830f86b9
owned: main.cpp
licence: CC-BY-4.0
notice: extra/flash/corpus/cpp2/codecontests-1107-b-digital-root-cpp.base/NOTICE.md
---
tier: flash
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=codecontests/1107-b-digital-root kind=spec-impl

# Digital root (C++)

## The task

Today at the lesson of mathematics, Petya learns about the digital root.

The digital root of a non-negative integer is the single digit value obtained by an iterative process of summing digits, on each iteration using the result from the previous iteration to compute a digit sum. The process continues until a single-digit number is reached. 

Let's denote the digital root of x as S(x). Then S(5)=5, S(38)=S(3+8=11)=S(1+1=2)=2, S(10)=S(1+0=1)=1.

As a homework Petya got n tasks of the form: find k-th positive number whose digital root is x.

Petya has already solved all the problems, but he doesn't know if it's right. Your task is to solve all n tasks from Petya's homework.

Input

The first line contains a single integer n (1 ≤ n ≤ 10^3) — the number of tasks in Petya's homework. The next n lines contain two integers k_i (1 ≤ k_i ≤ 10^{12}) and x_i (1 ≤ x_i ≤ 9) — i-th Petya's task in which you need to find a k_i-th positive number, the digital root of which is x_i.

Output

Output n lines, i-th line should contain a single integer — the answer to the i-th problem.

Example

Input


3
1 5
5 2
3 1


Output


5
38
19

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1107_B. Digital root` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1107/B), via codeforces-or-description2code.); see `NOTICE.md`.
