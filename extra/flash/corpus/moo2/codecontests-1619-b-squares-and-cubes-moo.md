---
family: corpus
slot: codecontests-1619-b-squares-and-cubes-moo
language: moo2
corpus_language: moo
revision: 1
base: f87931b92a35e292cce78d0dcf480f734bb659d1
base_files_sha256: 0777fb2685dcd1c51e5b1241dd034fd9e8759d1a528eddd50cef878284c9b99a
cases_sha256: 15fae2844216eb57a96ea3abbb48eb8d2bad3ad54993ac7309107dc27e86e672
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-1619-b-squares-and-cubes-moo.base/NOTICE.md
---
tier: flash
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1619-b-squares-and-cubes kind=spec-impl

# Squares and Cubes (Moo)

## The task

Polycarp likes squares and cubes of positive integers. Here is the beginning of the sequence of numbers he likes: 1, 4, 8, 9, ....

For a given number n, count the number of integers from 1 to n that Polycarp likes. In other words, find the number of such x that x is a square of a positive integer number or a cube of a positive integer number (or both a square and a cube simultaneously).

Input

The first line contains an integer t (1 ≤ t ≤ 20) — the number of test cases.

Then t lines contain the test cases, one per line. Each of the lines contains one integer n (1 ≤ n ≤ 10^9).

Output

For each test case, print the answer you are looking for — the number of integers from 1 to n that Polycarp likes.

Example

Input


6
10
1
25
1000000000
999999999
500000000


Output


4
1
6
32591
32590
23125

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It reads the input from standard input and writes the answer to standard output.
This language has no standard-input reader: the input arrives as one command-line argument, the input's bytes in lower-case hex.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `test split, problem 1619_B. Squares and Cubes` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1619/B), via codeforces-or-description2code.); see `NOTICE.md`.
