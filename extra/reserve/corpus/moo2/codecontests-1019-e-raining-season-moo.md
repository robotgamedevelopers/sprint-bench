---
family: corpus
slot: codecontests-1019-e-raining-season-moo
language: moo2
corpus_language: moo
revision: 1
base: 3bf9caf125ad94a64ecf3501f544d930f41ddf92
base_files_sha256: e9f0fc6c68176a0dad85a56c4791201f5140b1e3ffcd41e8a7a26ab7aa1821e8
cases_sha256: 4e9162fe6960df8ac29d33bee1763b735949df9ecf34bc1543e0578044f43b5f
owned: main.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/codecontests-1019-e-raining-season-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1019-e-raining-season kind=spec-impl

# Raining season (Moo)

By the year 3018, Summer Informatics School has greatly grown. Hotel «Berendeetronik» has been chosen as a location of the school. The camp consists of n houses with n-1 pathways between them. It is possible to reach every house from each other using the pathways.

Everything had been perfect until the rains started. The weather forecast promises that rains will continue for m days. A special squad of teachers was able to measure that the i-th pathway, connecting houses u_i and v_i, before the rain could be passed in b_i seconds. Unfortunately, the rain erodes the roads, so with every day the time to pass the road will increase by a_i seconds. In other words, on the t-th (from zero) day after the start of the rain, it will take a_i ⋅ t + b_i seconds to pass through this road.

Unfortunately, despite all the efforts of teachers, even in the year 3018 not all the students are in their houses by midnight. As by midnight all students have to go to bed, it is important to find the maximal time between all the pairs of houses for each day, so every student would know the time when he has to run to his house.

Find all the maximal times of paths between every pairs of houses after t=0, t=1, ..., t=m-1 days.

Input

In the first line you are given two integers n and m — the number of houses in the camp and the number of raining days (1 ≤ n ≤ 100 000; 1 ≤ m ≤ 1 000 000).

In the next n-1 lines you are given the integers u_i, v_i, a_i, b_i — description of pathways (1 ≤ u_i, v_i ≤ n; 0 ≤ a_i ≤ 10^5; 0 ≤ b_i ≤ 10^9). i-th pathway connects houses u_i and v_i, and in day t requires a_i ⋅ t + b_i seconds to pass through.

It is guaranteed that every two houses are connected by a sequence of pathways.

Output

Print m integers — the lengths of the longest path in the camp after a t=0, t=1, …, t=m-1 days after the start of the rain.

Example

Input

5 10
1 2 0 100
1 3 0 100
1 4 10 80
1 5 20 0


Output

200 200 200 210 220 230 260 290 320 350

Note

Let's consider the first example.

In the first three days (0 ≤ t ≤ 2) the longest path is between 2nd and 3rd houses, and its length is equal to 100+100=200 seconds.

In the third day (t=2) the road between houses 1 and 4 has length 100 and keeps increasing. So, in days t=2, 3, 4, 5 the longest path is between vertices 4 and (1 or 2), and has length 180+10t. Notice, that in the day t=2 there are three pathways with length 100, so there are three maximal paths of equal length.

In the sixth day (t=5) pathway between first and fifth houses get length 100. So in every day with t=5 and further the longest path is between houses 4 and 5 and has length 80+30t.

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1019/E), via codeforces-or-description2code. See `NOTICE.md`.
