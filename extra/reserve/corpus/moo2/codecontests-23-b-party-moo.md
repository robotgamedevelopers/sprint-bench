---
family: corpus
slot: codecontests-23-b-party-moo
language: moo2
corpus_language: moo
revision: 1
base: 16c0cb12acc68aa713593f7a81299f58f426b9e1
base_files_sha256: fd5e5546d4ec1141bdb59b49325c8cb9a2f8d88e3fcaf0c6a220fabfbd9923f7
cases_sha256: bcf4ff6cfb1f9eebf2584b2c25bb68bdbf6a500ca54cf815d31876636cb4253b
owned: main.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/codecontests-23-b-party-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/23-b-party kind=spec-impl

# Party (Moo)

## The task

n people came to a party. Then those, who had no friends among people at the party, left. Then those, who had exactly 1 friend among those who stayed, left as well. Then those, who had exactly 2, 3, ..., n - 1 friends among those who stayed by the moment of their leaving, did the same.

What is the maximum amount of people that could stay at the party in the end? 

Input

The first input line contains one number t — amount of tests (1 ≤ t ≤ 10^5). Each of the following t lines contains one integer number n (1 ≤ n ≤ 10^5).

Output

For each test output in a separate line one number — the maximum amount of people that could stay in the end.

Examples

Input

1
3


Output

1

## Interface

Write the whole program in `main.moo` (Moo 1.3, standard library only). It reads the input from standard input and writes the answer to standard output.
This language has no standard-input reader: the input arrives as one program vararg, the input's bytes in lower-case hex.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 23_B. Party` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/23/B), via codeforces-or-description2code.); see `NOTICE.md`.
