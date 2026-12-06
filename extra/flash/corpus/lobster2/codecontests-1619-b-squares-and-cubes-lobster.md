---
family: corpus
slot: codecontests-1619-b-squares-and-cubes-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: 490e7ad1490b661f624108c1041013b4387b6185
base_files_sha256: 3d5c44b26d930b4bfbc12eb153677b0ab4fd5c1c8ee893599b27aab694df3b7e
cases_sha256: 5a1d6e1a5ecab4a7c0e1760e647e897612d8352c112d34063b4da5ddd0caba11
owned: main.lobster
licence: CC-BY-4.0
notice: extra/flash/corpus/lobster2/codecontests-1619-b-squares-and-cubes-lobster.base/NOTICE.md
---
tier: flash
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1619-b-squares-and-cubes kind=spec-impl

# Squares and Cubes (Lobster)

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

Write the whole program in `main.lobster` (Lobster v2026.8, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `test split, problem 1619_B. Squares and Cubes` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1619/B), via codeforces-or-description2code.); see `NOTICE.md`.
