---
family: corpus
slot: codecontests-1458-a-row-gcd-js
language: js2
corpus_language: js
revision: 1
base: 558eeb63e739a6944d9f840503b6e5dadb2cd79a
base_files_sha256: 8668c58e39495dd417d33336fc7adaf7d0a489e64954d63eefe0f8875af7426b
cases_sha256: 710cf3ad1bc5c9628b52c048b94256c11046717bb2018d634ab0172893d8711a
owned: main.js
licence: CC-BY-4.0
notice: extra/flash/corpus/js2/codecontests-1458-a-row-gcd-js.base/NOTICE.md
---
tier: pro
PATHS: main.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=codecontests/1458-a-row-gcd kind=spec-impl

# Row GCD (JavaScript)

## The task

You are given two positive integer sequences a_1, …, a_n and b_1, …, b_m. For each j = 1, …, m find the greatest common divisor of a_1 + b_j, …, a_n + b_j.

Input

The first line contains two integers n and m (1 ≤ n, m ≤ 2 ⋅ 10^5).

The second line contains n integers a_1, …, a_n (1 ≤ a_i ≤ 10^{18}).

The third line contains m integers b_1, …, b_m (1 ≤ b_j ≤ 10^{18}).

Output

Print m integers. The j-th of them should be equal to GCD(a_1 + b_j, …, a_n + b_j).

Example

Input


4 4
1 25 121 169
1 2 7 23


Output


2 3 8 24

## Interface

Write the whole program in `main.js` (JavaScript (Node 26, CommonJS, no packages), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1458_A. Row GCD` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1458/A), via codeforces-or-description2code.); see `NOTICE.md`.
