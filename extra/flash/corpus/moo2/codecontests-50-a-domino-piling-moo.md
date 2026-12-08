---
family: corpus
slot: codecontests-50-a-domino-piling-moo
language: moo2
corpus_language: moo
revision: 1
base: 119dedd05cc0d9ca477867c5b16867d788faf92e
base_files_sha256: bbde672b708289ac4ddcb87fa9ea24e358485624527b1cf93fdd6e347bc86d32
cases_sha256: caa058b42dd8550a44f15fd8f628d0646960754a3391f06466343a179cb34bf3
owned: main.moo
licence: CC-BY-4.0
notice: extra/flash/corpus/moo2/codecontests-50-a-domino-piling-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/50-a-domino-piling kind=spec-impl

# Domino piling (Moo)

You are given a rectangular board of M × N squares. Also you are given an unlimited number of standard domino pieces of 2 × 1 squares. You are allowed to rotate the pieces. You are asked to place as many dominoes as possible on the board so as to meet the following conditions:

1. Each domino completely covers two squares.

2. No two dominoes overlap.

3. Each domino lies entirely inside the board. It is allowed to touch the edges of the board.

Find the maximum number of dominoes, which can be placed under these restrictions.

Input

In a single line you are given two integers M and N — board sizes in squares (1 ≤ M ≤ N ≤ 16).

Output

Output one number — the maximal number of dominoes, which can be placed.

Examples

Input

2 4


Output

4


Input

3 3


Output

4

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It receives the input bytes in lower-case hexadecimal as its first program vararg. Write the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

Run `python3 tests/check.py`. Edit only `main.moo`.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/50/A), via codeforces-or-description2code. See `NOTICE.md`.
