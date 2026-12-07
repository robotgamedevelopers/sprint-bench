---
family: corpus
slot: codecontests-1210-g-mateusz-and-escape-room-moo
language: moo2
corpus_language: moo
revision: 1
base: 2db86fa0c63f5da179ee429198370360c63cac78
base_files_sha256: 05113d5f2b491eaeec8c0118cf3b287f844019daa62144e1ce5a8c63e2c8bb7d
cases_sha256: abaf57656d34ff0940863f819baa7b292af61d7b5566bc28d41bcea1af516655
owned: main.moo
licence: CC-BY-4.0
notice: extra/reserve/corpus/moo2/codecontests-1210-g-mateusz-and-escape-room-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1210-g-mateusz-and-escape-room kind=spec-impl

# Mateusz and Escape Room (Moo)

Mateusz likes to travel! However, on his 42nd visit to Saint Computersburg there is not much left to sightsee. That's why he decided to go to an escape room with his friends!

The team has solved all riddles flawlessly. There is only one riddle remaining — a huge circular table! There are n weighing scales lying on top of the table, distributed along the circle. Each scale is adjacent to exactly two other scales: for each i ∈ \{1, 2, ..., n-1\}, the i-th and the (i+1)-th scales are adjacent to each other, as well as the first and the n-th scale.

The i-th scale initially contains a_i heavy coins. Mateusz can perform moves — each move consists of fetching a single coin from one scale and putting it on any adjacent scale.

It turns out that the riddle will be solved when there is a specific amount of coins on each of the scales. Specifically, each scale has parameters l_i and r_i. If each coin lies on a single scale and for each i, the i-th scale contains at least l_i and at most r_i coins, the riddle will be solved and Mateusz's team will win!

Mateusz is aiming for the best possible time. Therefore, he wants to solved the riddle as quickly as possible. What is the minimum possible number of moves required to fulfill all the conditions?

Input

The first line contains an integer n (3 ≤ n ≤ 35 000) — the number of weighing scales in the circle.

The following n lines describe the scales. The i-th of these lines describes the i-th scale and consists of three integers a_i, l_i, r_i (0 ≤ a_i ≤ 35 000, 0 ≤ l_i ≤ r_i ≤ 35 000).

It's guaranteed that the riddle is solvable, that is, ∑_{i=1}^n l_i ≤ ∑_{i=1}^n a_i ≤ ∑_{i=1}^n r_i.

Output

Output one integer — the minimum number of operations required to solve the riddle.

Examples

Input


5
0 2 3
1 2 3
4 3 3
4 3 3
4 3 3


Output


4


Input


3
0 1 2
3 0 3
1 0 0


Output


1


Input


4
1 0 2
3 3 3
4 0 4
5 3 5


Output


0

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1210/G), via codeforces-or-description2code. See `NOTICE.md`.
