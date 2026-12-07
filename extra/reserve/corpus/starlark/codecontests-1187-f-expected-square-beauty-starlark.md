---
family: corpus
slot: codecontests-1187-f-expected-square-beauty-starlark
language: starlark
corpus_language: starlark
revision: 1
base: d52c4298799e08957c09a6c3d5e7c5344ba67fdd
base_files_sha256: d30b3bcb8c65d34302a6fb7d4b9271a3e36115e79a5296da756e1d57363a3147
cases_sha256: 8a71f059252150b98010f2eb6a933407b86e32918c4c680f3eb7facf6f17a50c
owned: main.star
licence: CC-BY-4.0
notice: extra/reserve/corpus/starlark/codecontests-1187-f-expected-square-beauty-starlark.base/NOTICE.md
---
tier: pro
PATHS: main.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=codecontests/1187-f-expected-square-beauty kind=spec-impl

# Expected Square Beauty (Starlark)

## The task

Let x be an array of integers x = [x_1, x_2, ..., x_n]. Let's define B(x) as a minimal size of a partition of x into subsegments such that all elements in each subsegment are equal. For example, B([3, 3, 6, 1, 6, 6, 6]) = 4 using next partition: [3, 3\ |\ 6\ |\ 1\ |\ 6, 6, 6].

Now you don't have any exact values of x, but you know that x_i can be any integer value from [l_i, r_i] (l_i ≤ r_i) uniformly at random. All x_i are independent.

Calculate expected value of (B(x))^2, or E((B(x))^2). It's guaranteed that the expected value can be represented as rational fraction P/Q where (P, Q) = 1, so print the value P ⋅ Q^{-1} mod 10^9 + 7.

Input

The first line contains the single integer n (1 ≤ n ≤ 2 ⋅ 10^5) — the size of the array x.

The second line contains n integers l_1, l_2, ..., l_n (1 ≤ l_i ≤ 10^9).

The third line contains n integers r_1, r_2, ..., r_n (l_i ≤ r_i ≤ 10^9).

Output

Print the single integer — E((B(x))^2) as P ⋅ Q^{-1} mod 10^9 + 7.

Examples

Input


3
1 1 1
1 2 3


Output


166666673


Input


3
3 4 5
4 5 6


Output


500000010

Note

Let's describe all possible values of x for the first sample: 

  * [1, 1, 1]: B(x) = 1, B^2(x) = 1; 
  * [1, 1, 2]: B(x) = 2, B^2(x) = 4; 
  * [1, 1, 3]: B(x) = 2, B^2(x) = 4; 
  * [1, 2, 1]: B(x) = 3, B^2(x) = 9; 
  * [1, 2, 2]: B(x) = 2, B^2(x) = 4; 
  * [1, 2, 3]: B(x) = 3, B^2(x) = 9; 

So E = 1/6 (1 + 4 + 4 + 9 + 4 + 9) = 31/6 or 31 ⋅ 6^{-1} = 166666673.

All possible values of x for the second sample: 

  * [3, 4, 5]: B(x) = 3, B^2(x) = 9; 
  * [3, 4, 6]: B(x) = 3, B^2(x) = 9; 
  * [3, 5, 5]: B(x) = 2, B^2(x) = 4; 
  * [3, 5, 6]: B(x) = 3, B^2(x) = 9; 
  * [4, 4, 5]: B(x) = 2, B^2(x) = 4; 
  * [4, 4, 6]: B(x) = 2, B^2(x) = 4; 
  * [4, 5, 5]: B(x) = 2, B^2(x) = 4; 
  * [4, 5, 6]: B(x) = 3, B^2(x) = 9; 

So E = 1/8 (9 + 9 + 4 + 9 + 4 + 4 + 4 + 9) = 52/8 or 13 ⋅ 2^{-1} = 500000010.

## Interface

Write the whole program in `main.star` (Starlark (go.starlark.net, pinned), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) runs your program on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1187_F. Expected Square Beauty` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1187/F), via codeforces-or-description2code.); see `NOTICE.md`.
