---
family: corpus
slot: codecontests-1515-d-phoenix-and-socks-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 4b75af15740607239875dd7cd11958f6f3e19bf6
base_files_sha256: b58966e541380781ae160e8a593075cac83247d3b1d664f046c8e9e8fa7adb77
cases_sha256: 0245b4bf06f1ea54dee125804c6b9c1dd1181c131d04ca76449ddb7bc920c9cf
owned: main.cpp
licence: CC-BY-4.0
notice: extra/reserve/corpus/cpp2/codecontests-1515-d-phoenix-and-socks-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=codecontests/1515-d-phoenix-and-socks kind=spec-impl

# Phoenix and Socks (C++)

## The task

To satisfy his love of matching socks, Phoenix has brought his n socks (n is even) to the sock store. Each of his socks has a color c_i and is either a left sock or right sock. 

Phoenix can pay one dollar to the sock store to either: 

  * recolor a sock to any color c' (1 ≤ c' ≤ n) 
  * turn a left sock into a right sock 
  * turn a right sock into a left sock 



The sock store may perform each of these changes any number of times. Note that the color of a left sock doesn't change when it turns into a right sock, and vice versa. 

A matching pair of socks is a left and right sock with the same color. What is the minimum cost for Phoenix to make n/2 matching pairs? Each sock must be included in exactly one matching pair.

Input

The input consists of multiple test cases. The first line contains an integer t (1 ≤ t ≤ 1000) — the number of test cases.

The first line of each test case contains three integers n, l, and r (2 ≤ n ≤ 2 ⋅ 10^5; n is even; 0 ≤ l, r ≤ n; l+r=n) — the total number of socks, and the number of left and right socks, respectively.

The next line contains n integers c_i (1 ≤ c_i ≤ n) — the colors of the socks. The first l socks are left socks, while the next r socks are right socks.

It is guaranteed that the sum of n across all the test cases will not exceed 2 ⋅ 10^5.

Output

For each test case, print one integer — the minimum cost for Phoenix to make n/2 matching pairs. Each sock must be included in exactly one matching pair.

Example

Input


4
6 3 3
1 2 3 2 2 2
6 2 4
1 1 2 2 2 2
6 5 1
6 5 4 3 2 1
4 0 4
4 4 4 3


Output


2
3
5
3

Note

In the first test case, Phoenix can pay 2 dollars to: 

  * recolor sock 1 to color 2 
  * recolor sock 3 to color 2 

There are now 3 matching pairs. For example, pairs (1, 4), (2, 5), and (3, 6) are matching.

In the second test case, Phoenix can pay 3 dollars to: 

  * turn sock 6 from a right sock to a left sock 
  * recolor sock 3 to color 1 
  * recolor sock 4 to color 1 

There are now 3 matching pairs. For example, pairs (1, 3), (2, 4), and (5, 6) are matching.

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1515_D. Phoenix and Socks` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1515/D), via codeforces-or-description2code.); see `NOTICE.md`.
