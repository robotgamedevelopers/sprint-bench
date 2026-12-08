---
family: corpus
slot: codecontests-1238-g-adilbek-and-the-watering-system-lobster
language: lobster2
corpus_language: lobster
revision: 2
base: 5117b1c35e02c48b0699b9bc76e5aca65834234f
base_files_sha256: 47f6a1cf34f5320cd8a50cde5ca23daec797cb277ee46315368ac23929abf348
cases_sha256: 5ec4aa8f7be5e791ddd896e9e92530d40c827aa3dd9cd5076a9184de9ee0c66f
owned: main.lobster
licence: CC-BY-4.0
notice: extra/heavy/corpus/lobster2/codecontests-1238-g-adilbek-and-the-watering-system-lobster.base/NOTICE.md
---
tier: pro
PATHS: main.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=codecontests/1238-g-adilbek-and-the-watering-system kind=spec-impl

# Adilbek and the Watering System (Lobster)

Adilbek has to water his garden. He is going to do it with the help of a complex watering system: he only has to deliver water to it, and the mechanisms will do all the remaining job.

The watering system consumes one liter of water per minute (if there is no water, it is not working). It can hold no more than c liters. Adilbek has already poured c_0 liters of water into the system. He is going to start watering the garden right now and water it for m minutes, and the watering system should contain at least one liter of water at the beginning of the i-th minute (for every i from 0 to m - 1).

Now Adilbek wonders what he will do if the watering system runs out of water. He called n his friends and asked them if they are going to bring some water. The i-th friend answered that he can bring no more than a_i liters of water; he will arrive at the beginning of the t_i-th minute and pour all the water he has into the system (if the system cannot hold such amount of water, the excess water is poured out); and then he will ask Adilbek to pay b_i dollars for each liter of water he has brought. You may assume that if a friend arrives at the beginning of the t_i-th minute and the system runs out of water at the beginning of the same minute, the friend pours his water fast enough so that the system does not stop working.

Of course, Adilbek does not want to pay his friends, but he has to water the garden. So he has to tell his friends how much water should they bring. Formally, Adilbek wants to choose n integers k_1, k_2, ..., k_n in such a way that:

  * if each friend i brings exactly k_i liters of water, then the watering system works during the whole time required to water the garden; 
  * the sum ∑_{i = 1}^{n} k_i b_i is minimum possible. 



Help Adilbek to determine the minimum amount he has to pay his friends or determine that Adilbek not able to water the garden for m minutes.

You have to answer q independent queries.

Input

The first line contains one integer q (1 ≤ q ≤ 5 ⋅ 10^5) – the number of queries.

The first line of each query contains four integers n, m, c and c_0 (0 ≤ n ≤ 5 ⋅ 10^5, 2 ≤ m ≤ 10^9, 1 ≤ c_0 ≤ c ≤ 10^9) — the number of friends, the number of minutes of watering, the capacity of the watering system and the number of liters poured by Adilbek.

Each of the next n lines contains three integers t_i, a_i, b_i ( 0 < t_i < m, 1 ≤ a_i ≤ c, 1 ≤ b_i ≤ 10^9) — the i-th friend's arrival time, the maximum amount of water i-th friend can bring and the cost of 1 liter from i-th friend.

It is guaranteed that sum of all n over all queries does not exceed 5 ⋅ 10^5.

Output

For each query print one integer — the minimum amount Adilbek has to pay his friends, or -1 if Adilbek is not able to water the garden for m minutes.

Example

Input


4
1 5 4 2
2 4 2
0 4 5 4
2 5 3 1
1 2 4
3 1 3
2 3 5 1
2 1 1
1 4 3


Output


6
0
-1
4

## Interface

Write the whole Lobster program in `main.lobster`. Read the input from standard input. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

Arrival times may repeat. The Lobster v2026.8 standard library’s `qsort` and `qsort_in_place` use recursive partitioning and offer no worst-case bound on stack depth below the number of items. If you sort a large collection, an iterative merge sort gives O(n log n) worst-case work with bounded call-stack use. You may implement it in `main.lobster`.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1238/G), via codeforces-or-description2code. See `NOTICE.md`.
