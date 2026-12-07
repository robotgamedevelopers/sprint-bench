---
family: corpus
slot: codecontests-1538-f-interesting-function-python
language: python2
corpus_language: python
revision: 1
base: b921f292d107becf66178871ba87491feaa9c76d
base_files_sha256: 4c11638eb889462222f62f9f71d0a938c6f947f02323bd7466918cdde766a05c
cases_sha256: 4f740f8a244b0b493d807387280920204faea0ce727f2bd029db8dabd5d6b7c6
owned: main.py
licence: CC-BY-4.0
notice: extra/flash/corpus/python2/codecontests-1538-f-interesting-function-python.base/NOTICE.md
---
tier: pro
PATHS: main.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=codecontests/1538-f-interesting-function kind=spec-impl

# Interesting Function (Python)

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

Write the whole program in `main.py` (Python 3.11, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1538_F. Interesting Function` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1538/F), via codeforces-or-description2code.); see `NOTICE.md`.
