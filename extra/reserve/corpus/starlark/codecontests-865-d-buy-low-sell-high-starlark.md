---
family: corpus
slot: codecontests-865-d-buy-low-sell-high-starlark
language: starlark
corpus_language: starlark
revision: 1
base: df1d1ea88e922d579c44114a0e4d603dc25ac452
base_files_sha256: 9b90ca9e6c68e48b19d9ac13243cac35f52d693e0c1ca82c765e76c15e758e2f
cases_sha256: 099544be52dec28a6bf1b4537e015920999034ff6ff101bd2cd1e7e6a9513fe4
owned: main.star
licence: CC-BY-4.0
notice: extra/reserve/corpus/starlark/codecontests-865-d-buy-low-sell-high-starlark.base/NOTICE.md
---
tier: heavy
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/865-d-buy-low-sell-high kind=spec-impl

# Buy Low Sell High (Starlark)

## The task

You can perfectly predict the price of a certain stock for the next N days. You would like to profit on this knowledge, but only want to transact one share of stock per day. That is, each day you will either buy one share, sell one share, or do nothing. Initially you own zero shares, and you cannot sell shares when you don't own any. At the end of the N days you would like to again own zero shares, but want to have as much money as possible.

Input

Input begins with an integer N (2 ≤ N ≤ 3·10^5), the number of days.

Following this is a line with exactly N integers p1, p2, ..., pN (1 ≤ pi ≤ 10^6). The price of one share of stock on the i-th day is given by pi.

Output

Print the maximum amount of money you can end up with at the end of N days.

Examples

Input

9
10 5 4 7 9 12 6 2 10


Output

20


Input

20
3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4


Output

41

Note

In the first example, buy a share at 5, buy another at 4, sell one at 9 and another at 12. Then buy at 2 and sell at 10. The total profit is  - 5 - 4 + 9 + 12 - 2 + 10 = 20.

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 865_D. Buy Low Sell High` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/865/D), via codeforces-or-description2code.); see `NOTICE.md`.
