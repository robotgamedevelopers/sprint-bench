---
family: corpus
slot: codecontests-1238-g-adilbek-and-the-watering-system-moo
language: moo2
corpus_language: moo
revision: 1
base: 7c266fc680f1f010649e9c67840279457a414dc4
base_files_sha256: ee5b637a5d2803056057c8ddb96a2b97e2a1ad681f51aa85476d76f6233807e8
cases_sha256: d77b78a5ce19204a2b29a03082de125422fe51a0b5c772054ced9848e24a48a4
owned: main.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/codecontests-1238-g-adilbek-and-the-watering-system-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1238-g-adilbek-and-the-watering-system kind=spec-impl

# Adilbek and the Watering System (Moo)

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

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1238/G), via codeforces-or-description2code. See `NOTICE.md`.
