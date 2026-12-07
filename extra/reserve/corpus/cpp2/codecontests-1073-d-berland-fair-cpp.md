---
family: corpus
slot: codecontests-1073-d-berland-fair-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 9f0d7dfca7ae4fdc89ac56d0c004706c93e80d2a
base_files_sha256: d8f2f35840274fa1c87a67855ac4e2ff3553244a8df68f228623cd574df0f21a
cases_sha256: 309cc8e5871519feb25f40201ea7539c0eaf90ddbcd6e1837c94006dbf5a9730
owned: main.cpp
licence: CC-BY-4.0
notice: extra/reserve/corpus/cpp2/codecontests-1073-d-berland-fair-cpp.base/NOTICE.md
---
tier: pro
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=codecontests/1073-d-berland-fair kind=spec-impl

# Berland Fair (C++)

## The task

XXI Berland Annual Fair is coming really soon! Traditionally fair consists of n booths, arranged in a circle. The booths are numbered 1 through n clockwise with n being adjacent to 1. The i-th booths sells some candies for the price of a_i burles per item. Each booth has an unlimited supply of candies.

Polycarp has decided to spend at most T burles at the fair. However, he has some plan in mind for his path across the booths:

  * at first, he visits booth number 1; 
  * if he has enough burles to buy exactly one candy from the current booth, then he buys it immediately; 
  * then he proceeds to the next booth in the clockwise order (regardless of if he bought a candy or not). 



Polycarp's money is finite, thus the process will end once he can no longer buy candy at any booth.

Calculate the number of candies Polycarp will buy.

Input

The first line contains two integers n and T (1 ≤ n ≤ 2 ⋅ 10^5, 1 ≤ T ≤ 10^{18}) — the number of booths at the fair and the initial amount of burles Polycarp has.

The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^9) — the price of the single candy at booth number i.

Output

Print a single integer — the total number of candies Polycarp will buy.

Examples

Input

3 38
5 2 5


Output

10


Input

5 21
2 4 100 2 6


Output

6

Note

Let's consider the first example. Here are Polycarp's moves until he runs out of money:

  1. Booth 1, buys candy for 5, T = 33; 
  2. Booth 2, buys candy for 2, T = 31; 
  3. Booth 3, buys candy for 5, T = 26; 
  4. Booth 1, buys candy for 5, T = 21; 
  5. Booth 2, buys candy for 2, T = 19; 
  6. Booth 3, buys candy for 5, T = 14; 
  7. Booth 1, buys candy for 5, T = 9; 
  8. Booth 2, buys candy for 2, T = 7; 
  9. Booth 3, buys candy for 5, T = 2; 
  10. Booth 1, buys no candy, not enough money; 
  11. Booth 2, buys candy for 2, T = 0. 



No candy can be bought later. The total number of candies bought is 10.

In the second example he has 1 burle left at the end of his path, no candy can be bought with this amount.

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 2000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1073_D. Berland Fair` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1073/D), via codeforces-or-description2code.); see `NOTICE.md`.
