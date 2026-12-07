---
family: corpus
slot: codecontests-396-d-on-sum-of-number-of-inversions-in-permutations-java
language: java2
corpus_language: java
revision: 1
base: 49a1081cd46325e319d91cb2ed7c457cc0019e8b
base_files_sha256: 4dece715455608d3c9c01f89e4fa703a107225b4b8146bc9f817160999012b64
cases_sha256: ec27fa4baf3e37a30cfa1f2acb2b15cba17fdf84ff552191dceb25f20f969672
owned: Main.java
licence: CC-BY-4.0
notice: extra/reserve/corpus/java2/codecontests-396-d-on-sum-of-number-of-inversions-in-permutations-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=codecontests/396-d-on-sum-of-number-of-inversions-in-permutations kind=spec-impl

# On Sum of Number of Inversions in Permutations (Java)

## The task

You are given a permutation p. Calculate the total number of inversions in all permutations that lexicographically do not exceed the given one.

As this number can be very large, print it modulo 1000000007 (10^9 + 7).

Input

The first line contains a single integer n (1 ≤ n ≤ 10^6) — the length of the permutation. The second line contains n distinct integers p1, p2, ..., pn (1 ≤ pi ≤ n).

Output

Print a single number — the answer to the problem modulo 1000000007 (10^9 + 7).

Examples

Input

2
2 1


Output

1


Input

3
2 1 3


Output

2

Note

Permutation p of length n is the sequence that consists of n distinct integers, each of them is from 1 to n.

An inversion of permutation p1, p2, ..., pn is a pair of indexes (i, j), such that i < j and pi > pj.

Permutation a do not exceed permutation b lexicographically, if either a = b or there exists such number i, for which the following logical condition fulfills: <image> AND (ai < bi).

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 396_D. On Sum of Number of Inversions in Permutations` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/396/D), via codeforces-or-description2code.); see `NOTICE.md`.
