---
family: corpus
slot: codecontests-1519-f-chests-and-keys-odin
language: odin
corpus_language: odin
revision: 1
base: 0b5d66123940bedfa1b994d27bb8574af5b7ec88
base_files_sha256: 171b228d2419db22a581caccd70ba2db128c1e9332e0b2cefe5ffaaa2518d786
cases_sha256: b9216afcca736e3c53ee26b5ae430fc978f0f439d6760e7c04aeab2453bbfed4
owned: main/main.odin
licence: CC-BY-4.0
notice: extra/reserve/corpus/odin/codecontests-1519-f-chests-and-keys-odin.base/NOTICE.md
---
tier: pro
PATHS: main/main.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=codecontests/1519-f-chests-and-keys kind=spec-impl

# Chests and Keys (Odin)

## The task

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

Write the whole program in `main/main.odin` (Odin dev-2026-11a, standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens.
The source's time limit is 3000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from deepmind/code_contests `train split, problem 1519_F. Chests and Keys` at `802411c3010c` (CC-BY-4.0, CodeContests, DeepMind (Li et al., "Competition-level code generation with AlphaCode", Science 378:1092, 2022), CC BY 4.0, https://github.com/google-deepmind/code_contests. Problem originally from Codeforces (https://codeforces.com/problemset/problem/1519/F), via codeforces-or-description2code.); see `NOTICE.md`.
