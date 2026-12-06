---
family: corpus
slot: codecontests-1562-a-the-miracle-and-the-sleeper-goose
language: goose2
corpus_language: goose
revision: 1
base: b3af5670dd7dd84b5c29eb05f9eb1202d80bfd46
base_files_sha256: 5921c40c92ca0f692c7fea4fb04692e960fc703406e60461d48c325ada795090
cases_sha256: fcce2003d183a5758aa50f9c71d563b73d65aade0cb3a79bed0bef67c7999a03
owned: main.goose
licence: CC-BY-4.0
notice: extra/pro/corpus/goose2/codecontests-1562-a-the-miracle-and-the-sleeper-goose.base/NOTICE.md
---
tier: flash
PATHS: main.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=codecontests/1562-a-the-miracle-and-the-sleeper kind=spec-impl

# The Miracle and the Sleeper (Goose)

## The task

You are given two integers l and r, l≤ r. Find the largest possible value of a mod b over all pairs (a, b) of integers for which r≥ a ≥ b ≥ l.

As a reminder, a mod b is a remainder we get when dividing a by b. For example, 26 mod 8 = 2.

Input

Each test contains multiple test cases.

The first line contains one positive integer t (1≤ t≤ 10^4), denoting the number of test cases. Description of the test cases follows.

The only line of each test case contains two integers l, r (1≤ l ≤ r ≤ 10^9).

Output

For every test case, output the largest possible value of a mod b over all pairs (a, b) of integers for which r≥ a ≥ b ≥ l.

Example

Input


4
1 1
999999999 1000000000
8 26
1 999999999


Output


0
1
12
499999999

Note

In the first test case, the only allowed pair is (a, b) = (1, 1), for which a mod b = 1 mod 1 = 0.

In the second test case, the optimal choice is pair (a, b) = (1000000000, 999999999), for which a mod b = 1.

## Interface

Write the whole program in `main.goose` (Goose v2026.2, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `valid split, problem 1562_A. The Miracle and the Sleeper` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1562/A), via codeforces-or-description2code.); see `NOTICE.md`.
