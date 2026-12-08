---
family: corpus
slot: codecontests-1118-b-tanya-and-candies-cpp
language: cpp2
corpus_language: cpp
revision: 1
base: 2003b32ee488666d8c7f2d96cce70b9fd56ad314
base_files_sha256: ed209f80503868caa5e93a7a1047878d7bd42675eba064ba7d4352e79b7d2da0
cases_sha256: b9d07cc1a43fc82f81b2b4b37a22ad7849b17b20d20dba8f9409b90da89cf300
owned: main.cpp
licence: CC-BY-4.0
notice: extra/flash/corpus/cpp2/codecontests-1118-b-tanya-and-candies-cpp.base/NOTICE.md
---
tier: flash
PATHS: main.cpp
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=cpp2 source=codecontests/1118-b-tanya-and-candies kind=spec-impl

# Tanya and Candies (C++)

## The task

Tanya has n candies numbered from 1 to n. The i-th candy has the weight a_i.

She plans to eat exactly n-1 candies and give the remaining candy to her dad. Tanya eats candies in order of increasing their numbers, exactly one candy per day.

Your task is to find the number of such candies i (let's call these candies good) that if dad gets the i-th candy then the sum of weights of candies Tanya eats in even days will be equal to the sum of weights of candies Tanya eats in odd days. Note that at first, she will give the candy, after it she will eat the remaining candies one by one.

For example, n=4 and weights are [1, 4, 3, 3]. Consider all possible cases to give a candy to dad:

  * Tanya gives the 1-st candy to dad (a_1=1), the remaining candies are [4, 3, 3]. She will eat a_2=4 in the first day, a_3=3 in the second day, a_4=3 in the third day. So in odd days she will eat 4+3=7 and in even days she will eat 3. Since 7 ≠ 3 this case shouldn't be counted to the answer (this candy isn't good). 
  * Tanya gives the 2-nd candy to dad (a_2=4), the remaining candies are [1, 3, 3]. She will eat a_1=1 in the first day, a_3=3 in the second day, a_4=3 in the third day. So in odd days she will eat 1+3=4 and in even days she will eat 3. Since 4 ≠ 3 this case shouldn't be counted to the answer (this candy isn't good). 
  * Tanya gives the 3-rd candy to dad (a_3=3), the remaining candies are [1, 4, 3]. She will eat a_1=1 in the first day, a_2=4 in the second day, a_4=3 in the third day. So in odd days she will eat 1+3=4 and in even days she will eat 4. Since 4 = 4 this case should be counted to the answer (this candy is good). 
  * Tanya gives the 4-th candy to dad (a_4=3), the remaining candies are [1, 4, 3]. She will eat a_1=1 in the first day, a_2=4 in the second day, a_3=3 in the third day. So in odd days she will eat 1+3=4 and in even days she will eat 4. Since 4 = 4 this case should be counted to the answer (this candy is good). 



In total there 2 cases which should counted (these candies are good), so the answer is 2.

Input

The first line of the input contains one integer n (1 ≤ n ≤ 2 ⋅ 10^5) — the number of candies.

The second line of the input contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 10^4), where a_i is the weight of the i-th candy.

Output

Print one integer — the number of such candies i (good candies) that if dad gets the i-th candy then the sum of weights of candies Tanya eats in even days will be equal to the sum of weights of candies Tanya eats in odd days.

Examples

Input


7
5 5 4 5 5 5 6


Output


2


Input


8
4 8 8 7 8 4 4 5


Output


2


Input


9
2 3 4 2 2 3 2 2 4


Output


3

Note

In the first example indices of good candies are [1, 2].

In the second example indices of good candies are [2, 3].

In the third example indices of good candies are [4, 5, 9].

## Interface

Write the whole program in `main.cpp` (C++20 (c++ -std=c++20), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1118_B. Tanya and Candies` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1118/B), via codeforces-or-description2code.); see `NOTICE.md`.
