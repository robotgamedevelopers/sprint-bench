---
family: corpus
slot: codecontests-1065-e-side-transmutations-starlark
language: starlark
corpus_language: starlark
revision: 1
base: c08d47543e7327ece76720759cc9aa5e6e1ee26c
base_files_sha256: 303e2930fd09b7a0f34a435e34b8d602315e4fdeea0c38ec529677a3e08f77e2
cases_sha256: adfce16f0ac0e9df0e1695bf522489caa9a444bd82c23600b64f6dd966c8c399
owned: main.star
licence: CC-BY-4.0
notice: extra/reserve/corpus/starlark/codecontests-1065-e-side-transmutations-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/1065-e-side-transmutations kind=spec-impl

# Side Transmutations (Starlark)

## The task

Consider some set of distinct characters A and some string S, consisting of exactly n characters, where each character is present in A.

You are given an array of m integers b (b_1 < b_2 < ... < b_m). 

You are allowed to perform the following move on the string S:

  1. Choose some valid i and set k = b_i; 
  2. Take the first k characters of S = Pr_k; 
  3. Take the last k characters of S = Su_k; 
  4. Substitute the first k characters of S with the reversed Su_k; 
  5. Substitute the last k characters of S with the reversed Pr_k. 



For example, let's take a look at S = "abcdefghi" and k = 2. Pr_2 = "ab", Su_2 = "hi". Reversed Pr_2 = "ba", Su_2 = "ih". Thus, the resulting S is "ihcdefgba".

The move can be performed arbitrary number of times (possibly zero). Any i can be selected multiple times over these moves.

Let's call some strings S and T equal if and only if there exists such a sequence of moves to transmute string S to string T. For the above example strings "abcdefghi" and "ihcdefgba" are equal. Also note that this implies S = S.

The task is simple. Count the number of distinct strings.

The answer can be huge enough, so calculate it modulo 998244353.

Input

The first line contains three integers n, m and |A| (2 ≤ n ≤ 10^9, 1 ≤ m ≤ min(\frac n 2, 2 ⋅ 10^5), 1 ≤ |A| ≤ 10^9) — the length of the strings, the size of the array b and the size of the set A, respectively.

The second line contains m integers b_1, b_2, ..., b_m (1 ≤ b_i ≤ \frac n 2, b_1 < b_2 < ... < b_m).

Output

Print a single integer — the number of distinct strings of length n with characters from set A modulo 998244353.

Examples

Input

3 1 2
1


Output

6


Input

9 2 26
2 3


Output

150352234


Input

12 3 1
2 5 6


Output

1

Note

Here are all the distinct strings for the first example. The chosen letters 'a' and 'b' are there just to show that the characters in A are different. 

  1. "aaa" 
  2. "aab" = "baa" 
  3. "aba" 
  4. "abb" = "bba" 
  5. "bab" 
  6. "bbb"

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1065_E. Side Transmutations` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1065/E), via codeforces-or-description2code.); see `NOTICE.md`.
