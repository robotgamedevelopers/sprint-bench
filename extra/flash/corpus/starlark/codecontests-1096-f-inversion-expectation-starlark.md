---
family: corpus
slot: codecontests-1096-f-inversion-expectation-starlark
language: starlark
corpus_language: starlark
revision: 1
base: b930dca197e08344454474f93a728a91f90bedd1
base_files_sha256: a743ccd0b994b1d34b726e7765dcda95b952ca6c7ab7c711c2f1b851a7835da2
cases_sha256: 9453ac2616678bc0408f17062112e065fcfa3912c0b85ee8b3c85bd46a9c5b12
owned: main.star
licence: CC-BY-4.0
notice: extra/flash/corpus/starlark/codecontests-1096-f-inversion-expectation-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/1096-f-inversion-expectation kind=spec-impl

# Inversion Expectation (Starlark)

## The task

A permutation of size n is an array of size n such that each integer from 1 to n occurs exactly once in this array. An inversion in a permutation p is a pair of indices (i, j) such that i > j and a_i < a_j. For example, a permutation [4, 1, 3, 2] contains 4 inversions: (2, 1), (3, 1), (4, 1), (4, 3).

You are given a permutation p of size n. However, the numbers on some positions are replaced by -1. Let the valid permutation be such a replacement of -1 in this sequence back to numbers from 1 to n in such a way that the resulting sequence is a permutation of size n.

The given sequence was turned into a valid permutation randomly with the equal probability of getting each valid permutation.

Calculate the expected total number of inversions in the resulting valid permutation.

It can be shown that it is in the form of P/Q where P and Q are non-negative integers and Q ≠ 0. Report the value of P ⋅ Q^{-1} \pmod {998244353}.

Input

The first line contains a single integer n (1 ≤ n ≤ 2 ⋅ 10^5) — the length of the sequence.

The second line contains n integers p_1, p_2, ..., p_n (-1 ≤ p_i ≤ n, p_i ≠ 0) — the initial sequence.

It is guaranteed that all elements not equal to -1 are pairwise distinct.

Output

Print a single integer — the expected total number of inversions in the resulting valid permutation.

It can be shown that it is in the form of P/Q where P and Q are non-negative integers and Q ≠ 0. Report the value of P ⋅ Q^{-1} \pmod {998244353}.

Examples

Input


3
3 -1 -1


Output


499122179


Input


2
1 2


Output


0


Input


2
-1 -1


Output


499122177

Note

In the first example two resulting valid permutations are possible:

  * [3, 1, 2] — 2 inversions; 
  * [3, 2, 1] — 3 inversions. 



The expected value is (2 ⋅ 1 + 3 ⋅ 1)/(2) = 2.5.

In the second example no -1 are present, thus the only valid permutation is possible — the given one. It has 0 inversions.

In the third example there are two resulting valid permutations — one with 0 inversions and one with 1 inversion.

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1096_F. Inversion Expectation` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1096/F), via codeforces-or-description2code.); see `NOTICE.md`.
