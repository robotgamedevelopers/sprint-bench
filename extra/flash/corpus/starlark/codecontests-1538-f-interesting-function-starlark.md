---
family: corpus
slot: codecontests-1538-f-interesting-function-starlark
language: starlark
corpus_language: starlark
revision: 1
base: 5f0b267415ade8e7c2eb24066be302d2330becf3
base_files_sha256: 5ef4dddfc841f3f56dc2d3d33165ff2810773c6267251135c623a88593d2432e
cases_sha256: e9441d4f16ef3dea3230c062e8c8f96f40606c42ab4ff415f310e619a53a2472
owned: main.star
licence: CC-BY-4.0
notice: extra/flash/corpus/starlark/codecontests-1538-f-interesting-function-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/1538-f-interesting-function kind=spec-impl

# Interesting Function (Starlark)

## The task

You are given two integers l and r, where l < r. We will add 1 to l until the result is equal to r. Thus, there will be exactly r-l additions performed. For each such addition, let's look at the number of digits that will be changed after it.

For example: 

  * if l=909, then adding one will result in 910 and 2 digits will be changed; 
  * if you add one to l=9, the result will be 10 and 2 digits will also be changed; 
  * if you add one to l=489999, the result will be 490000 and 5 digits will be changed. 



Changed digits always form a suffix of the result written in the decimal system.

Output the total number of changed digits, if you want to get r from l, adding 1 each time.

Input

The first line contains an integer t (1 ≤ t ≤ 10^4). Then t test cases follow.

Each test case is characterized by two integers l and r (1 ≤ l < r ≤ 10^9).

Output

For each test case, calculate the total number of changed digits if you want to get r from l, adding one each time.

Example

Input


4
1 9
9 10
10 20
1 1000000000


Output


8
2
11
1111111110

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1538_F. Interesting Function` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1538/F), via codeforces-or-description2code.); see `NOTICE.md`.
