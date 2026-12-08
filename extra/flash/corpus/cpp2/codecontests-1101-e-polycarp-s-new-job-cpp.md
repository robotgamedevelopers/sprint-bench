---
family: corpus
slot: codecontests-1101-e-polycarp-s-new-job-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 9149dfe3cd8495a2d81621cfd86abc9083b66d5b
base_files_sha256: 6ae9ad85a4f1e2b7b5102a3c4c0fe450fdaed150f514b9dac31f6f64e8ea4602
cases_sha256: 5caabe596974d7404315da62bd37e623d04e7d8887255a31fdbb3128bad4f72e
owned: main.cpp
licence: CC-BY-4.0
notice: extra/flash/corpus/cpp2/codecontests-1101-e-polycarp-s-new-job-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=codecontests/1101-e-polycarp-s-new-job kind=spec-impl

# Polycarp's New Job (C++)

## The task

Polycarp has recently got himself a new job. He now earns so much that his old wallet can't even store all the money he has.

Berland bills somehow come in lots of different sizes. However, all of them are shaped as rectangles (possibly squares). All wallets are also produced in form of rectangles (possibly squares).

A bill x × y fits into some wallet h × w if either x ≤ h and y ≤ w or y ≤ h and x ≤ w. Bills can overlap with each other in a wallet and an infinite amount of bills can fit into a wallet. That implies that all the bills Polycarp currently have fit into a wallet if every single one of them fits into it independently of the others.

Now you are asked to perform the queries of two types:

  1. +~x~y — Polycarp earns a bill of size x × y; 
  2. ?~h~w — Polycarp wants to check if all the bills he has earned to this moment fit into a wallet of size h × w. 



It is guaranteed that there is at least one query of type 1 before the first query of type 2 and that there is at least one query of type 2 in the input data.

For each query of type 2 print "YES" if all the bills he has earned to this moment fit into a wallet of given size. Print "NO" otherwise.

Input

The first line contains a single integer n (2 ≤ n ≤ 5 ⋅ 10^5) — the number of queries.

Each of the next n lines contains a query of one of these two types:

  1. +~x~y (1 ≤ x, y ≤ 10^9) — Polycarp earns a bill of size x × y; 
  2. ?~h~w (1 ≤ h, w ≤ 10^9) — Polycarp wants to check if all the bills he has earned to this moment fit into a wallet of size h × w. 



It is guaranteed that there is at least one query of type 1 before the first query of type 2 and that there is at least one query of type 2 in the input data.

Output

For each query of type 2 print "YES" if all the bills he has earned to this moment fit into a wallet of given size. Print "NO" otherwise.

Example

Input


9
+ 3 2
+ 2 3
? 1 20
? 3 3
? 2 3
+ 1 5
? 10 10
? 1 5
+ 1 1


Output


NO
YES
YES
YES
NO

Note

The queries of type 2 of the example:

  1. Neither bill fits; 
  2. Both bills fit (just checking that you got that bills can overlap); 
  3. Both bills fit (both bills are actually the same); 
  4. All bills fit (too much of free space in a wallet is not a problem); 
  5. Only bill 1 × 5 fit (all the others don't, thus it's "NO").

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1101_E. Polycarp's New Job` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1101/E), via codeforces-or-description2code.); see `NOTICE.md`.
