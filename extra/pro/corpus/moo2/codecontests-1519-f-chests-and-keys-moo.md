---
family: corpus
slot: codecontests-1519-f-chests-and-keys-moo
language: moo2
corpus_language: moo
revision: 1
base: 51b4fe68a4ddc898cf15dc84a4f6321aad445ef8
base_files_sha256: 32350618dbc4b9b9b9fa508b947068cf93f289d7269279a74d61ea391809f889
cases_sha256: f66ec7ae75cd998742cfcdfb3ce2917071acb894c15def1f3cfb66824029f08e
owned: main.moo
licence: CC-BY-4.0
notice: extra/pro/corpus/moo2/codecontests-1519-f-chests-and-keys-moo.base/NOTICE.md
---
tier: pro
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=codecontests/1519-f-chests-and-keys kind=spec-impl

# Chests and Keys (Moo)

Alice and Bob play a game. Alice has got n treasure chests (the i-th of which contains a_i coins) and m keys (the j-th of which she can sell Bob for b_j coins).

Firstly, Alice puts some locks on the chests. There are m types of locks, the locks of the j-th type can only be opened with the j-th key. To put a lock of type j on the i-th chest, Alice has to pay c_{i,j} dollars. Alice can put any number of different types of locks on each chest (possibly, zero).

Then, Bob buys some of the keys from Alice (possibly none, possibly all of them) and opens each chest he can (he can open a chest if he has the keys for all of the locks on this chest). Bob's profit is the difference between the total number of coins in the opened chests and the total number of coins he spends buying keys from Alice. If Bob's profit is strictly positive (greater than zero), he wins the game. Otherwise, Alice wins the game.

Alice wants to put some locks on some chests so no matter which keys Bob buys, she always wins (Bob cannot get positive profit). Of course, she wants to spend the minimum possible number of dollars on buying the locks. Help her to determine whether she can win the game at all, and if she can, how many dollars she has to spend on the locks.

Input

The first line contains two integers n and m (1 ≤ n, m ≤ 6) — the number of chests and the number of keys, respectively.

The second line contains n integers a_1, a_2, ..., a_n (1 ≤ a_i ≤ 4), where a_i is the number of coins in the i-th chest.

The third line contains m integers b_1, b_2, ..., b_m (1 ≤ b_j ≤ 4), where b_j is the number of coins Bob has to spend to buy the j-th key from Alice.

Then n lines follow. The i-th of them contains m integers c_{i,1}, c_{i,2}, ..., c_{i,m} (1 ≤ c_{i,j} ≤ 10^7), where c_{i,j} is the number of dollars Alice has to spend to put a lock of the j-th type on the i-th chest.

Output

If Alice cannot ensure her victory (no matter which locks she puts on which chests, Bob always has a way to gain positive profit), print -1.

Otherwise, print one integer — the minimum number of dollars Alice has to spend to win the game regardless of Bob's actions.

Examples

Input


2 3
3 3
1 1 4
10 20 100
20 15 80


Output


205


Input


2 3
3 3
2 1 4
10 20 100
20 15 80


Output


110


Input


2 3
3 4
1 1 4
10 20 100
20 15 80


Output


-1

Note

In the first example, Alice should put locks of types 1 and 3 on the first chest, and locks of type 2 and 3 on the second chest.

In the second example, Alice should put locks of types 1 and 2 on the first chest, and a lock of type 3 on the second chest.

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1519/F), via codeforces-or-description2code. See `NOTICE.md`.
