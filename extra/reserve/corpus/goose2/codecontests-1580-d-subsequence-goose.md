---
family: corpus
slot: codecontests-1580-d-subsequence-goose
language: goose2
corpus_language: goose
revision: 1
base: 7804b890240bc2a3edad90e3d903202b4aa87209
base_files_sha256: 4b9f41b7725eba8373c05d6a349ecb9267da7954e360a22c8278ffebc61e5a55
cases_sha256: ecf2faa4bb6d95b6e9bd7ed2bc14e5b079ade825a91c9a90aac0d6061f943767
owned: main.goose
licence: CC-BY-4.0
notice: extra/reserve/corpus/goose2/codecontests-1580-d-subsequence-goose.base/NOTICE.md
---
tier: frontier
PATHS: main.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=codecontests/1580-d-subsequence kind=spec-impl

# Subsequence (Goose)

## The task

Alice has an integer sequence a of length n and all elements are different. She will choose a subsequence of a of length m, and defines the value of a subsequence a_{b_1},a_{b_2},…,a_{b_m} as $$$∑_{i = 1}^m (m ⋅ a_{b_i}) - ∑_{i = 1}^m ∑_{j = 1}^m f(min(b_i, b_j), max(b_i, b_j)), where f(i, j) denotes \min(a_i, a_{i + 1}, \ldots, a_j)$$$.

Alice wants you to help her to maximize the value of the subsequence she choose.

A sequence s is a subsequence of a sequence t if s can be obtained from t by deletion of several (possibly, zero or all) elements.

Input

The first line contains two integers n and m (1 ≤ m ≤ n ≤ 4000).

The second line contains n distinct integers a_1, a_2, …, a_n (1 ≤ a_i < 2^{31}).

Output

Print the maximal value Alice can get.

Examples

Input


6 4
15 2 18 12 13 4


Output


100


Input


11 5
9 3 7 1 8 12 10 20 15 18 5


Output


176


Input


1 1
114514


Output


0


Input


2 1
666 888


Output


0

Note

In the first example, Alice can choose the subsequence [15, 2, 18, 13], which has the value 4 ⋅ (15 + 2 + 18 + 13) - (15 + 2 + 2 + 2) - (2 + 2 + 2 + 2) - (2 + 2 + 18 + 12) - (2 + 2 + 12 + 13) = 100. In the second example, there are a variety of subsequences with value 176, and one of them is [9, 7, 12, 20, 18].


For chosen indices b[1] < ... < b[m], maximize m times the sum of selected values, minus the sum over all m*m ordered pairs (i,j) of the minimum array value on the inclusive index interval between b[i] and b[j]. Include diagonal pairs; array entries are distinct.

## Interface

Write the whole program in `main.goose` (Goose v2026.2, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `test split, problem 1580_D. Subsequence` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1580/D), via codeforces-or-description2code.); see `NOTICE.md`.
